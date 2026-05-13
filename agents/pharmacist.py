from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

llm_ollama = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def pharmacist_agent(state):
    print("PHARMACIST STATE:", state)
    prompt = PromptTemplate.from_file("prompts/pharmacist.txt")

    response = llm_ollama.invoke(
        prompt.format(diagnosis=state.get("diagnosis", ""))
    )

    return {"treatment": response.content}