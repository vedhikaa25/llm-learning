import streamlit as st
import requests
import uuid

BASE_URL = "http://127.0.0.1:8000"
if "SESSION_ID" not in st.session_state:
     my_id = uuid.uuid4()
     my_id = str(my_id)
     st.session_state.SESSION_ID = my_id

def load_history():
    try:
        response = requests.get(f"{BASE_URL}/history/{ st.session_state.SESSION_ID}",timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return None

    messages = []
    for m in response.json()["messages"]:
        role = "assistant" if m["role"] == "model" else "user"
        messages.append({"role" : role, "text": m["text"]})
    return messages


st.title("My AI ChatBot")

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
        f"{BASE_URL}/ask",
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

if st.button("New Conversation"):
    my_id = uuid.uuid4()
    my_id = str(my_id)
    st.session_state.SESSION_ID = my_id
    st.session_state.messages = []
   
   



