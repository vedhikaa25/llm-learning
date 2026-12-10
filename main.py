from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from gemini_client import ask_question
from database import init_db, save_messages, get_history
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

init_db()

app = FastAPI()

@app.get("/hello")
def home():
    return {"message" : "Hello from server"}

class Question(BaseModel):
    session_id: str
    question: str


@app.post("/ask")
def ask(q: Question):
    logging.info("Request recieved for session %s", q.session_id)
    history = get_history(q.session_id)
    history.append({"role" : "user" , "parts" : [{"text" : q.question}]})

    answer = ask_question(history)

    if answer is None:
        logging.error("Gemini failed for session %s",q.session_id)
        raise HTTPException(status_code=502,detail="The AI Service failed")

    save_messages(q.session_id, "user" ,q.question)
    save_messages(q.session_id, "model" ,answer)

    logging.info("Answer saved for session %s",q.session_id)
    return {"answer" : answer}

class Message(BaseModel):
    session_id: str
    text: str

sessions={}

@app.post("/notebook")
def notebook(m: Message):
    if m.session_id not in sessions:
        sessions[m.session_id] = []

    sessions[m.session_id].append(m.text)

    return {"page": sessions[m.session_id]}


@app.get("/history/{session_id}")
def history(session_id: str):
    messages = get_history(session_id)

    result = []

    for m in messages:
        result.append({"role": m["role"], "text": m["parts"][0]["text"]})

    return {"messages" : result}

@app.get("/health")
def health():
    return {"status" : "ok" }

