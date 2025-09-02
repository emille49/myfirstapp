import streamlit as st

# Title of the app
st.title("My First Streamlit App")

# Input box for the user's name
name = st.text_input("Enter your name:")

# Button to trigger the greeting
if st.button("Say Hello"):
    st.write(f"Hello, {name}!")
