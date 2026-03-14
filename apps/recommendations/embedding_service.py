from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize
import numpy as np

_vectorizer = None
_matrix = None
_ids = None

def get_embeddings(texts):
    vectorizer = TfidfVectorizer(max_features=512)
    matrix = vectorizer.fit_transform(texts).toarray()
    return normalize(matrix).astype(np.float32)