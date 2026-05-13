"""
Outil de recherche RAG dans la base médicale ChromaDB.
La base doit d'abord être créée via : python rag/index_docs.py
"""

import chromadb
import os

# ─── CHEMIN VERS LA BASE PERSISTANTE ────────────────────────────────────────
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "rag", "chroma_db")

# Client persistant (lit la base déjà indexée sur disque)
_client     = chromadb.PersistentClient(path=DB_PATH)
_collection = _client.get_or_create_collection("medical")


def search_medical_db(query: str, n_results: int = 3) -> list[str]:
    """
    Recherche les documents les plus pertinents pour une requête.
    Retourne une liste de strings (contenu des documents).
    """
    if _collection.count() == 0:
        return ["Base médicale vide. Exécutez d'abord : python rag/index_docs.py"]

    results = _collection.query(
        query_texts=[query],
        n_results=min(n_results, _collection.count())
    )

    documents  = results.get("documents", [[]])[0]
    metadatas  = results.get("metadatas",  [[]])[0]
    distances  = results.get("distances",  [[]])[0]

    # Formate chaque résultat avec son titre et score de pertinence
    formatted = []
    for doc, meta, dist in zip(documents, metadatas, distances):
        score = round((1 - dist) * 100, 1)  # cosinus -> pourcentage de similarité
        title = meta.get("title", "Sans titre")
        formatted.append(f"[{title} — pertinence {score}%]\n{doc}")

    return formatted