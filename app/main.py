from fastapi import FastAPI
from pydantic import BaseModel
from app.agents.orchestrator import generate_workflow

app = FastAPI()

class Req(BaseModel):
    requirement: str

@app.post('/generate-flow')
def run(req: Req):
    return generate_workflow(req.requirement)
