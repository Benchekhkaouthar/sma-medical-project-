from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

llm_ollama = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def triage_agent(state):
    # Récupère le dernier message comme string
    messages = state.get("messages", [])
    user_input = messages[-1] if messages else ""

    # S'assure que c'est bien une string
    if not isinstance(user_input, str):
        user_input = str(user_input)

    prompt = PromptTemplate.from_file("prompts/triage.txt")

    response = llm_ollama.invoke(
        prompt.format(input=user_input)
    )

    # Logique de clarification basée sur la longueur des symptômes
    if len(user_input.split()) < 5:
        return {
            "symptoms": user_input,
            "triage_output": response.content,
            "needs_clarification": True,
            # "missing_info": ""
        }

    return {
        "symptoms": user_input,
        "triage_output": response.content,
        "needs_clarification": False,
        # "missing_info": ""
    }