# Parapet API Documentation

## Overview

Parapet is an AI-powered DeFi risk scoring protocol for Solana. The API provides real-time risk assessment for any Solana protocol.

## Base URL

```
https://api.parapet.ai (production - TBD)
http://localhost:8000 (development)
```

## Endpoints

### Health Check

**GET** `/health`

Check if the API is running.

**Response:**
```json
{
  "status": "ok",
  "timestamp": "2026-02-24T22:45:00"
}
```

---

### Score Protocol (Main Endpoint)

**POST** `/api/score`

Calculate risk score for a Solana protocol.

**Request:**
```json
{
  "protocol_address": "11111111111111111111111111111111",
  "name": "Optional Protocol Name",
  "age_days": 90
}
```

**Response:**
```json
{
  "protocol_address": "11111111111111111111111111111111",
  "overall_score": 65,
  "risk_level": "High",
  "breakdown": {
    "age": 50,
    "concentration": 75,
    "tvl": 45,
    "activity": 40,
    "security": 60,
    "team": 70
  },
  "factors": [
    "High holder concentration (45.2% in top 10 holders)",
    "Low TVL ($500,000) - may not sustain operations",
    "Team identity unknown/anonymous"
  ],
  "explanation": "Protocol: 11111...\n\nRisk Assessment: This protocol scores 65/100 (High Risk)\n\nKey Risk Factors:\n  1. High holder concentration...",
  "timestamp": "2026-02-24T22:45:00"
}
```

**Risk Levels:**
- `Low` (0-20): Safe for most investors
- `Medium` (20-50): Moderate risk, do your own research
- `High` (50-75): Significant risks, only invest what you can afford to lose
- `Critical` (75-100): Extreme risk, exercise extreme caution

---

### Get Protocol Details

**GET** `/api/protocol/:address`

Get detailed protocol analysis with all underlying data.

**Response:**
```json
{
  "protocol": {
    "address": "11111111111111111111111111111111",
    "tvl_usd": 500000,
    "top_10_percent": 45.2,
    "gini_coefficient": 0.65,
    "transaction_count": 5000,
    "avg_daily_volume": 166.7,
    "known_exploits": 0,
    "security_audits": 0,
    "team_known": false,
    "age_days": 90
  },
  "risk_score": {
    "overall": 65,
    "level": "High",
    "breakdown": {...},
    "factors": [...],
    "explanation": "..."
  },
  "timestamp": "2026-02-24T22:45:00"
}
```

---

### Subscribe (Coming Soon)

**POST** `/api/subscribe`

Start a paid subscription.

**Plans:**
- `free`: $0/month (limited API calls)
- `pro`: $99/month (1000 scores/month)
- `enterprise`: Custom pricing

---

## Scoring Methodology

### Scoring Factors

Risk score is calculated from 6 equally-weighted factors:

1. **Age Risk** (15% weight)
   - Newer protocols are riskier
   - <30 days: 90 points
   - 30-90 days: 70 points
   - 90-180 days: 40 points
   - 180-730 days: 10 points
   - >2 years: 5 points

2. **Holder Concentration** (25% weight)
   - Top 10% holders control supply
   - High concentration = higher risk
   - Based on Gini coefficient + top-10 analysis

3. **TVL** (10% weight)
   - Total Value Locked
   - Smaller TVL = higher risk
   - <$100k: 85 points, >$100M: 5 points

4. **Transaction Activity** (15% weight)
   - Daily transaction volume
   - Low activity = higher risk
   - <10 tx/day: 80 points, >500 tx/day: 5 points

5. **Security** (20% weight)
   - Known exploits, security audits
   - Each exploit: +25 points
   - Each audit: -15 points

6. **Team** (15% weight)
   - Known vs anonymous team
   - Unknown team: 70 points, Known team: 20 points

### Overall Score Calculation

```
Overall Score = (Age×0.15 + Concentration×0.25 + TVL×0.10 + Activity×0.15 + Security×0.20 + Team×0.15)
```

All scores are 0-100, with final score clamped to [0, 100].

---

## Error Responses

**400 Bad Request**
```json
{
  "detail": "Invalid Solana address"
}
```

**500 Internal Server Error**
```json
{
  "detail": "Error scoring protocol: ..."
}
```

---

## Rate Limits

Coming soon (per subscription plan).

---

## Authentication

Coming soon (JWT tokens for paid tiers).
