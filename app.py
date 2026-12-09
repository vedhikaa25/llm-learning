import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.title("My AI ChatBot")

question = st.chat_input("Ask something")

if question:
    with st.chat_message("user"):
        st.write(question)

    response = requests.post(
        API_URL,
        json={"session_id" : "streamlit1", "question" : question},
        timeout=60
    )

    if response.status_code == 200:
        answer = response.json()["answer"]
    else:
        answer = "Something went wrong. Check the server terminal"

    with st.chat_message("assistant"):
        st.write(answer)
