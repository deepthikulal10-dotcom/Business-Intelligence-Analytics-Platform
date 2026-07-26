import streamlit as st

from ui.register_page import show_register_page
from ui.login_page import show_login_page
from ui.dashboard import show_dashboard
from ui.upload_page import show_upload_page
from ui.analytics_page import show_analytics_page
from ui.data_cleaning_page import show_data_cleaning_page

st.set_page_config(
    page_title="Business Intelligence Analytics Platform",
    page_icon="📊",
    layout="wide"
)

# ==========================
# Session State Initialization
# ==========================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

# ==========================
# Logged In User
# ==========================

if st.session_state.logged_in:

    if st.session_state.page == "dashboard":
        show_dashboard(st.session_state.username)

    elif st.session_state.page == "upload":
        show_upload_page()

    elif st.session_state.page == "analytics":
        show_analytics_page()

    elif st.session_state.page == "cleaning":
        show_data_cleaning_page()

# ==========================
# Not Logged In
# ==========================

else:

    st.sidebar.title("📊 Navigation")

    menu = st.sidebar.radio(
        "Select Option",
        [
            "Register",
            "Login"
        ]
    )

    if menu == "Register":
        show_register_page()

    elif menu == "Login":
        show_login_page()