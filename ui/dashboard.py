import streamlit as st


def show_dashboard(username):

    st.title("📊 Business Intelligence Analytics Platform")

    st.success(f"Welcome, {username} 👋")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📂 Upload Dataset", use_container_width=True):
            st.session_state.page = "upload"
            st.rerun()

    with col2:
        if st.button("📊 Analytics Dashboard", use_container_width=True):
            st.session_state.page = "analytics"
            st.rerun()

    col3, col4 = st.columns(2)

    with col3:
        if st.button("🧹 Data Cleaning", use_container_width=True):
            st.session_state.page = "cleaning"
            st.rerun()

    