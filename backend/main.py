"""
Parapet MVP - AI-powered DeFi Risk Scoring for Solana
Main FastAPI application
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import os
from datetime import datetime
from dotenv import load_dotenv

from models.risk_scorer import RiskScorer
from integrations.helius import (
    get_protocol_tvl,
    get_token_holder_concentration,
    get_transaction_history,
    check_exploit_history
)

load_dotenv()

app = FastAPI(
    title="Parapet API",
    description="DeFi Risk Scoring Protocol",
    version="0.1.0"
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize scorer
scorer = RiskScorer()


# ============================================================================
# Models
# ============================================================================

class ScoreRequest(BaseModel):
    """Request to score a protocol."""
    protocol_address: str
    name: Optional[str] = None
    age_days: Optional[int] = None  # If not provided, will be estimated


class ScoreResponse(BaseModel):
    """Risk score response."""
    protocol_address: str
    overall_score: int
    risk_level: str
    breakdown: Dict[str, int]
    factors: list
    explanation: str
    timestamp: str


class ProtocolData(BaseModel):
    """Detailed protocol data."""
    address: str
    tvl_usd: float
    top_10_percent: float
    gini_coefficient: float
    transaction_count: int
    avg_daily_volume: float
    known_exploits: int
    security_audits: int
    team_known: bool
    age_days: int


# ============================================================================
# Routes
# ============================================================================

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "timestamp": datetime.now().isoformat()}


@app.post("/api/score", response_model=ScoreResponse)
async def score_protocol(request: ScoreRequest) -> ScoreResponse:
    """
    Calculate risk score for a Solana protocol.
    
    This is the main endpoint for scoring.
    
    Input:
    ```json
    {
        "protocol_address": "11111111111111111111111111111111",
        "name": "Example Protocol"
    }
    ```
    
    Output:
    ```json
    {
        "protocol_address": "11111111111111111111111111111111",
        "overall_score": 65,
        "risk_level": "High",
        "breakdown": {
            "age": 50,
            "concentration": 75,
            ...
        },
        "factors": ["High holder concentration", ...],
        "explanation": "...",
        "timestamp": "2026-02-24T22:45:00"
    }
    ```
    """
    
    address = request.protocol_address.strip()
    
    # Validate address (basic)
    if not address or len(address) < 32:
        raise HTTPException(status_code=400, detail="Invalid Solana address")
    
    try:
        # Fetch data from Helius
        tvl_data = await get_protocol_tvl(address)
        concentration_data = await get_token_holder_concentration(address)
        activity_data = await get_transaction_history(address)
        security_data = await check_exploit_history(address)
        
        # Combine into protocol data
        protocol_data = {
            "address": address,
            "tvl_usd": tvl_data.get("tvl_usd", 1_000_000),
            "top_10_percent": concentration_data.get("top_10_percent", 50),
            "gini_coefficient": concentration_data.get("gini_coefficient", 0.5),
            "transaction_count": activity_data.get("transaction_count", 100),
            "avg_daily_volume": activity_data.get("avg_daily_volume", 3),
            "known_exploits": security_data.get("known_exploits", 0),
            "security_audits": security_data.get("security_audits", 0),
            "team_known": False,  # TODO: integrate with team verification
            "age_days": request.age_days or 90,  # Default to 90 days if not provided
        }
        
        # Score it
        risk_score = scorer.score(protocol_data)
        
        return ScoreResponse(
            protocol_address=address,
            overall_score=risk_score.overall_score,
            risk_level=risk_score.risk_level,
            breakdown=risk_score.breakdown,
            factors=risk_score.factors,
            explanation=risk_score.explanation,
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error scoring protocol: {str(e)}"
        )


@app.get("/api/protocol/{address}")
async def get_protocol_details(address: str) -> Dict[str, Any]:
    """
    Get detailed protocol analysis.
    
    Returns all raw data + risk score breakdown.
    """
    address = address.strip()
    
    if not address or len(address) < 32:
        raise HTTPException(status_code=400, detail="Invalid Solana address")
    
    try:
        # Fetch all data
        tvl_data = await get_protocol_tvl(address)
        concentration_data = await get_token_holder_concentration(address)
        activity_data = await get_transaction_history(address)
        security_data = await check_exploit_history(address)
        
        protocol_data = {
            "address": address,
            "tvl_usd": tvl_data.get("tvl_usd", 0),
            "top_10_percent": concentration_data.get("top_10_percent", 0),
            "gini_coefficient": concentration_data.get("gini_coefficient", 0),
            "transaction_count": activity_data.get("transaction_count", 0),
            "avg_daily_volume": activity_data.get("avg_daily_volume", 0),
            "known_exploits": security_data.get("known_exploits", 0),
            "security_audits": security_data.get("security_audits", 0),
            "team_known": False,
            "age_days": 90,
        }
        
        risk_score = scorer.score(protocol_data)
        
        return {
            "protocol": protocol_data,
            "risk_score": {
                "overall": risk_score.overall_score,
                "level": risk_score.risk_level,
                "breakdown": risk_score.breakdown,
                "factors": risk_score.factors,
                "explanation": risk_score.explanation,
            },
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/subscribe")
async def subscribe(user_email: str, plan: str = "pro"):
    """
    Start a paid subscription.
    
    Plans:
    - free: $0/mo (API calls limited)
    - pro: $99/mo (1000 scores/month)
    - enterprise: custom
    """
    if plan not in ["free", "pro", "enterprise"]:
        raise HTTPException(status_code=400, detail="Invalid plan")
    
    # TODO: Integrate with Stripe
    
    return {
        "status": "success",
        "email": user_email,
        "plan": plan,
        "message": "Subscription endpoint (not yet implemented)"
    }


# ============================================================================
# Startup
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
