from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from gemini_client import ask_question

app = FastAPI()

@app.get("/hello")
def home():
    return {"message" : "Hello from server"}

class Question(BaseModel):
    session_id: str
    question: str
sessions={}
@app.post("/ask")
def ask(q: Question):
    if q.session_id not in sessions:
        sessions[q.session_id] = []

    history = sessions[q.session_id]
    history.append({"role" : "user","parts":[{"text":q.question}]})
    answer = ask_question(history)

    if answer is None:
        history.pop()
        raise HTTPException(status_code=502,detail="The AI Service failed")

    history.append({"role": "model","parts": [{"text" : answer}]})
    return {"answer": answer}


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
