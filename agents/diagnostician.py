from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

llm_ollama = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def diagnostician_agent(state):
    print("DIAGNOSTICIAN STATE:", state)
    prompt = PromptTemplate.from_file("prompts/diagnostician.txt")

    response = llm_ollama.invoke(
        prompt.format(
            symptoms=state.get("symptoms", ""),
            research=state.get("research", "")
        )
    )

    return {"diagnosis": response.content}