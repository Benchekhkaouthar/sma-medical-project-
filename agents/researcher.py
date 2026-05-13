from tools.rag_tool import search_medical_db
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

llm_ollama = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def researcher_agent(state):
    print("RESEARCHER STATE:", state)

    # Bloquage si infos insuffisantes
    if state.get("needs_clarification"):
        return {
            "research": "Informations insuffisantes pour analyse médicale fiable"
        }

    symptoms = state.get("symptoms", "")
    docs = search_medical_db(symptoms)

    prompt = PromptTemplate.from_file("prompts/researcher.txt")

    response = llm_ollama.invoke(
        prompt.format(
            symptoms=symptoms,
            documents=" | ".join(docs) if docs else "Aucun document trouvé."
        )
    )

    return {"research": response.content}