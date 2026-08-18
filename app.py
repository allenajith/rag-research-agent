from fastapi import FastAPI, Request
from fastapi import File
from fastapi import UploadFile 
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from agent import ask_question
from ingest_documents import ingest_documents
app = FastAPI()

templates = Jinja2Templates(directory="templates")

class Query(BaseModel):
    question: str

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        name = "index.html",
        request = request
    )

@app.post("/query")
def query(data: Query):
    answer = ask_question(data.question)
    return {"answer":answer}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    contents = await file.read()
    with open(f"data/{file.filename}", "wb") as f:
        f.write(contents)
    ingest_documents()
    return {"message": "Document uploaded successfully"}