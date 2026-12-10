import streamlit as st
import requests
import uuid
import os


def new_sessionid():
    return str(uuid.uuid4())

BACKEND_URL = os.getenv("BACKEND_URL")
if "SESSION_ID" not in st.session_state:
     st.session_state.SESSION_ID = new_sessionid()


def load_history():
    try:
        response = requests.get(f"{BACKEND_URL}/history/{ st.session_state.SESSION_ID}",timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return None

    messages = []
    for m in response.json()["messages"]:
        role = "assistant" if m["role"] == "model" else "user"
        messages.append({"role" : role, "text": m["text"]})
    return messages


st.title("My AI ChatBot")


if st.button("New Conversation"):
    st.session_state.SESSION_ID = new_sessionid()
    st.session_state.messages = [] 

if "messages" not in st.session_state:
      
    history = load_history()
    if history is None:
        st.warning("Could not reach the server .Start it and refresh")
        history=[]

    st.session_state.messages = history

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["text"])

question = st.chat_input("Ask something")

if question:
    st.session_state.messages.append({"role" : "user", "text":question})
    with st.chat_message("user"):
        st.write(question)

    response = requests.post(
        f"{BACKEND_URL}/ask",
        json={"session_id" : st.session_state.SESSION_ID, "question" : question},
        timeout=60
    )

    if response.status_code == 200:
        answer = response.json()["answer"]
    else:
        answer = "Something went wrong. Check the server terminal"

    st.session_state.messages.append({"role" : "assistant", "text": answer})    
    with st.chat_message("assistant"):
        st.write(answer)


   



