import streamlit as st
from graph.workflow import graph

#  CONFIG
st.set_page_config(
    page_title="Assistant Médical IA",
    layout="centered"
)

st.title(" Assistant Médical IA")
st.caption("Système Multi-Agent avec validation médicale humaine")

# INITIALISATION DE L'ÉTAT
def init_state():
    return {
        "messages": [],
        "symptoms": "",
        "triage_output": "",
        "research": "",
        "diagnosis": "",
        "treatment": "",
        "approved": False,
        "needs_clarification": False,
        "missing_info": ""
    }

if "state" not in st.session_state:
    st.session_state.state = init_state()

if "step" not in st.session_state:
    # Étapes : "input" -> "clarification" -> "results" -> "validated"
    st.session_state.step = "input"

# BOUTON RESET 
if st.button("Nouvelle consultation", key="reset_btn"):
    st.session_state.state = init_state()
    st.session_state.step = "input"
    st.rerun()

st.divider()


# Saisie initiale des symptômes
if st.session_state.step == "input":
    st.subheader("Décrivez vos symptômes")
    user_input = st.text_area(
        "Symptômes du patient",
        height=120
    )

    if st.button("Analyser", key="analyser_btn"):
        if not user_input.strip():
            st.warning("Veuillez décrire vos symptômes avant de continuer.")
        else:
            with st.spinner("Analyse en cours..."):
                # Prépare l'état initial
                current_state = init_state()
                current_state["messages"] = [user_input]
                current_state["symptoms"] = user_input

                result = graph.invoke(current_state)
                st.session_state.state.update(result)

            # Décide de la prochaine étape
            if st.session_state.state.get("needs_clarification"):
                st.session_state.step = "clarification"
            else:
                st.session_state.step = "results"

            st.rerun()  # Force le re-render dans le bon step


# Clarification (si nécessaire)
elif st.session_state.step == "clarification":
    st.subheader("Informations complémentaires requises")

    # Affiche la réponse du triage
    triage_msg = st.session_state.state.get("triage_output", "")
    if triage_msg:
        with st.chat_message("assistant"):
            st.write(triage_msg)

    missing = st.session_state.state.get("missing_info", "")
    if missing:
        st.info(f"Informations manquantes : **{missing}**")

    # Champ de réponse complémentaire
    follow_up = st.text_area(
        "Votre réponse",
        height=100,
        key="followup_input"
    )

    if st.button("Envoyer les informations complémentaires", key="followup_btn"):
        if not follow_up.strip():
            st.warning("Veuillez répondre aux questions avant d'envoyer.")
        else:
            with st.spinner("Analyse en cours..."):
                # Met à jour l'état avec les nouvelles infos
                # On concatène les symptômes initiaux + précisions
                original_symptoms = st.session_state.state.get("symptoms", "")
                combined_symptoms = f"{original_symptoms}. Précisions : {follow_up}"

                updated_state = dict(st.session_state.state)
                updated_state["messages"].append(follow_up)
                updated_state["symptoms"] = combined_symptoms
                updated_state["needs_clarification"] = False 
                # updated_state["missing_info"] = ""
                # Reset les étapes suivantes pour forcer leur re-exécution
                updated_state["research"] = ""
                updated_state["diagnosis"] = ""
                updated_state["treatment"] = ""

                result = graph.invoke(updated_state)
                st.session_state.state.update(result)

            # Vérifie si une 2ème clarification est demandée
            if st.session_state.state.get("needs_clarification"):
                st.session_state.step = "clarification"
            else:
                st.session_state.step = "results"

            st.rerun()


# Résultats + Validation HITL
elif st.session_state.step in ("results", "validated"):
    # st.subheader("Résultats de l'analyse")

    state = st.session_state.state

    # Triage
    if state.get("triage_output"):
        st.subheader(" Analyse de triage")
        st.write(state["triage_output"])

    # Recherche
    if state.get("research"):
        st.subheader("Recherche médicale: RAG")
        st.write(state["research"])

    # Diagnostic
    if state.get("diagnosis"):
        st.subheader("Diagnostic")
        st.write(state["diagnosis"])

    # Traitement
    if state.get("treatment"):
        st.subheader("Traitement")
        st.write(state["treatment"])  

    # Validation HITL 
    st.divider()
    if not state.get("approved"):
        st.subheader(" Validation médicale obligatoire")
        st.error(
            "**Aucune décision médicale ne  doit être prise sans validation d'un médecin.**\n\n"
            "Ce diagnostic et ce traitement sont des suggestions générées par IA à titre indicatif uniquement."
        )

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Valider (Médecin)", key="approve_btn"):
                st.session_state.state["approved"] = True
                st.session_state.step = "validated"
                st.rerun()
        with col2:
            if st.button("Rejeter & Recommencer", key="reject_btn"):
                st.session_state.state = init_state()
                st.session_state.step = "input"
                st.rerun()

    else:
        st.success(" **Dossier validé par le médecin.** Le patient peut être orienté vers le service approprié.")