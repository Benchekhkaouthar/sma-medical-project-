# Système Multi-Agent Médical

Un assistant hospitalier intelligent basé sur une architecture multi-agents. Il analyse les symptômes d'un patient, effectue une recherche médicale via RAG, génère un diagnostic probable et suggère un traitement — le tout soumis à une validation obligatoire d'un médecin (HITL).

---

## Architecture

- **Supervisor** : orchestre le workflow et décide quel agent intervient ensuite
- **Triage Agent** : analyse les symptômes et pose des questions de clarification si nécessaire
- **Researcher** : interroge la base de connaissances médicale via RAG (ChromaDB)
- **Diagnostician** : synthétise les données pour proposer un diagnostic différentiel
- **Pharmacist** : suggère un traitement adapté au diagnostic

---

## Tech Stack

- **LangChain** — interface avec les LLM et gestion des prompts
- **LangGraph** — orchestration du workflow multi-agents
- **Groq API** — LLM cloud pour le Supervisor (llama-3.1-8b-instant)
- **Ollama** — LLM local pour les agents médicaux (llama3.2:3b)
- **ChromaDB** — base de données vectorielle pour le système RAG
- **Streamlit** — interface utilisateur web
- **uv** — gestion des dépendances

---

## Installation

```bash
git clone https://github.com/Benchekhkaouthar/sma-medical-project-.git
cd sma-medical-project

uv venv
uv sync
```

---

## Configuration

Crée un fichier `.env` à la racine du projet :

```
GROQ_API_KEY=ADD KEY...
```

Assurer qu'Ollama est installé et que le modèle est disponible :

```bash
ollama pull llama3.2:3b
```

---

## Structure du projet

```
/sma-medical-project
├── agents/
│   ├── diagnostician.py   # Agent de diagnostic
│   ├── pharmacist.py      # Agent de traitement
│   ├── researcher.py      # Agent de recherche RAG
│   ├── supervisor.py      # Orchestrateur
│   └── triage.py          # Agent de triage
├── graph/
│   └── workflow.py        # Définition du graphe LangGraph
├── tools/
│   └── rag_tool.py        # Interface ChromaDB
├── rag/
│   ├── medical_docs.txt   # Base de connaissances médicales
│   ├── index_docs.py      # Script d'indexation (à lancer 1 fois)
│   └── chroma_db/         # Base vectorielle (générée localement)
├── prompts/               # System prompts des agents
├── app.py                 # Interface Streamlit
├── .env                   # Variables d'environnement (non versionné)
└── README.md
```

---

## Lancement

**Étape 1: Indexer la base médicale (une seule fois) :**

```bash
python rag/index_docs.py
```

**Étape 2: Lancer l'application :**

```bash
streamlit run app.py
```

L'interface est accessible sur `http://localhost:8501`.
