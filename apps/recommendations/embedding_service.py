from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def build_product_text(product) -> str:
    skin_types = []
    if product.skin_dry:         skin_types.append('dry')
    if product.skin_oily:        skin_types.append('oily')
    if product.skin_normal:      skin_types.append('normal')
    if product.skin_combination: skin_types.append('combination')
    if product.skin_sensitive:   skin_types.append('sensitive')

    return (
        f"{product.name} {product.brand} {product.category} "
        f"skin_type:{' '.join(skin_types)} "
        f"ingredients: {product.ingredients or ''}"
    )

def embed_product(product) -> list:
    text = build_product_text(product)
    return model.encode(text).tolist()

def embed_profile(profile) -> list:
    concerns = profile.concerns.values_list('name', flat=True)
    text = (
        f"skin_type:{profile.skin_type} "
        f"climate:{profile.climate} "
        f"concerns: {' '.join(concerns)}"
    )
    return model.encode(text).tolist()