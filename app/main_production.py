from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn
from pydantic import BaseModel
from typing import List
from ml_pipeline_production import CERTInsiderThreatPipeline

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pipeline = CERTInsiderThreatPipeline()
    yield

app = FastAPI(title="🔒 VBAS - CERT r4.2 Insider Threat Detection", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
async def health():
    return {"status": "healthy", "models": "LOADED"}

@app.post("/train")
async def train():
    return {"status": "already_trained", "message": "Production models active!"}

@app.get("/risks")
async def get_risks(top_n: int = 50):
    risks = app.state.pipeline.get_risk_assessment(top_n)
    return {"risks": risks, "total_users": len(app.state.pipeline.features_df)}

@app.get("/users")
async def get_users():
    return {"users": app.state.pipeline.features_df['user'].tolist()[:100]}

if __name__ == "__main__":
    uvicorn.run("main_production:app", host="0.0.0.0", port=8001)
