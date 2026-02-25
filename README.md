# Parapet 🪂

**AI-powered DeFi risk scoring + insurance protocol on Solana**

Stop gambling with your DeFi deposits. Get a risk score for *any* Solana protocol in seconds.

---

## What is Parapet?

Parapet scores the risk of any Solana protocol using AI + on-chain data.

**Input:** Protocol address → **Output:** Risk score (0-100) + explanation

### Risk Factors

Our scoring model analyzes 6 key factors:

1. **Age** (15%) - Newer = riskier
2. **Holder Concentration** (25%) - Whale dominance = riskier
3. **TVL** (10%) - Smaller treasury = riskier
4. **Transaction Activity** (15%) - Low activity = riskier
5. **Security** (20%) - Exploits + audits
6. **Team** (15%) - Known vs anonymous

### Risk Levels

- 🟢 **Low** (0-20): Safe
- 🟡 **Medium** (20-50): Do your own research
- 🔴 **High** (50-75): High risk
- ⛔ **Critical** (75-100): Extreme risk

---

## Quick Start

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Visit `http://localhost:8000/docs` for interactive API docs.

### Test the API

```bash
curl -X POST http://localhost:8000/api/score \
  -H "Content-Type: application/json" \
  -d '{
    "protocol_address": "11111111111111111111111111111111",
    "age_days": 90
  }'
```

### Frontend (Coming Soon)

```bash
cd frontend
npm install
npm run dev
```

---

## API Endpoints

### POST `/api/score`

Score a protocol.

**Request:**
```json
{
  "protocol_address": "EPjFWaLb3odcccccccccccccccccccccccccccccccc",
  "age_days": 90
}
```

**Response:**
```json
{
  "protocol_address": "EPjFWaLb3odcccccccccccccccccccccccccccccccc",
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
    "Low TVL ($500,000) - may not sustain operations"
  ],
  "explanation": "...",
  "timestamp": "2026-02-24T22:45:00"
}
```

### GET `/api/protocol/:address`

Get detailed analysis.

### POST `/api/subscribe`

(Coming soon) Start a paid subscription.

---

## Pricing

### Free Tier
- 10 scores/month
- Public protocols only
- No portfolio tracking

### Pro ($99/month)
- 1,000 scores/month
- Priority support
- Portfolio tracking
- Risk alerts

### Enterprise
- Unlimited scores
- Custom integrations
- Dedicated support

---

## Architecture

```
Frontend (React) → Backend (FastAPI) → Helius API + PostgreSQL + Stripe
```

See `docs/ARCHITECTURE.md` for details.

---

## Project Structure

```
parapet/
├── backend/
│   ├── main.py                  # FastAPI app
│   ├── models/
│   │   ├── risk_scorer.py       # Risk scoring formula
│   │   ├── protocol.py          # Database models
│   │   └── payment.py           # Payment models
│   ├── routes/
│   │   ├── scoring.py           # Score endpoints
│   │   ├── auth.py              # Auth endpoints
│   │   └── payment.py           # Payment endpoints
│   ├── integrations/
│   │   ├── helius.py            # Solana data fetching
│   │   ├── stripe.py            # Payment processing
│   │   └── solana_blockchain.py # Direct blockchain calls
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── pages/               # Page components
│   │   └── styles/              # CSS
│   └── package.json
├── docs/
│   ├── API.md                   # API documentation
│   ├── ARCHITECTURE.md          # System design
│   └── ROADMAP.md               # Release plan
└── README.md
```

---

## Development

### Setup

1. Clone repo
2. Copy `.env.example` to `.env`
3. Install dependencies
4. Run backend: `python -m uvicorn backend.main:app --reload`
5. Run frontend: `npm run dev`

### Tech Stack

- **Backend:** Python FastAPI
- **Frontend:** React + TypeScript
- **Database:** PostgreSQL (Neon)
- **Auth:** Clerk/Auth0
- **Payments:** Stripe
- **Hosting:** Railway (backend), Vercel (frontend)
- **Data:** Helius API

---

## Roadmap

**Week 1:** Core API working (✅ NOW)
**Week 2:** Frontend + Database
**Week 3:** Beta testing + refinement
**Week 4:** Launch to public

See `docs/ROADMAP.md` for full timeline.

---

## Why Parapet?

A parapet is a barrier that protects you from falling. We're building a barrier to protect your DeFi investments.

---

## License

MIT

---

## Contact

- **Twitter:** [@ParapetAI](https://twitter.com/ParapetAI)
- **Discord:** [Join our server](https://discord.gg/parapet)
- **Email:** hello@parapet.ai

---

## Disclaimer

Parapet provides risk scores for informational purposes only. Always do your own research before investing. Past performance is not indicative of future results. Cryptocurrency is high-risk.

---

## Contributing

We're accepting beta testers! Join the Discord and let us know you're interested.

---

Built with ❤️ for the Solana community.
