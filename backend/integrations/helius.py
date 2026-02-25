"""
Helius API Integration for Solana protocol data.
Free tier: 10k RPS with rate limiting.
"""

import httpx
import os
from typing import Optional, Dict, Any
from datetime import datetime

HELIUS_API_KEY = os.getenv("HELIUS_API_KEY", "")
HELIUS_BASE_URL = "https://api.helius.xyz/v0"

async def get_protocol_tvl(protocol_address: str) -> Dict[str, Any]:
    """
    Fetch TVL for a protocol from Helius.
    Returns: {tvl_usd: float, last_updated: datetime}
    """
    if not HELIUS_API_KEY:
        # Mock data for development
        return {
            "tvl_usd": 1_000_000,
            "last_updated": datetime.now().isoformat(),
            "currency": "USD"
        }
    
    try:
        async with httpx.AsyncClient() as client:
            # Helius doesn't have direct TVL endpoint, use token holder distribution
            response = await client.get(
                f"{HELIUS_BASE_URL}/address/{protocol_address}",
                params={"api-key": HELIUS_API_KEY}
            )
            response.raise_for_status()
            data = response.json()
            
            # Return mock structure for now
            return {
                "tvl_usd": data.get("lamports", 0) / 1_000_000_000,  # rough estimate
                "last_updated": datetime.now().isoformat(),
                "currency": "USD"
            }
    except Exception as e:
        print(f"Helius API error: {e}")
        return {"tvl_usd": 0, "last_updated": datetime.now().isoformat()}


async def get_token_holder_concentration(protocol_address: str) -> Dict[str, Any]:
    """
    Fetch token holder concentration (risk of whale dumps).
    Returns: {top_10_percent: float, gini_coefficient: float}
    """
    if not HELIUS_API_KEY:
        return {
            "top_10_percent": 45.0,  # % of supply held by top 10 holders
            "gini_coefficient": 0.65,  # 0-1, higher = more concentrated
        }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{HELIUS_BASE_URL}/tokens/{protocol_address}/holders",
                params={"api-key": HELIUS_API_KEY, "limit": 100}
            )
            response.raise_for_status()
            data = response.json()
            
            # Calculate concentration metrics
            holders = data.get("result", [])
            if not holders:
                return {"top_10_percent": 0, "gini_coefficient": 0}
            
            total_supply = sum(h["amount"] for h in holders)
            top_10_supply = sum(h["amount"] for h in holders[:10])
            
            return {
                "top_10_percent": (top_10_supply / total_supply * 100) if total_supply > 0 else 0,
                "gini_coefficient": calculate_gini(holders),
            }
    except Exception as e:
        print(f"Helius holder error: {e}")
        return {"top_10_percent": 50, "gini_coefficient": 0.7}


async def get_transaction_history(protocol_address: str, days: int = 30) -> Dict[str, Any]:
    """
    Get transaction volume and frequency over last N days.
    Returns: {transaction_count: int, avg_daily_volume: float}
    """
    if not HELIUS_API_KEY:
        return {
            "transaction_count": 5000,
            "avg_daily_volume": 166.67,
            "days": days
        }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{HELIUS_BASE_URL}/address/{protocol_address}/transactions",
                params={"api-key": HELIUS_API_KEY, "limit": 100}
            )
            response.raise_for_status()
            data = response.json()
            
            txs = data.get("result", [])
            return {
                "transaction_count": len(txs),
                "avg_daily_volume": len(txs) / days if days > 0 else 0,
                "days": days
            }
    except Exception as e:
        print(f"Helius transaction error: {e}")
        return {"transaction_count": 0, "avg_daily_volume": 0, "days": days}


async def check_exploit_history(protocol_address: str) -> Dict[str, Any]:
    """
    Check if protocol has known exploits or security issues.
    For now, returns empty (would integrate with Immunefi, etc.)
    """
    return {
        "known_exploits": 0,
        "security_audits": 0,
        "last_exploit": None
    }


def calculate_gini(holders: list) -> float:
    """
    Calculate Gini coefficient for wealth concentration.
    0 = perfect equality, 1 = perfect inequality
    """
    if not holders:
        return 0
    
    amounts = [h.get("amount", 0) for h in holders]
    amounts.sort()
    
    n = len(amounts)
    cumsum = sum(amounts)
    
    if cumsum == 0:
        return 0
    
    gini = (2 * sum((i + 1) * amounts[i] for i in range(n))) / (n * cumsum) - (n + 1) / n
    return max(0, min(1, gini))  # Clamp to [0, 1]
