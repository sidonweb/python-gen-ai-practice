from fastapi import FastAPI, Query
from .clients.rq_client import queue
from .queues.worker import process_query

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Server is running!"}


@app.post("/chat")
def chat(query: str = Query(..., description="The user's query to be processed")):
    queue.enqueue(process_query, query)
