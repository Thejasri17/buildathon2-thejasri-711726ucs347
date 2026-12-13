
import streamlit as st

st.title("Greeting App")

# Enter your name
name = st.text_input("Enter your name")

# Select language
language = st.selectbox(
    "Choose your language",
    ["English", "Tamil", "Hindi"]
)

# Greeting button
if st.button("Greet Me"):

    if name:
        if language == "English":
            greeting = "Hello"

        elif language == "Tamil":
            greeting = "வணக்கம்"

        else:
            greeting = "नमस्ते"

        st.success(f"{greeting}, {name}!")

    else:
        st.warning("Please enter your name")
