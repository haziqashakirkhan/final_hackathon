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
    try:
        res = collection().query(query_texts=[question], n_results=k)
        return [{"source": i, "text": d, "distance": s}
                for i, d, s in zip(res["ids"][0], res["documents"][0], res["distances"][0])]
    except Exception as exc:
        # Serverless hosts may block or time out while Chroma initializes its
        # default embedding model. Keep policy questions answerable from the
        # bundled files when vector retrieval is unavailable.
        print(f"Vector retrieval unavailable; using keyword search: {exc}")
        ignored = {"a", "an", "and", "are", "as", "at", "be", "can", "for", "from",
                   "how", "i", "in", "is", "it", "of", "on", "or", "the", "to", "what",
                   "when", "where", "which", "who", "why", "with"}
        terms = {word for word in re.findall(r"[a-z0-9]+", question.lower())
                 if word not in ignored and len(word) > 1}
        ranked = []
        for chunk in load_chunks():
            text = f"{chunk['title']}: {chunk['text']}"
            words = set(re.findall(r"[a-z0-9]+", text.lower()))
            matches = sum(any(word == candidate or candidate.rstrip("s") == word.rstrip("s")
                              for candidate in words) for word in terms)
            similarity = matches / max(len(terms), 1)
            ranked.append({"source": chunk["id"], "text": text,
                           "distance": 1.0 - similarity})
        return sorted(ranked, key=lambda hit: hit["distance"])[:k]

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
