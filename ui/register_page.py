import streamlit as st
from authentication.register import register_user


def show_register_page():

    st.title("📝 User Registration")

    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    if st.button("Register"):

        if username == "" or email == "" or password == "":
            st.error("Please fill all fields.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        else:
            success = register_user(username, email, password)

            if success:
                st.success("Registration Successful!")

            else:
                st.error("Email already exists.")