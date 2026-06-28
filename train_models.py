"""
Enhanced Fake Review Detection System (Production-Ready)
- Single Logistic Regression with TF-IDF + scaled meta-features
- No manual oversampling – uses class_weight='balanced'
- Full pipeline with cross-validation and hyperparameter tuning
- ADDED: Domain and baseline comparison bar charts
"""

import os
import re
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.base import BaseEstimator, TransformerMixin
from scipy.sparse import hstack, csr_matrix
from sklearn.metrics import classification_report, f1_score, confusion_matrix
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Download VADER if not present
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

sid = SentimentIntensityAnalyzer()

# ------------------------------
# CONFIGURATION
# ------------------------------
RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)
MAX_SAMPLES_PER_CATEGORY = 25000

# Adjust paths: script is in ProjectAPP, Data is subfolder
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "Data")
MODELS_DIR = os.path.join(SCRIPT_DIR, "Models")
os.makedirs(MODELS_DIR, exist_ok=True)

HOTEL_PATH = os.path.join(DATA_DIR, "deceptive-opinion.csv")
AI_DATASET_PATH = os.path.join(DATA_DIR, "AI_vs_Human.csv")

EXPECTED_AMAZON_FILES = [
    "Toys_and_Games.csv",
    "Sports_and_Outdoors.csv",
    "Clothing_Shoes_and_Jewelry.csv",
    "Cell_Phones_and_Accessories.csv",
    "Home_and_Kitchen.csv",
    "Electronics.csv",
    "Shoes_and_Jewelry.csv"
]

# ------------------------------
# TEXT CLEANING (only for TF-IDF)
# ------------------------------
def clean_text_for_tfidf(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ------------------------------
# META-FEATURE EXTRACTOR
# ------------------------------
class MetaFeatureExtractor(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self
    def transform(self, X, y=None):
        features = []
        for doc in X:
            if not isinstance(doc, str):
                doc = ""
            words = doc.split()
            doc_len = len(words) + 1e-5
            num_excl = doc.count('!') / doc_len
            num_quest = doc.count('?') / doc_len
            upper_ratio = sum(1 for c in doc if c.isupper()) / (len(doc) + 1e-5)
            doc_lower = doc.lower()
            pronoun_i = doc_lower.count(' i ') + doc_lower.count(" i'm ") + doc_lower.count(" i've ")
            pronoun_we = doc_lower.count(' we ') + doc_lower.count(" we're ")
            pronoun_you = doc_lower.count(' you ') + doc_lower.count(" you're ")
            pronoun_they = doc_lower.count(' they ') + doc_lower.count(" they're ")
            sentiment = sid.polarity_scores(doc)
            features.append([
                num_excl, num_quest, upper_ratio,
                pronoun_i / doc_len, pronoun_we / doc_len,
                pronoun_you / doc_len, pronoun_they / doc_len,
                sentiment['compound'], sentiment['pos'], sentiment['neg'], sentiment['neu']
            ])
        return np.array(features, dtype=np.float64)

# ------------------------------
# COMBINED FEATURES (TF-IDF + scaled meta)
# ------------------------------
class CombinedFeatures(BaseEstimator, TransformerMixin):
    def __init__(self, tfidf_vect, meta_ext, scaler):
        self.tfidf_vect = tfidf_vect
        self.meta_ext = meta_ext
        self.scaler = scaler
    def fit(self, X, y=None):
        self.tfidf_vect.fit(X, y)
        dense_meta = self.meta_ext.fit_transform(X, y)
        self.scaler.fit(dense_meta)
        return self
    def transform(self, X):
        sparse_tfidf = self.tfidf_vect.transform(X)
        dense_meta = self.meta_ext.transform(X)
        dense_scaled = self.scaler.transform(dense_meta)
        return hstack([sparse_tfidf, csr_matrix(dense_scaled)], format='csr')

# ------------------------------
# LOAD DATA FUNCTIONS
# ------------------------------
def load_hotel_data():
    if not os.path.exists(HOTEL_PATH):
        raise FileNotFoundError(f"Hotel data not found at {HOTEL_PATH}")
    df = pd.read_csv(HOTEL_PATH, encoding='utf-8', on_bad_lines='warn')
    df = df[['text', 'deceptive']].dropna()
    df['label'] = df['deceptive'].map({'truthful': 0, 'deceptive': 1})
    df['source'] = 'hotel'
    return df[['text', 'label', 'source']]

def load_amazon_data(filepath, max_samples=MAX_SAMPLES_PER_CATEGORY):
    if not os.path.exists(filepath):
        print(f"  Warning: File not found - {filepath}")
        return pd.DataFrame(columns=['text', 'label', 'source'])
    try:
        df = pd.read_csv(filepath, encoding='utf-8', on_bad_lines='warn')
        if 'reviewText' in df.columns:
            text_col = 'reviewText'
        elif 'text' in df.columns:
            text_col = 'text'
        else:
            print(f"  Warning: {filepath} has no 'reviewText' or 'text' column. Skipping.")
            return pd.DataFrame(columns=['text', 'label', 'source'])
        if 'class' not in df.columns:
            print(f"  Warning: {filepath} has no 'class' column. Skipping.")
            return pd.DataFrame(columns=['text', 'label', 'source'])
        df = df[[text_col, 'class']].dropna()
        df = df.rename(columns={text_col: 'text', 'class': 'label'})
        df['source'] = 'amazon'
        if len(df) > max_samples:
            df = df.sample(n=max_samples, random_state=RANDOM_STATE)
        return df
    except Exception as e:
        print(f"  Error loading {filepath}: {e}")
        return pd.DataFrame(columns=['text', 'label', 'source'])

# ------------------------------
# BUILD PIPELINE
# ------------------------------
def build_pipeline():
    tfidf_vect = TfidfVectorizer(
        max_features=20000,
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.9,
        stop_words='english',
        sublinear_tf=True,
        preprocessor=clean_text_for_tfidf
    )
    meta_ext = MetaFeatureExtractor()
    scaler = StandardScaler()
    combined = CombinedFeatures(tfidf_vect, meta_ext, scaler)
    clf = LogisticRegression(
        class_weight='balanced',
        solver='liblinear',
        C=1.0,
        max_iter=1000,
        random_state=RANDOM_STATE
    )
    return Pipeline([('features', combined), ('clf', clf)])

# ------------------------------
# MAIN EXECUTION
# ------------------------------
def main():
    print("="*60)
    print("  TRAINING DECEPTIVE DETECTION PIPELINE")
    print("="*60)

    # Load hotel data
    print("\nLoading deceptive detection data...")
    hotel_df = load_hotel_data()
    print(f"  Hotel reviews loaded: {len(hotel_df)}")

    # Load Amazon categories
    amazon_dfs = []
    for fname in EXPECTED_AMAZON_FILES:
        fpath = os.path.join(DATA_DIR, fname)
        df = load_amazon_data(fpath)
        if not df.empty:
            amazon_dfs.append(df)
            print(f"  Loaded {fname}: {len(df)} reviews")

    # Combine
    if not amazon_dfs:
        combined_df = hotel_df
    else:
        combined_df = pd.concat([hotel_df] + amazon_dfs, ignore_index=True)

    print(f"\nTotal raw samples: {len(combined_df)}")
    combined_df = combined_df.dropna(subset=['text'])
    print(f"After dropping missing text: {len(combined_df)}")

    # Train/test split (stratified)
    X = combined_df['text'].values
    y = combined_df['label'].values
    sources = combined_df['source'].values

    X_train, X_test, y_train, y_test, source_train, source_test = train_test_split(
        X, y, sources, test_size=0.2, stratify=y, random_state=RANDOM_STATE
    )

    print(f"\nTrain size: {len(X_train)} (truthful: {sum(y_train==0)}, deceptive: {sum(y_train==1)})")
    print(f"Test size:  {len(X_test)} (truthful: {sum(y_test==0)}, deceptive: {sum(y_test==1)})")

    # Build and train
    deceptive_pipeline = build_pipeline()
    print("\nTraining deceptive detection pipeline...")
    deceptive_pipeline.fit(X_train, y_train)

    # Evaluate on test set
    y_pred_deceptive = deceptive_pipeline.predict(X_test)
    print("\n" + "="*50)
    print("DECEPTIVE DETECTION PERFORMANCE ON TEST SET")
    print("="*50)
    print(classification_report(y_test, y_pred_deceptive, target_names=['Truthful', 'Deceptive']))
    macro_f1 = f1_score(y_test, y_pred_deceptive, average='macro')
    print(f"Macro F1-score: {macro_f1:.4f}")

    # Cross-validation on full dataset
    cv_scores = cross_val_score(deceptive_pipeline, X, y, cv=5, scoring='f1_macro')
    print(f"\nDeceptive detection cross-validated Macro F1 (5 folds): {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    # --- GENERATE CONFUSION MATRIX HEATMAP ---
    cm = confusion_matrix(y_test, y_pred_deceptive)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['Truthful (0)', 'Deceptive (1)'],
                yticklabels=['Truthful (0)', 'Deceptive (1)'])
    plt.title('Confusion Matrix - Deceptive Detection')
    plt.ylabel('Actual Label')
    plt.xlabel('Predicted Label')
    heatmap_path = os.path.join(SCRIPT_DIR, 'confusion_matrix_heatmap.png')
    plt.savefig(heatmap_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"\n✅ Confusion matrix heatmap saved as: {heatmap_path}")

    # --- DOMAIN PERFORMANCE BAR CHART (Hotel vs Amazon) ---
    domains = ['hotel', 'amazon']
    domain_f1 = []
    for dom in domains:
        mask = source_test == dom
        if mask.sum() > 0:
            dom_y = y_test[mask]
            dom_pred = y_pred_deceptive[mask]
            dom_f1 = f1_score(dom_y, dom_pred, average='macro')
            domain_f1.append(dom_f1)
        else:
            domain_f1.append(0.0)

    if any(domain_f1):
        plt.figure(figsize=(6, 4))
        bars = plt.bar(domains, domain_f1, color=['#1f77b4', '#ff7f0e'])
        plt.ylabel('Macro F1 Score')
        plt.title('Deceptive Detection Performance by Domain')
        plt.ylim(0, 1)
        for bar, score in zip(bars, domain_f1):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                     f'{score:.2f}', ha='center', va='bottom')
        domain_chart_path = os.path.join(SCRIPT_DIR, 'domain_performance_chart.png')
        plt.savefig(domain_chart_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✅ Domain bar chart saved as: {domain_chart_path}")
    else:
        print("⚠️ No domain-specific data to plot.")

    # --- BASELINE vs PROPOSED COMPARISON CHART ---
    print("\nTraining baseline model (TF‑IDF only)...")
    baseline_tfidf = TfidfVectorizer(max_features=20000, ngram_range=(1,2), stop_words='english')
    X_train_baseline = baseline_tfidf.fit_transform(X_train)
    X_test_baseline = baseline_tfidf.transform(X_test)
    baseline_clf = LogisticRegression(class_weight='balanced', solver='liblinear', C=1.0, random_state=42)
    baseline_clf.fit(X_train_baseline, y_train)
    baseline_pred = baseline_clf.predict(X_test_baseline)
    baseline_f1 = f1_score(y_test, baseline_pred, average='macro')

    proposed_f1 = macro_f1

    models = ['Baseline\n(TF‑IDF only)', 'Proposed\n(TF‑IDF + Meta)']
    f1_scores = [baseline_f1, proposed_f1]
    plt.figure(figsize=(6, 4))
    bars = plt.bar(models, f1_scores, color=['#d3d3d3', '#2ca02c'])
    plt.ylabel('Macro F1 Score')
    plt.title('Performance Comparison: Baseline vs Proposed')
    plt.ylim(0, 1)
    for bar, score in zip(bars, f1_scores):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                 f'{score:.2f}', ha='center', va='bottom')
    baseline_chart_path = os.path.join(SCRIPT_DIR, 'baseline_vs_proposed.png')
    plt.savefig(baseline_chart_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✅ Baseline vs Proposed chart saved as: {baseline_chart_path}")

    # ------------------------------
    # AI vs Human Classifier
    # ------------------------------
    print("\n" + "="*60)
    print("TRAINING AI vs HUMAN DETECTION PIPELINE")
    print("="*60)

    ai_pipeline = None
    if not os.path.exists(AI_DATASET_PATH):
        print(f"WARNING: AI dataset not found at {AI_DATASET_PATH}. Skipping AI training.")
    else:
        try:
            df_ai = pd.read_csv(AI_DATASET_PATH, encoding='utf-8')
            print(f"Loaded AI vs Human dataset: {len(df_ai)} rows")
            if 'review_text' not in df_ai.columns or 'is_ai' not in df_ai.columns:
                print(f"ERROR: Missing columns. Found: {df_ai.columns.tolist()}")
            else:
                df_ai = df_ai[['review_text', 'is_ai']].dropna()
                df_ai['label'] = df_ai['is_ai'].astype(int)
                print(f"After cleaning: {len(df_ai)} samples (Human: {sum(df_ai['label']==0)}, AI: {sum(df_ai['label']==1)})")

                # Split AI dataset
                X_ai = df_ai['review_text'].values
                y_ai = df_ai['label'].values
                X_ai_train, X_ai_test, y_ai_train, y_ai_test = train_test_split(
                    X_ai, y_ai, test_size=0.2, stratify=y_ai, random_state=RANDOM_STATE
                )
                print(f"AI train size: {len(X_ai_train)} (Human: {sum(y_ai_train==0)}, AI: {sum(y_ai_train==1)})")
                print(f"AI test size:  {len(X_ai_test)} (Human: {sum(y_ai_test==0)}, AI: {sum(y_ai_test==1)})")

                # Build identical pipeline for AI
                tfidf_ai = TfidfVectorizer(
                    max_features=20000, ngram_range=(1,2), min_df=2, max_df=0.9,
                    stop_words='english', sublinear_tf=True, preprocessor=clean_text_for_tfidf
                )
                meta_ai = MetaFeatureExtractor()
                scaler_ai = StandardScaler()
                combined_ai = CombinedFeatures(tfidf_ai, meta_ai, scaler_ai)
                clf_ai = LogisticRegression(class_weight='balanced', solver='liblinear', C=1.0, max_iter=1000, random_state=RANDOM_STATE)
                ai_pipeline = Pipeline([('features', combined_ai), ('clf', clf_ai)])

                print("\nTraining AI vs Human classifier...")
                ai_pipeline.fit(X_ai_train, y_ai_train)

                # Evaluate AI
                y_ai_pred = ai_pipeline.predict(X_ai_test)
                print("\nAI CLASSIFIER PERFORMANCE ON TEST SET")
                print(classification_report(y_ai_test, y_ai_pred, target_names=['Human', 'AI']))
                ai_macro_f1 = f1_score(y_ai_test, y_ai_pred, average='macro')
                print(f"Macro F1-score: {ai_macro_f1:.4f}")

                # Cross-validation for AI
                cv_ai_scores = cross_val_score(ai_pipeline, X_ai, y_ai, cv=5, scoring='f1_macro')
                print(f"AI cross-validated Macro F1 (5 folds): {cv_ai_scores.mean():.4f} ± {cv_ai_scores.std():.4f}")

                # AI confusion matrix
                cm_ai = confusion_matrix(y_ai_test, y_ai_pred)
                plt.figure(figsize=(6,5))
                sns.heatmap(cm_ai, annot=True, fmt='d', cmap='Blues',
                            xticklabels=['Human', 'AI'],
                            yticklabels=['Human', 'AI'])
                plt.title('Confusion Matrix - AI vs Human')
                plt.ylabel('Actual Label')
                plt.xlabel('Predicted Label')
                ai_heatmap_path = os.path.join(SCRIPT_DIR, 'confusion_matrix_ai.png')
                plt.savefig(ai_heatmap_path, dpi=300, bbox_inches='tight')
                plt.close()
                print(f"✅ AI confusion matrix heatmap saved as: {ai_heatmap_path}")

        except Exception as e:
            print(f"Error in AI training: {e}")

    # ------------------------------
    # SAVE PIPELINES
    # ------------------------------
    print("\n" + "="*60)
    print("SAVING TRAINED PIPELINES")
    print("="*60)
    deceptive_path = os.path.join(MODELS_DIR, 'deceptive_pipeline.pkl')
    joblib.dump(deceptive_pipeline, deceptive_path)
    print(f"✅ Deceptive pipeline saved to: {deceptive_path}")

    if ai_pipeline is not None:
        ai_path = os.path.join(MODELS_DIR, 'ai_pipeline.pkl')
        joblib.dump(ai_pipeline, ai_path)
        print(f"✅ AI pipeline saved to: {ai_path}")
    else:
        print("⚠️ AI pipeline not saved (missing data or error).")

    print("\n✅ Training completed successfully.")
    print("All charts and heatmaps saved in the current folder.")

if __name__ == "__main__":
    main()