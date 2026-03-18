import streamlit as st
import requests
from datetime import datetime

API_BASE = "http://backend:8000"
AUTH_URL = f"{API_BASE}/auth"
QUERY_URL = f"{API_BASE}/query"
USERS_URL = f"{API_BASE}/users"

st.set_page_config(
    page_title="CliniQ",
    page_icon="⚕",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        background-color: #080d14;
        color: #c8d6e5;
    }
    .stApp { background: #080d14; }
    .stApp::before {
        content: '';
        position: fixed;
        inset: 0;
        background-image:
            radial-gradient(ellipse 80% 50% at 20% 10%, rgba(0,188,212,0.06) 0%, transparent 60%),
            radial-gradient(ellipse 60% 40% at 80% 90%, rgba(0,96,160,0.08) 0%, transparent 55%);
        pointer-events: none;
        z-index: 0;
    }

    [data-testid="stSidebar"] {
        background: #0b1320 !important;
        border-right: 1px solid rgba(0,188,212,0.12);
    }
    [data-testid="stSidebar"] .stRadio > label {
        font-family: 'DM Mono', monospace;
        font-size: 0.68rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: #2a4a65 !important;
    }

    .sidebar-logo {
        font-family: 'Playfair Display', serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: #e8f4fd;
        letter-spacing: -0.02em;
    }
    .sidebar-logo span { color: #00bcd4; }
    .sidebar-tagline {
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem;
        letter-spacing: 0.22em;
        text-transform: uppercase;
        color: #1e3a52;
        margin-bottom: 1.5rem;
    }
    .sidebar-user-block {
        background: rgba(0,188,212,0.04);
        border: 1px solid rgba(0,188,212,0.1);
        border-radius: 3px;
        padding: 0.8rem 0.9rem;
        margin-bottom: 1rem;
    }
    .sidebar-user-name { font-weight: 500; font-size: 0.9rem; color: #c8d6e5; }
    .sidebar-user-meta { font-family: 'DM Mono', monospace; font-size: 0.65rem; color: #2a4a65; }
    .sidebar-badge {
        display: inline-block;
        padding: 0.12rem 0.45rem;
        background: rgba(0,188,212,0.1);
        border: 1px solid rgba(0,188,212,0.22);
        border-radius: 2px;
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #00bcd4;
        margin-top: 0.3rem;
    }

    .page-eyebrow {
        font-family: 'DM Mono', monospace;
        font-size: 0.62rem;
        letter-spacing: 0.25em;
        text-transform: uppercase;
        color: #00bcd4;
        margin-bottom: 0.3rem;
    }
    .page-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.1rem;
        font-weight: 600;
        color: #e8f4fd;
        letter-spacing: -0.02em;
        margin-bottom: 0.4rem;
    }
    .page-subtitle {
        font-size: 0.85rem;
        color: #3d6080;
        margin-bottom: 1.5rem;
        font-weight: 300;
    }
    .h-rule {
        height: 1px;
        background: linear-gradient(90deg, rgba(0,188,212,0.35) 0%, transparent 70%);
        margin: 1.2rem 0;
    }

    .auth-brand { text-align: center; margin-bottom: 2.5rem; }
    .auth-brand-title {
        font-family: 'Playfair Display', serif;
        font-size: 3.2rem;
        font-weight: 700;
        color: #e8f4fd;
        letter-spacing: -0.03em;
    }
    .auth-brand-title span { color: #00bcd4; }
    .auth-brand-sub {
        font-family: 'DM Mono', monospace;
        font-size: 0.62rem;
        letter-spacing: 0.28em;
        text-transform: uppercase;
        color: #1e3a52;
        margin-top: 0.4rem;
    }
    .auth-cross { font-size: 1.4rem; color: #00bcd4; margin-bottom: 0.4rem; display: block; }

    .answer-panel {
        background: rgba(0,25,45,0.6);
        border: 1px solid rgba(0,188,212,0.18);
        border-radius: 3px;
        padding: 1.4rem 1.6rem;
        margin: 1.2rem 0;
        position: relative;
        font-size: 0.9rem;
        line-height: 1.75;
        color: #a8c0d4;
    }
    .answer-panel::before {
        content: 'RÉPONSE';
        position: absolute;
        top: -0.55rem; left: 1rem;
        background: #080d14;
        padding: 0 0.4rem;
        font-family: 'DM Mono', monospace;
        font-size: 0.58rem;
        letter-spacing: 0.2em;
        color: #00bcd4;
    }

    .count-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        background: rgba(0,188,212,0.06);
        border: 1px solid rgba(0,188,212,0.14);
        border-radius: 2px;
        padding: 0.22rem 0.6rem;
        font-family: 'DM Mono', monospace;
        font-size: 0.65rem;
        letter-spacing: 0.1em;
        color: #4a6580;
        margin-bottom: 1rem;
    }
    .count-badge strong { color: #00bcd4; font-weight: 500; }

    .stTextInput input, .stTextArea textarea, .stSelectbox select {
        background: rgba(11,19,32,0.95) !important;
        border: 1px solid rgba(0,188,212,0.16) !important;
        border-radius: 2px !important;
        color: #c8d6e5 !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 0.87rem !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: rgba(0,188,212,0.45) !important;
        box-shadow: 0 0 0 2px rgba(0,188,212,0.07) !important;
    }
    .stTextInput label, .stTextArea label, .stSelectbox label, .stCheckbox label {
        font-family: 'DM Mono', monospace !important;
        font-size: 0.66rem !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
        color: #2a4a65 !important;
    }
    .stButton > button {
        background: transparent !important;
        border: 1px solid rgba(0,188,212,0.35) !important;
        border-radius: 2px !important;
        color: #00bcd4 !important;
        font-family: 'DM Mono', monospace !important;
        font-size: 0.7rem !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
        transition: all 0.18s ease !important;
    }
    .stButton > button:hover {
        background: rgba(0,188,212,0.08) !important;
        border-color: #00bcd4 !important;
        color: #00e5ff !important;
        box-shadow: 0 0 10px rgba(0,188,212,0.14) !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        background: transparent !important;
        border-bottom: 1px solid rgba(0,188,212,0.12) !important;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        border: none !important;
        font-family: 'DM Mono', monospace !important;
        font-size: 0.68rem !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
        color: #2a4a65 !important;
    }
    .stTabs [aria-selected="true"] {
        color: #00bcd4 !important;
        border-bottom: 2px solid #00bcd4 !important;
    }
    .streamlit-expanderHeader {
        background: rgba(11,19,32,0.7) !important;
        border: 1px solid rgba(0,188,212,0.09) !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 0.84rem !important;
        color: #a8c0d4 !important;
    }
    .streamlit-expanderContent {
        background: rgba(8,13,20,0.92) !important;
        border: 1px solid rgba(0,188,212,0.07) !important;
        border-top: none !important;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: #080d14; }
    ::-webkit-scrollbar-thumb { background: rgba(0,188,212,0.18); border-radius: 2px; }
</style>
""", unsafe_allow_html=True)


if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None


def get_headers():
    if st.session_state.token:
        return {"Authorization": f"Bearer {st.session_state.token}"}
    return {}


def get_error_message(res):
    try:
        data = res.json()
        return data.get("detail") or data.get("error") or str(data)
    except Exception:
        return f"Erreur HTTP {res.status_code}"


def login_page():
    col_l, col_c, col_r = st.columns([1, 1.1, 1])
    with col_c:
        st.markdown("""
        <div class="auth-brand">
            <span class="auth-cross">⚕</span>
            <div class="auth-brand-title">Clini<span>Q</span></div>
            <div class="auth-brand-sub">Système d'aide à la décision clinique</div>
        </div>
        """, unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["Connexion", "Inscription"])

        with tab1:
            st.markdown("<br>", unsafe_allow_html=True)
            with st.form("login_form"):
                email = st.text_input("Email", placeholder="docteur@hopital.com")
                password = st.text_input("Mot de passe", type="password")
                st.markdown("<br>", unsafe_allow_html=True)
                submit = st.form_submit_button("Accéder au système →", use_container_width=True)
                if submit:
                    if not email or not password:
                        st.warning("Veuillez remplir tous les champs")
                    else:
                        try:
                            res = requests.post(f"{AUTH_URL}/login", json={"email": email, "password": password})
                            if res.status_code == 200:
                                data = res.json()
                                st.session_state.token = data["access_token"]
                                user_res = requests.get(f"{AUTH_URL}/me", headers={"Authorization": f"Bearer {data['access_token']}"})
                                if user_res.status_code == 200:
                                    st.session_state.user = user_res.json()
                                    st.success("Connexion réussie.")
                                    st.rerun()
                                else:
                                    st.session_state.token = None
                                    st.error(get_error_message(user_res))
                            else:
                                st.error(get_error_message(res))
                        except requests.exceptions.ConnectionError:
                            st.error("Serveur inaccessible.")

        with tab2:
            st.markdown("<br>", unsafe_allow_html=True)
            with st.form("register_form"):
                username = st.text_input("Nom d'utilisateur", placeholder="Dr. Dupont")
                email = st.text_input("Email", placeholder="docteur@hopital.com", key="reg_email")
                password = st.text_input("Mot de passe", type="password", key="reg_pass",
                                        help="Min 8 caractères, 1 majuscule, 1 minuscule, 1 chiffre")
                role = st.selectbox("Rôle", ["medecin", "admin"])
                st.markdown("<br>", unsafe_allow_html=True)
                submit = st.form_submit_button("Créer le compte →", use_container_width=True)
                if submit:
                    if not username or not email or not password:
                        st.warning("Veuillez remplir tous les champs")
                    else:
                        try:
                            res = requests.post(f"{AUTH_URL}/register", json={
                                "username": username, "email": email,
                                "password": password, "role": role
                            })
                            if res.status_code == 200:
                                data = res.json()
                                st.session_state.token = data["access_token"]
                                user_res = requests.get(f"{AUTH_URL}/me", headers={"Authorization": f"Bearer {data['access_token']}"})
                                if user_res.status_code == 200:
                                    st.session_state.user = user_res.json()
                                    st.success("Compte créé avec succès.")
                                    st.rerun()
                                else:
                                    st.session_state.token = None
                                    st.error(get_error_message(user_res))
                            else:
                                st.error(get_error_message(res))
                        except requests.exceptions.ConnectionError:
                            st.error("Serveur inaccessible.")


def assistant_page():
    st.markdown('<div class="page-eyebrow">Module 01</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Assistant Médical</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Interrogez les protocoles cliniques en langage naturel</div>', unsafe_allow_html=True)
    st.markdown('<div class="h-rule"></div>', unsafe_allow_html=True)

    with st.form("query_form"):
        question = st.text_area("Question clinique", placeholder="Ex: Quels sont les traitements recommandés pour le prurit ?", height=110)
        col1, col2 = st.columns([4, 1])
        with col1:
            evaluate = st.checkbox("Inclure métriques RAG", value=False)
        with col2:
            submit = st.form_submit_button("Analyser →", use_container_width=True)

        if submit:
            if not question:
                st.warning("Formulez une question pour continuer.")
            else:
                with st.spinner("Interrogation du corpus clinique…"):
                    try:
                        endpoint = "/assistant/evaluate" if evaluate else "/assistant"
                        res = requests.post(
                            f"{QUERY_URL}{endpoint}",
                            json={"query_text": question},
                            headers=get_headers()
                        )
                        if res.status_code == 200:
                            data = res.json()
                            st.markdown(f'<div class="answer-panel">{data["answer"]}</div>', unsafe_allow_html=True)
                            if evaluate and "metrics" in data:
                                m = data["metrics"]
                                st.markdown("<br>", unsafe_allow_html=True)
                                st.markdown('<div class="page-eyebrow">Métriques d\'évaluation RAG</div>', unsafe_allow_html=True)
                                c1, c2, c3, c4 = st.columns(4)
                                c1.metric("Answer Relevance", f"{m['answer_relevance']:.0%}")
                                c2.metric("Faithfulness", f"{m['faithfulness']:.0%}")
                                c3.metric("Precision@K", f"{m['precision_at_k']:.0%}")
                                c4.metric("Recall@K", f"{m['recall_at_k']:.0%}")
                        else:
                            st.error(get_error_message(res))
                    except requests.exceptions.ConnectionError:
                        st.error("Serveur inaccessible.")


def my_queries_page():
    st.markdown('<div class="page-eyebrow">Module 02</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Mon Historique</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Consultations et requêtes enregistrées</div>', unsafe_allow_html=True)
    st.markdown('<div class="h-rule"></div>', unsafe_allow_html=True)

    user_id = st.session_state.user["id"]
    try:
        res = requests.get(f"{QUERY_URL}/queries/user/{user_id}", headers=get_headers())
    except requests.exceptions.ConnectionError:
        st.error("Serveur inaccessible.")
        return

    if res.status_code == 200:
        queries = res.json()
        if not queries:
            st.info("Aucune requête enregistrée. Utilisez l'assistant pour commencer.")
        else:
            st.markdown(f'<div class="count-badge"><strong>{len(queries)}</strong> requête(s)</div>', unsafe_allow_html=True)
            for q in reversed(queries):
                label = q['query'][:70] + "…" if len(q['query']) > 70 else q['query']
                with st.expander(label):
                    st.markdown(f"**Question :** {q['query']}")
                    st.markdown('<div class="h-rule"></div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="answer-panel">{q["response"]}</div>', unsafe_allow_html=True)
                    c1, c2 = st.columns([4, 1])
                    with c1:
                        if q.get('created_at'):
                            st.caption(f"Enregistré le {q['created_at']}")
                    with c2:
                        if st.button("Supprimer", key=f"del_{q['id']}"):
                            del_res = requests.delete(f"{QUERY_URL}/queries/{q['id']}", headers=get_headers())
                            if del_res.status_code == 200:
                                st.success("Supprimé.")
                                st.rerun()
                            else:
                                st.error(get_error_message(del_res))
    else:
        st.error(get_error_message(res))


def admin_users_page():
    st.markdown('<div class="page-eyebrow">Admin — 01</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Utilisateurs</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Gestion des accès et des comptes</div>', unsafe_allow_html=True)
    st.markdown('<div class="h-rule"></div>', unsafe_allow_html=True)

    try:
        res = requests.get(f"{USERS_URL}/", headers=get_headers())
    except requests.exceptions.ConnectionError:
        st.error("Serveur inaccessible.")
        return

    if res.status_code == 200:
        users = res.json()
        st.markdown(f'<div class="count-badge"><strong>{len(users)}</strong> compte(s)</div>', unsafe_allow_html=True)
        for user in users:
            c1, c2, c3, c4, c5 = st.columns([2, 3, 1.5, 1.5, 0.7])
            c1.markdown(f"**{user['username']}**")
            c2.markdown(f"<span style='font-family:DM Mono,monospace;font-size:0.76rem;color:#2a4a65'>{user['email']}</span>", unsafe_allow_html=True)
            c3.markdown(f"<span style='font-family:DM Mono,monospace;font-size:0.68rem;color:#00bcd4;text-transform:uppercase;letter-spacing:0.1em'>{user['role']}</span>", unsafe_allow_html=True)
            c4.markdown(f"<span style='font-size:0.73rem;color:#1e3a52'>{str(user.get('created_at',''))[:10]}</span>", unsafe_allow_html=True)
            with c5:
                if user['id'] != st.session_state.user['id']:
                    if st.button("✕", key=f"del_user_{user['id']}"):
                        del_res = requests.delete(f"{USERS_URL}/{user['id']}", headers=get_headers())
                        if del_res.status_code == 200:
                            st.success("Supprimé.")
                            st.rerun()
                        else:
                            st.error(get_error_message(del_res))
            st.markdown("<hr>", unsafe_allow_html=True)
    else:
        st.error(get_error_message(res))


def admin_queries_page():
    st.markdown('<div class="page-eyebrow">Admin — 02</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Toutes les Requêtes</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Vue globale des consultations du système</div>', unsafe_allow_html=True)
    st.markdown('<div class="h-rule"></div>', unsafe_allow_html=True)

    try:
        res = requests.get(f"{QUERY_URL}/queries", headers=get_headers())
    except requests.exceptions.ConnectionError:
        st.error("Serveur inaccessible.")
        return

    if res.status_code == 200:
        queries = res.json()
        st.markdown(f'<div class="count-badge"><strong>{len(queries)}</strong> requête(s) au total</div>', unsafe_allow_html=True)
        search = st.text_input("Filtrer", placeholder="Mot-clé…")
        filtered = queries
        if search:
            filtered = [q for q in queries if search.lower() in q['query'].lower() or search.lower() in q['response'].lower()]

        for q in reversed(filtered):
            label = f"#{q['user_id']}  ·  {q['query'][:55]}…" if len(q['query']) > 55 else f"#{q['user_id']}  ·  {q['query']}"
            with st.expander(label):
                st.markdown(f"**Question :** {q['query']}")
                st.markdown('<div class="h-rule"></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="answer-panel">{q["response"]}</div>', unsafe_allow_html=True)
                c1, c2, c3 = st.columns([2, 2, 1])
                with c1:
                    st.caption(f"Utilisateur #{q['user_id']}")
                with c2:
                    if q.get('created_at'):
                        st.caption(q['created_at'])
                with c3:
                    if st.button("Supprimer", key=f"admin_del_{q['id']}"):
                        del_res = requests.delete(f"{QUERY_URL}/queries/{q['id']}", headers=get_headers())
                        if del_res.status_code == 200:
                            st.success("Supprimé.")
                            st.rerun()
                        else:
                            st.error(get_error_message(del_res))
    else:
        st.error(get_error_message(res))


def main_app():
    with st.sidebar:
        st.markdown("""
        <div style="padding: 0 0.4rem 0 0.6rem;">
            <div class="sidebar-logo">Clini<span>Q</span></div>
            <div class="sidebar-tagline">Aide à la décision — v2</div>
        </div>
        """, unsafe_allow_html=True)

        user = st.session_state.user
        st.markdown(f"""
        <div class="sidebar-user-block">
            <div class="sidebar-user-name">{user['username']}</div>
            <div class="sidebar-user-meta">{user['email']}</div>
            <div class="sidebar-badge">{user['role']}</div>
        </div>
        """, unsafe_allow_html=True)

        pages = ["⚕  Assistant", "◈  Historique"]
        if user['role'] == 'admin':
            pages += ["◻  Utilisateurs", "◈  Requêtes globales"]

        selection = st.radio("", pages, label_visibility="collapsed")
        selected = selection.split("  ", 1)[1] if "  " in selection else selection

        st.markdown("<br><br>", unsafe_allow_html=True)
        if st.button("→  Déconnexion", use_container_width=True):
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()

    if selected == "Assistant":
        assistant_page()
    elif selected == "Historique":
        my_queries_page()
    elif selected == "Utilisateurs":
        admin_users_page()
    elif selected == "Requêtes globales":
        admin_queries_page()


if st.session_state.token and st.session_state.user:
    main_app()
else:
    login_page()