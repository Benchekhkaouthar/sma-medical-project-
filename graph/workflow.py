from typing import TypedDict, List, Optional
from langgraph.graph import StateGraph, END

# Import des agents
from agents.triage import triage_agent
from agents.researcher import researcher_agent
from agents.diagnostician import diagnostician_agent
from agents.pharmacist import pharmacist_agent
from agents.supervisor import supervisor


# ─── STATE GLOBAL ────────────────────────────────────────────────────────────
class MedicalState(TypedDict, total=False):
    messages: List[str]
    symptoms: str
    triage_output: str
    research: str
    diagnosis: str
    treatment: str
    approved: bool
    needs_clarification: bool
    missing_info: str


# ─── CONSTRUCTION DU GRAPH ───────────────────────────────────────────────────
builder = StateGraph(MedicalState)

builder.add_node("triage",        triage_agent)
builder.add_node("researcher",    researcher_agent)
builder.add_node("diagnostician", diagnostician_agent)
builder.add_node("pharmacist",    pharmacist_agent)

# Point d'entrée
builder.set_entry_point("triage")

# Flux conditionnel piloté par le supervisor
builder.add_conditional_edges("triage",        supervisor)
builder.add_conditional_edges("researcher",    supervisor)
builder.add_conditional_edges("diagnostician", supervisor)
builder.add_conditional_edges("pharmacist",    supervisor)

# Compilation sans checkpointer (stateless — l'état est géré par Streamlit)
graph = builder.compile()