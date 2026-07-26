import streamlit as st
import os
from authentication.login import login_user
from ui.dashboard import show_dashboard


def show_login_page():

    st.write("Running file:", os.path.abspath(__file__))

    if st.session_state.get("logged_in", False):
        show_dashboard(st.session_state["username"])
        return

    st.title("THIS IS MY NEW LOGIN PAGE")

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        user = login_user(email, password)

        if user:
            st.session_state["logged_in"] = True
            st.session_state["username"] = user[1]
            st.rerun()

        else:
            st.error("Invalid Email or Password")