from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from gemini_client import ask_question

app = FastAPI()

@app.get("/hello")
def home():
    return {"message" : "Hello from server"}

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Question):
    history =[{"role" : "user","parts":[{"text":q.question}]}]
    answer = ask_question(history)

    if answer is None:
        raise HTTPException(status_code=502,detail="The AI Service failed")

    return {"answer": answer}
