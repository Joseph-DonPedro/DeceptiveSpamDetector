# custom_transformers.py
import re
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from scipy.sparse import hstack, csr_matrix
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download VADER if not already present
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

sid = SentimentIntensityAnalyzer()

def clean_text_for_tfidf(text):
    """Basic cleaning for TF-IDF (lowercase, remove URLs/punctuation)."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

class MetaFeatureExtractor(BaseEstimator, TransformerMixin):
    """Extract linguistic features from raw text (keeps original case/punctuation)."""
    def fit(self, X, y=None):
        return self

    def transform(self, X, y=None):
        features = []
        for doc in X:
            if not isinstance(doc, str):
                doc = ""
            words = doc.split()
            doc_len = len(words) + 1e-5

            # Punctuation ratios
            num_excl = doc.count('!') / doc_len
            num_quest = doc.count('?') / doc_len
            upper_ratio = sum(1 for c in doc if c.isupper()) / (len(doc) + 1e-5)

            # Pronoun counts (normalised)
            doc_lower = doc.lower()
            pronoun_i = doc_lower.count(' i ') + doc_lower.count(" i'm ") + doc_lower.count(" i've ")
            pronoun_we = doc_lower.count(' we ') + doc_lower.count(" we're ")
            pronoun_you = doc_lower.count(' you ') + doc_lower.count(" you're ")
            pronoun_they = doc_lower.count(' they ') + doc_lower.count(" they're ")

            # VADER sentiment
            sentiment = sid.polarity_scores(doc)
            compound = sentiment['compound']
            pos_score = sentiment['pos']
            neg_score = sentiment['neg']
            neu_score = sentiment['neu']

            features.append([
                num_excl, num_quest, upper_ratio,
                pronoun_i / doc_len, pronoun_we / doc_len,
                pronoun_you / doc_len, pronoun_they / doc_len,
                compound, pos_score, neg_score, neu_score
            ])
        return np.array(features, dtype=np.float64)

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