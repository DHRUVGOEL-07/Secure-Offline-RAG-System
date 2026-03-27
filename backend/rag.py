import numpy as np
import faiss
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

# Load embedding model once (offline after first download)
embedder = SentenceTransformer("all-MiniLM-L6-v2")


# =========================
# 1️⃣ CHUNKING (Clause-Friendly)
# =========================
def chunk_pages(pages, chunk_size=250, overlap=40):
    """
    Splits document pages into overlapping chunks.
    Keeps legal clauses more intact.    
    """
    chunks = []

    for page in pages:
        words = page["content"].split()
        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk_text = " ".join(words[start:end])

            chunks.append({
                "page": page["page"],
                "text": chunk_text
            })

            start = end - overlap

    return chunks


# =========================
# 2️⃣ BUILD HYBRID INDEXES
# =========================
def build_indexes(chunks):
    """
    Builds:
    - FAISS vector index (semantic search)
    - BM25 index (keyword search)
    """
    texts = [c["text"] for c in chunks]

    # ---- Semantic embeddings ----
    embeddings = embedder.encode(texts, show_progress_bar=True)
    embeddings = np.array(embeddings).astype("float32")

    faiss_index = faiss.IndexFlatL2(embeddings.shape[1])
    faiss_index.add(embeddings)

    # ---- Keyword index ----
    tokenized = [text.split() for text in texts]
    bm25 = BM25Okapi(tokenized)

    return faiss_index, bm25, embeddings


# =========================
# 3️⃣ HYBRID SEARCH
# =========================
def hybrid_search(query, chunks, faiss_index, bm25, embeddings, top_k=5):
    """
    Combines:
    - Semantic similarity (FAISS)
    - Keyword relevance (BM25)
    """
    # Semantic search
    query_vec = embedder.encode([query])
    query_vec = np.array(query_vec).astype("float32")

    _, semantic_ids = faiss_index.search(query_vec, top_k)

    # Keyword search
    keyword_scores = bm25.get_scores(query.split())
    keyword_ids = sorted(
        range(len(keyword_scores)),
        key=lambda i: keyword_scores[i],
        reverse=True
    )[:top_k]

    # Merge results
    final_ids = list(set(semantic_ids[0]) | set(keyword_ids))

    return [chunks[i] for i in final_ids]
