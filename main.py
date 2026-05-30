from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from workflow.flow import WorkFlow
 
app  = FastAPI(
    title = "Customer support chatbot" , 
    version = "1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    question : str

@app.post("/ask")
def ask_question(request : QueryRequest):
    try :
        workflow  = WorkFlow( request.question)
        reponse = workflow.flow()
        return {"reponse" : reponse}
    except Exception as e :
        return {"error" : str(e)}
    
@app.get("/")
def home():
    return {"message" : "FastAPI is running"}
    