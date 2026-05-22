"""
Embedding Generator Script
Precomputes job embeddings for the entire dataset and saves to pickle.
Run this script whenever jobs.csv is updated.
"""

import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import time
import sys
import io

# Fix Windows Unicode encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def main():
    print("=" * 60)
    print("  CareerTwinAI - Job Embedding Generator")
    print("=" * 60)

    print("\nLoading jobs dataset...")
    jobs = pd.read_csv("database/jobs.csv")
    print(f"  Found {len(jobs)} job roles across {jobs['category'].nunique()} categories")

    print("\nLoading Sentence-Transformer model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    print("  Model loaded successfully!")

    print(f"\nGenerating embeddings for {len(jobs)} jobs...")
    start = time.time()

    texts = []
    for _, row in jobs.iterrows():
        text = f"{row['title']} {row['skills']}"
        if 'description' in row and pd.notna(row['description']):
            text += f" {row['description']}"
        texts.append(text)

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True,
        batch_size=32
    )

    jobs["embedding"] = list(embeddings)
    elapsed = time.time() - start
    print(f"  Generated {len(embeddings)} embeddings in {elapsed:.1f}s")

    output_path = "database/jobs_with_embeddings.pkl"
    jobs.to_pickle(output_path)
    print(f"\nSaved to {output_path}")

    print("\n" + "=" * 60)
    print("  Embedding generation complete!")
    print(f"  {len(jobs)} jobs | {jobs['category'].nunique()} categories")
    print(f"  Embedding dimension: {embeddings[0].shape[0]}")
    print("=" * 60)


if __name__ == "__main__":
    main()