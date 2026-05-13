"""
Script à exécuter UNE SEULE FOIS pour indexer medical_docs.txt dans ChromaDB.
Usage : python rag/index_docs.py
"""

import chromadb
import os
import re

#  CONFIGURATION 
DOCS_FILE = os.path.join(os.path.dirname(__file__), "medical_docs.txt")
DB_PATH   = os.path.join(os.path.dirname(__file__), "chroma_db")

#  PARSING DU FICHIER 
def parse_documents(filepath: str) -> list[dict]:
    """
    Parse medical_docs.txt et retourne une liste de dicts {id, title, content}.
    Chaque document est délimité par ==DOCUMENT==.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        raw = f.read()

    # Découpe par séparateur ==DOCUMENT==
    blocks = [b.strip() for b in raw.split("==DOCUMENT==") if b.strip()]

    documents = []
    for i, block in enumerate(blocks):
        # Extrait le titre
        title_match = re.search(r"TITRE:\s*(.+)", block)
        content_match = re.search(r"CONTENU:\s*(.+)", block, re.DOTALL)

        if title_match and content_match:
            documents.append({
                "id":      f"doc_{i+1}",
                "title":   title_match.group(1).strip(),
                "content": content_match.group(1).strip()
            })

    return documents


#  INDEXATION DANS CHROMADB 
def index_documents():
    print(f"Lecture de : {DOCS_FILE}")
    docs = parse_documents(DOCS_FILE)
    print(f"{len(docs)} documents trouvés\n")

    # ChromaDB persistant sur disque
    client = chromadb.PersistentClient(path=DB_PATH)

    # Supprime et recrée la collection pour repartir propre
    try:
        client.delete_collection("medical")
        print("Ancienne collection supprimée")
    except Exception:
        pass

    collection = client.get_or_create_collection(
        name="medical",
        metadata={"hnsw:space": "cosine"}  # similarité cosinus
    )

    # Indexation par batch
    ids       = [d["id"]                        for d in docs]
    texts     = [d["content"]                   for d in docs]  # texte à vectoriser
    metadatas = [{"title": d["title"]}          for d in docs]

    collection.add(
        ids=ids,
        documents=texts,
        metadatas=metadatas
    )

    print("Documents indexés :")
    for doc in docs:
        print(f"  [{doc['id']}] {doc['title']}")

    print(f"\n Base vectorielle créée dans : {DB_PATH}")
    print(f"Collection 'medical' : {collection.count()} entrées")


if __name__ == "__main__":
    index_documents()