import logging
import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from workflow.flow import WorkFlow

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s – %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Customer Support Chatbot",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QueryRequest):
    start = time.time()
    logger.info("Received question (len=%d)", len(request.question))
    try:
        workflow = WorkFlow(request.question)
        response = workflow.flow()
        logger.info("Answered in %.2fs", time.time() - start)
        return {"response": response}
    except Exception as e:
        logger.error("Error processing question: %s", str(e))
        return {"error": str(e)}


@app.get("/")
def home():
    return {"message": "Customer Support Chatbot API is running"}
    