import faiss
import numpy as np
from apps.products.models import Product

_index = None
_product_ids = []

def build_index():
    global _index, _product_ids
    products = list(Product.objects.exclude(embedding=None))
    
    if not products:
        print("No products with embeddings found.")
        return

    vectors = np.array([p.embedding for p in products], dtype='float32')
    faiss.normalize_L2(vectors)

    _index = faiss.IndexFlatIP(vectors.shape[1])
    _index.add(vectors)
    _product_ids = [p.id for p in products]
    print(f"Index built with {len(_product_ids)} products.")

def search(query_vector: list, k: int = 10):
    global _index, _product_ids
    if _index is None:
        build_index()
    if _index is None:
        return []

    q = np.array([query_vector], dtype='float32')
    faiss.normalize_L2(q)
    scores, indices = _index.search(q, k)
    return [(_product_ids[i], float(scores[0][j]))
            for j, i in enumerate(indices[0]) if i != -1]