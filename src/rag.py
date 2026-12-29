"""Task 2: paragraph chunks -> embeddings -> ChromaDB -> cited answers."""
import os
import re
from functools import lru_cache

if os.getenv("VERCEL"):
    os.environ["HOME"] = "/tmp"  # only /tmp is writable; the model is cached there
import chromadb
from .analysis import DATA
from .llm import ask

MAX_DISTANCE = float(os.getenv("MAX_DISTANCE", "0.75"))  # tune this
NO_ANSWER = "I don't have enough information in the company documents to answer that."

def load_chunks():
    chunks = []
    for path in sorted((DATA / "Knowledge_Base").glob("*.txt")):
        parts = re.split(r"\n\s*\n", path.read_text(encoding="utf-8"))
        if path.stem == "Product_Catalog":
            parts = [path.read_text(encoding="utf-8")]
        parts = [p.strip() for p in parts if p.strip()]
        for i, text in enumerate(parts, 1):
            chunks.append({"id": f"{path.stem}#{i}", "text": text,
                           "title": path.stem.replace("_", " ")})
    return chunks

@lru_cache(maxsize=1)
def collection():
    # Chroma's default embedding model is all-MiniLM-L6-v2 (downloads on first run)
    col = chromadb.EphemeralClient().get_or_create_collection(
        "policies", metadata={"hnsw:space": "cosine"})
    chunks = load_chunks()
    col.upsert(ids=[c["id"] for c in chunks],
               documents=[f"{c['title']}: {c['text']}" for c in chunks])
    return col

def retrieve(question, k=5):
    res = collection().query(query_texts=[question], n_results=k)
    return [{"source": i, "text": d, "distance": s}
            for i, d, s in zip(res["ids"][0], res["documents"][0], res["distances"][0])]

def answer(question):
    hits = [h for h in retrieve(question) if h["distance"] <= MAX_DISTANCE]
    if not hits:
        return NO_ANSWER
    context = "\n\n".join(f"[{h['source']}] {h['text']}" for h in hits)
    reply = ask("Answer only from the context. Cite source ids in square brackets after each claim. "
                "Keep change-of-mind returns separate from defect warranty claims, and state conditions. "
                f"If the context is not enough, reply exactly: {NO_ANSWER}",
                f"Context:\n{context}\n\nQuestion: {question}")
    return reply or "No LLM available. Most relevant passages:\n\n" + context
