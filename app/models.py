from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime

class UserRisk(BaseModel):
    user: str
    risk_score: float
    anomaly_score: float
    classifier_prob: float
    explanation: List[str]
    timestamp: datetime

class TrainingRequest(BaseModel):
    pass  # Triggers training on dataset/

class InferenceRequest(BaseModel):
    users: List[str]

class AttestationResponse(BaseModel):
    trusted: bool
    code_hash: str
    model_hash: str
