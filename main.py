import os
import sys
import asyncio
import re
import joblib
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from scrapegraphai.graphs import SmartScraperGraph
from custom_transformers import CombinedFeatures, MetaFeatureExtractor, clean_text_for_tfidf

try:
    import requests
    from bs4 import BeautifulSoup
    FALLBACK_ENABLED = True
except ImportError:
    FALLBACK_ENABLED = False
    print("⚠️ Install 'requests beautifulsoup4' for fallback extraction.")

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

app = FastAPI(title="AI Review Guardian")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLPayload(BaseModel):
    url: str

PROJECT_ROOT = r"C:\Users\princ\Desktop\ProjectAPP"
MODELS_DIR = os.path.join(PROJECT_ROOT, "Models")
DECEPTIVE_PATH = os.path.join(MODELS_DIR, 'deceptive_pipeline.pkl')
AI_PATH = os.path.join(MODELS_DIR, 'ai_pipeline.pkl')

deceptive_model = None
ai_model = None

if os.path.exists(DECEPTIVE_PATH):
    print("💾 Loading deceptive pipeline...")
    deceptive_model = joblib.load(DECEPTIVE_PATH)
else:
    print("❌ Deceptive model missing!")

if os.path.exists(AI_PATH):
    print("💾 Loading AI vs Human pipeline...")
    ai_model = joblib.load(AI_PATH)
else:
    print("⚠️ AI model missing – only deceptive classification will work.")

# --------------------------------------------------------------
# NEW: Combined prediction function (AI first, then deceptive)
# --------------------------------------------------------------
def predict_review_combined(text: str) -> dict:
    """
    Returns:
        - category: 'AI-generated', 'Human Truthful', or 'Human Deceptive'
        - confidence: probability of the predicted class
        - probabilities: dictionary with full probability breakdown
    """
    # 1. Run AI detector first
    if ai_model is not None:
        try:
            ai_pred = ai_model.predict([text])[0]
            ai_proba = ai_model.predict_proba([text])[0]  # [human_prob, ai_prob]
        except Exception as e:
            print(f"AI prediction error: {e}")
            ai_pred = 0
            ai_proba = [0.5, 0.5]
    else:
        ai_pred = 0
        ai_proba = [0.5, 0.5]

    # If AI detector says it's AI-generated (label 1)
    if ai_pred == 1:
        return {
            'category': 'AI-generated',
            'confidence': ai_proba[1],
            'probabilities': {'human': ai_proba[0], 'ai': ai_proba[1]}
        }

    # 2. If human, run deceptive detector
    if deceptive_model is None:
        return {
            'category': 'Error',
            'confidence': 0.0,
            'probabilities': {}
        }

    try:
        d_pred = deceptive_model.predict([text])[0]
        d_proba = deceptive_model.predict_proba([text])[0]  # [truthful_prob, deceptive_prob]
    except Exception as e:
        print(f"Deceptive prediction error: {e}")
        d_pred = 0
        d_proba = [0.5, 0.5]

    if d_pred == 0:
        category = 'Human Truthful'
        confidence = d_proba[0]
    else:
        category = 'Human Deceptive'
        confidence = d_proba[1]

    return {
        'category': category,
        'confidence': confidence,
        'probabilities': {'truthful': d_proba[0], 'deceptive': d_proba[1]}
    }

# --------------------------------------------------------------
# Scraper configuration and helper functions (unchanged)
# --------------------------------------------------------------
HEADLESS = True

graph_config = {
    "llm": {
        "model": "ollama/llama3",
        "temperature": 0,
        "format": "json",
    },
    "verbose": True,
    "headless": HEADLESS,
    "loader_kwargs": {
        "requires_js_support": True,
        "timeout": 150000,
        "wait": 8000,
        "retry_limit": 5,
        "slow_mo": 5000,
    }
}

REVIEW_KEYWORDS = [
    "recommend", "love", "hate", "worth", "waste", "excellent",
    "terrible", "amazing", "awful", "disappointed", "satisfied",
    "happy", "unhappy", "pleased", "impressed", "regret",
    "stars", "rating", "out of 5", "⭐",
    "bought", "purchased", "ordered", "received", "arrived",
    "delivery", "shipping", "returned", "refund",
    "product", "quality", "works great", "does not work",
    "review", "verified purchase", "helpful",
]

NOISE_PATTERNS = [
    r"^(home|shop|cart|account|login|sign in|sign up|menu|search|filter|sort by|category|categories|back to top|subscribe|newsletter|follow us|contact|about|faq|return policy|privacy policy|terms)$",
    r"^\d+$",
    r"^[\$€£¥]\s*[\d,\.]+$",
    r"^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w*\s+\d{1,2},?\s*\d{4}$",
    r"^\s*$",
]

_noise_re = re.compile("|".join(NOISE_PATTERNS), re.IGNORECASE)

async def run_scraper(url: str, prompt: str, timeout: int = 150):
    def sync_scrape():
        return SmartScraperGraph(prompt=prompt, source=url, config=graph_config).run()
    return await asyncio.wait_for(asyncio.to_thread(sync_scrape), timeout=timeout)

REVIEW_SELECTORS = [
    "[data-hook='review']",
    ".review", ".reviews", ".review-body", ".review-text",
    ".customer-review", ".user-review", ".product-review",
    "[class*='review']", "[id*='review']",
    ".comment", ".testimonial",
    "[class*='comment']", "[class*='testimonial']",
    ".rating-text", ".feedback",
]

def fallback_extract_reviews(url: str) -> str:
    if not FALLBACK_ENABLED:
        return ""
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        resp = requests.get(url, headers=headers, timeout=45)
        if resp.status_code != 200:
            return ""
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header",
                         "noscript", "aside", "form", "iframe", "button",
                         "meta", "link"]):
            tag.decompose()
        collected = []
        for selector in REVIEW_SELECTORS:
            nodes = soup.select(selector)
            for node in nodes:
                text = node.get_text(separator=" ", strip=True)
                if len(text) > 40:
                    collected.append(text)
        if collected:
            return "\n\n".join(collected)
        candidates = []
        for tag in soup.find_all(["p", "span", "div", "li", "blockquote"]):
            if len(tag.find_all(["p", "div"])) > 3:
                continue
            text = tag.get_text(separator=" ", strip=True)
            if is_likely_review(text):
                candidates.append(text)
        seen = set()
        deduped = []
        for c in candidates:
            key = c[:120]
            if key not in seen:
                seen.add(key)
                deduped.append(c)
        return "\n\n".join(deduped)
    except Exception as e:
        print(f"Fallback error: {e}")
        return ""

def is_likely_review(text: str) -> bool:
    text = text.strip()
    if len(text) < 60:
        return False
    if _noise_re.search(text):
        return False
    lower = text.lower()
    NON_REVIEW_SIGNALS = [
        "add to cart", "add to bag", "buy now", "out of stock",
        "free shipping", "ships to", "sold by", "in stock",
        "follow us", "subscribe", "sign up for", "newsletter",
        "©", "all rights reserved", "privacy policy", "terms of service",
        "cookie", "javascript", "browser", "enable cookies",
    ]
    if any(sig in lower for sig in NON_REVIEW_SIGNALS):
        return False
    alpha_ratio = sum(c.isalpha() for c in text) / max(len(text), 1)
    if alpha_ratio < 0.4:
        return False
    if any(kw in lower for kw in REVIEW_KEYWORDS):
        return True
    first_person = bool(re.search(r"\b(i |i'|i'm|i've|my |me |we |our )\b", lower))
    if first_person and len(text) > 80:
        return True
    sentence_count = len(re.findall(r"[.!?]+", text))
    if sentence_count >= 2 and len(text) > 120:
        return True
    return False

def split_into_review_blocks(text: str, min_len: int = 50) -> list[str]:
    if not text:
        return []
    if "\n\n" in text:
        raw_blocks = [b.strip() for b in text.split("\n\n")]
    elif "\n" in text:
        raw_blocks = [b.strip() for b in text.split("\n")]
    else:
        parts = re.split(r"\.\s+", text)
        raw_blocks = []
        current = ""
        for part in parts:
            if len(current) + len(part) < 300:
                current += part + ". "
            else:
                if len(current) > min_len:
                    raw_blocks.append(current.strip())
                current = part + ". "
        if current and len(current) > min_len:
            raw_blocks.append(current.strip())
    review_blocks = [b for b in raw_blocks if len(b) >= min_len and is_likely_review(b)]
    print(f"🔍 {len(raw_blocks)} raw blocks → {len(review_blocks)} review blocks after filtering")
    return review_blocks

# --------------------------------------------------------------
# API endpoints
# --------------------------------------------------------------
@app.get("/")
def health():
    return {"status": "online"}

@app.post("/analyze")
async def analyze_url(payload: URLPayload):
    if deceptive_model is None:
        raise HTTPException(500, "Model missing from Models/ folder")
    if not payload.url.strip():
        raise HTTPException(400, "Empty URL")

    extracted_text = ""

    scraper_prompt = (
        "Extract only customer reviews from this webpage. "
        "Do not include product descriptions, navigation links, prices, "
        "category names, or any other non-review content. "
        "Return each review as plain text separated by two newlines. "
        "Return a JSON object with a single key 'review_text' whose value "
        "is the combined review text. "
        "If no customer reviews are found, return {\"review_text\": \"\"}."
    )

    try:
        print(f"🕸️ Scraping: {payload.url}")
        result = await run_scraper(payload.url, scraper_prompt, timeout=150)
        if isinstance(result, dict):
            extracted_text = result.get("review_text", "")
        elif isinstance(result, str):
            extracted_text = result
        if extracted_text:
            extracted_text = re.sub(r"\n\s*\n", "\n\n", extracted_text)
            extracted_text = re.sub(r" +", " ", extracted_text)
            print(f"✅ Scraper extracted {len(extracted_text)} chars")
    except Exception as e:
        print(f"❌ Scraper error: {e} – using fallback")
        extracted_text = ""

    if not extracted_text or len(extracted_text.strip()) < 100:
        print("🔁 Running fallback text extraction")
        extracted_text = fallback_extract_reviews(payload.url)

    if not extracted_text or len(extracted_text.strip()) < 100:
        print("❌ No review text extracted")
        raise HTTPException(422, "Could not extract customer reviews from the page.")

    blocks = split_into_review_blocks(extracted_text, min_len=50)
    print(f"\n📝 {len(blocks)} review blocks ready for classification")

    if not blocks:
        raise HTTPException(422, "No customer review blocks found on this page.")

    # --------------------------------------------------------------
    # Use the NEW combined prediction function for each block
    # --------------------------------------------------------------
    counts = {"AI-generated": 0, "Human Truthful": 0, "Human Deceptive": 0}
    for idx, block in enumerate(blocks[:20], 1):
        result = predict_review_combined(block)
        category = result['category']
        counts[category] += 1
        short = block[:80].replace("\n", " ") + ("..." if len(block) > 80 else "")
        print(f"  Block #{idx}: {short} -> {category} (conf: {result['confidence']:.2f})")

    total = len(blocks[:20])
    truthful_pct = round(counts["Human Truthful"] / total * 100, 1)
    deceptive_pct = round(counts["Human Deceptive"] / total * 100, 1)
    ai_pct = round(counts["AI-generated"] / total * 100, 1)
    trust_score = truthful_pct  # same as before

    if trust_score >= 75:
        overall_status = "SAFE"
        status_color = "#22c55e"
    elif trust_score >= 50:
        overall_status = "CAUTION"
        status_color = "#f97316"
    else:
        overall_status = "UNSAFE"
        status_color = "#ef4444"

    print(f"🏁 Results: Truthful {truthful_pct}%, Deceptive {deceptive_pct}%, AI {ai_pct}%")

    return {
        "status": "success",
        "verdict": overall_status,
        "confidence": f"{trust_score}%",
        "badge_color": status_color,
        "metrics": {
            "truthful_pct": truthful_pct,
            "deceptive_pct": deceptive_pct,
            "ai_pct": ai_pct,
            "review_count": total,
        },
    }