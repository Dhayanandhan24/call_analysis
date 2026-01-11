from fastapi import FastAPI, Body
from pydantic import BaseModel
from typing import TypedDict
from workflows.call_analysis_workflow import get_call_transcript_analysis

app = FastAPI(title="Call Transcript Analysis API")

class CallRequest(BaseModel):
    transcript: str

@app.get("/")
def home():
    return {
        "service": "Call Transcript Analysis API",
        "status": "running"
    }

@app.post("/analyze-call")
def analyze_call(payload: CallRequest):
    
     return get_call_transcript_analysis(payload.transcript)