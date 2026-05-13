from dotenv import load_dotenv
from langgraph.graph import END

load_dotenv()


def supervisor(state):
    """
    Orchestre le flux entre les agents selon l'état courant.
    Retourne le nom du prochain agent ou END.
    """
    # Si clarification requise → on stoppe, l'UI reprend la main
    if state.get("needs_clarification"):
        return END

    # Pipeline séquentiel : chaque étape attend la précédente
    if not state.get("research"):
        return "researcher"
    elif not state.get("diagnosis"):
        return "diagnostician"
    elif not state.get("treatment"):
        return "pharmacist"

    return END