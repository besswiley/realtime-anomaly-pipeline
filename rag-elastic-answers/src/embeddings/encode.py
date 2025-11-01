from sentence_transformers import SentenceTransformer
import numpy as np

_model = None

def get_model(name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    global _model
    if _model is None:
        _model = SentenceTransformer(name)
    return _model

def embed_texts(texts):
    return np.array(get_model().encode(texts, normalize_embeddings=True)).tolist()
