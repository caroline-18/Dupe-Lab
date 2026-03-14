from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize
import numpy as np

_vectorizer = TfidfVectorizer(max_features=512)

def embed_profile(text):
    """Embed a single text string into a vector."""
    vector = _vectorizer.fit_transform([text]).toarray()
    return normalize(vector).astype(np.float32)[0]

def get_embeddings(texts):
    """Embed a list of texts into vectors."""
    matrix = _vectorizer.fit_transform(texts).toarray()
    return normalize(matrix).astype(np.float32)