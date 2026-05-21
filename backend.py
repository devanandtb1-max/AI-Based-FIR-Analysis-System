from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

class FIRRequest(BaseModel):
    text: str

class FIRResponse(BaseModel):
    ipc_sections: List[str]

app = FastAPI(title="FIR Backend")

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3001",
    "http://localhost:3002",
    "http://127.0.0.1:3002",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ping")
def ping():
    return {"status": "ok"}

@app.post("/predict_ipc", response_model=FIRResponse)
def predict_ipc(fir: FIRRequest):
    text = fir.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="FIR text cannot be empty")

    # TODO: replace this with your real model logic
    # For now it's just a dummy rule for testing:
    lower = text.lower()
    if "murder" in lower or "killed" in lower:
        sections = ["IPC_302"]
    elif "theft" in lower or "stole" in lower:
        sections = ["IPC_379"]
    else:
        sections = ["IPC_420"]

    return FIRResponse(ipc_sections=sections)
