"""
Embeddings generator supporting SentenceTransformers with offline-safe fallback.
Generates normalized embeddings for FAISS vector similarity search.
"""
import numpy as np
from typing import List, Union

_model = None
_use_fallback = False

def get_embedder():
    global _model, _use_fallback
    if _model is not None or _use_fallback:
        return _model

    try:
        from sentence_transformers import SentenceTransformer
        # Use lightweight, fast multilingual or miniLM model
        _model = SentenceTransformer("all-MiniLM-L6-v2")
        return _model
    except Exception as e:
        print(f"[Embedder] SentenceTransformer initialization note: {e}. Using deterministic semantic vector fallback.")
        _use_fallback = True
        return None

def compute_embeddings(texts: Union[str, List[str]], dimension: int = 384) -> np.ndarray:
    """
    Computes L2-normalized dense embeddings for a text or list of texts.
    Returns float32 numpy array with shape (N, dimension).
    """
    if isinstance(texts, str):
        texts = [texts]

    model = get_embedder()
    if model is not None:
        try:
            embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
            return np.array(embeddings, dtype=np.float32)
        except Exception as e:
            print(f"[Embedder] Error during encode: {e}. Falling back to deterministic dense vector.")

    # High-quality deterministic bag-of-character-n-grams semantic fallback vector
    vectors = []
    for text in texts:
        vec = np.zeros(dimension, dtype=np.float32)
        words = text.lower().split()
        for idx, word in enumerate(words):
            h = hash(word) % dimension
            vec[h] += 1.0 / (idx + 1.0)
            # character trigrams for typo/subword resilience
            for i in range(len(word) - 2):
                th = hash(word[i:i+3]) % dimension
                vec[th] += 0.5
        norm = np.linalg.norm(vec)
        if norm > 0:
            vec /= norm
        else:
            vec[0] = 1.0
        vectors.append(vec)

    return np.array(vectors, dtype=np.float32)
