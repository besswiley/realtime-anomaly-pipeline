from fastapi import FastAPI
from pydantic import BaseModel
from src.rag.pipeline import answer

class Q(BaseModel):
    query: str

app = FastAPI(title="RAG Elastic Answers")

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/ask")
def ask(q: Q):
    return answer(q.query)
