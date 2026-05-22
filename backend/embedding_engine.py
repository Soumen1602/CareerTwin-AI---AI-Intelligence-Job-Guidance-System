"""
Embedding Engine Module
Handles sentence embedding generation using Sentence-Transformers.
Uses all-MiniLM-L6-v2 for fast, high-quality semantic embeddings.
"""

import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer


# Cache model so it loads only once across the entire Streamlit session
@st.cache_resource
def load_model():
    """Load the sentence transformer model (cached)."""
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model


def get_embedding(text):
    """Generate embedding for a single text."""
    model = load_model()
    embedding = model.encode(text, normalize_embeddings=True)
    return embedding


def get_embeddings_batch(texts):
    """Generate embeddings for a batch of texts (more efficient)."""
    model = load_model()
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False,
        batch_size=32
    )
    return embeddings


def cosine_sim(embedding1, embedding2):
    """Calculate cosine similarity between two embeddings."""
    # Since embeddings are already normalized, dot product = cosine similarity
    return float(np.dot(embedding1, embedding2))