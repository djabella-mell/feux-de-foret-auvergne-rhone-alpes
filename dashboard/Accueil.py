"""Tableau de bord « Saison feux 2027 · SDMIS 69 ». Lancement : python -m streamlit run dashboard/Accueil.py

Trois pages : l'objectif et le contexte, ce que montrent les données (trois indicateurs), nos recommandations."""
import streamlit as st

st.navigation([
    st.Page("vues/accueil.py", title="1 · Objectif et contexte", icon=":material/flag:", default=True),
    st.Page("vues/indicateurs.py", title="2 · Ce que montrent les données", icon=":material/insights:", url_path="donnees"),
    st.Page("vues/recommandations.py", title="3 · Nos recommandations", icon=":material/task_alt:", url_path="recommandations"),
]).run()
