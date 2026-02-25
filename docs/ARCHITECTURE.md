# Parapet Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (React)                         │
│  ┌──────────────┐  ┌─────────────────┐  ┌──────────────────┐   │
│  │ Score Search │  │ Portfolio Track │  │ Pricing / Auth   │   │
│  └──────────────┘  └─────────────────┘  └──────────────────┘   │
└─────────────────────────────┬───────────────────────────────────┘
                              │ HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Backend API (FastAPI)                       │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐    │
│  │ /api/score → Risk Scoring Engine                       │    │
│  │ /api/protocol/:address → Detailed Analysis             │    │
│  │ /api/subscribe → Stripe Integration                    │    │
│  │ /api/auth → JWT Authentication                         │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Risk Scorer                                              │   │
│  │  - Age risk calculator                                   │   │
│  │  - Holder concentration analyzer                         │   │
│  │  - TVL evaluator                                         │   │
│  │  - Activity detector                                     │   │
│  │  - Security checker                                      │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────┬───────────────────────────────────┘
            │                 │                 │
            ▼                 ▼                 ▼
    ┌──────────────┐  ┌───────────────┐  ┌──────────────┐
    │ Helius API   │  │ PostgreSQL     │  │ Stripe API   │
    │ (Solana)     │  │ (Protocol DB)  │  │ (Payments)   │
    └──────────────┘  └───────────────┘  └──────────────┘
```

## Component Details

### Frontend (React)

**Stack:**
- React 18 + TypeScript
- Tailwind CSS for styling
- React Query for API calls
- Zustand for state management

**Components:**
- `ScoreCard.jsx` - Display risk score + breakdown
- `PortfolioTracker.jsx` - Multi-protocol aggregation
- `PricingPage.jsx` - Subscription tiers
- `Auth.jsx` - Login/signup with Clerk
- `Dashboard.jsx` - Main dashboard

**Deployment:** Vercel

---

### Backend (FastAPI)

**Stack:**
- Python 3.10+
- FastAPI for API framework
- SQLAlchemy for ORM
- Pydantic for validation

**Modules:**

1. **main.py** - FastAPI app, route setup
2. **models/** - Data models
   - `protocol.py` - SQLAlchemy ORM models
   - `risk_scorer.py` - Risk scoring logic
   - `payment.py` - Payment models (TBD)
3. **routes/** - Endpoint handlers
   - `scoring.py` - Risk scoring endpoints
   - `auth.py` - JWT auth (TBD)
   - `payment.py` - Stripe integration (TBD)
4. **integrations/** - External service clients
   - `helius.py` - Solana data fetching
   - `stripe.py` - Stripe client (TBD)
   - `solana_blockchain.py` - Direct blockchain calls (TBD)

**Deployment:** Railway

---

### Database (PostgreSQL)

**Neon (free tier)**

**Tables:**
```sql
-- Protocols
CREATE TABLE protocols (
  address VARCHAR(255) PRIMARY KEY,
  name VARCHAR(255),
  tvl_usd FLOAT,
  age_days INTEGER,
  last_scored TIMESTAMP,
  score INTEGER,
  risk_level VARCHAR(50)
);

-- Users
CREATE TABLE users (
  id VARCHAR(255) PRIMARY KEY,
  email VARCHAR(255) UNIQUE,
  plan VARCHAR(50),
  subscribed_at TIMESTAMP,
  stripe_customer_id VARCHAR(255)
);

-- Scores (audit trail)
CREATE TABLE scores (
  id SERIAL PRIMARY KEY,
  protocol_address VARCHAR(255),
  score INTEGER,
  breakdown JSONB,
  factors JSONB,
  created_at TIMESTAMP,
  FOREIGN KEY (protocol_address) REFERENCES protocols(address)
);
```

---

### Risk Scoring Engine

**Location:** `backend/models/risk_scorer.py`

**Formula:**
```
Score = (Age×0.15 + Concentration×0.25 + TVL×0.10 + Activity×0.15 + Security×0.20 + Team×0.15)
```

**Why this formula:**
- Weighted by impact on actual risk
- Holder concentration (25%) = most important → whale risk
- Security (20%) = second most important → exploit risk
- Age (15%) = new protocols need scrutiny
- Team (15%) = anonymity raises concerns
- TVL (10%) → activity (15%) = less predictive but important
- Age (15%) = newer = riskier

**Accuracy > Marketing:**
- Transparent scoring (show math)
- Conservative estimates
- No black-box AI (yet)
- Will add GPT-4 explanations later

---

### External Integrations

#### Helius API (Solana Data)

**Endpoints Used:**
- `/address/{address}` - Get account info
- `/address/{address}/transactions` - Get transaction history
- `/tokens/{address}/holders` - Get token holders

**Rate Limit:** 10k RPS (free tier)

**Cost:** Free for MVP

#### Stripe (Payments)

**Future Integration:**
- Create subscription on `/api/subscribe`
- Webhook for payment confirmation
- Track in `users` table

#### Auth (Clerk or Auth0)

**Future Integration:**
- User registration/login
- JWT token generation
- Protect `/api/subscribe` endpoint

---

## Data Flow

### Scoring a Protocol

```
1. Frontend: User enters protocol address
2. Frontend: POST /api/score
3. Backend: Validate address
4. Backend: Fetch data from Helius
   - TVL
   - Holder distribution
   - Transaction history
   - Smart contract age
5. Backend: Run risk scoring formula
6. Backend: Return score + breakdown + explanation
7. Frontend: Display results with charts
```

### Subscription Flow (Future)

```
1. User selects plan on pricing page
2. Frontend: Redirect to Stripe checkout
3. Stripe: Collect payment
4. Stripe: Webhook → Backend
5. Backend: Create subscription in database
6. Backend: Issue JWT token
7. Frontend: Store token, show dashboard
8. API: Check token on each request
```

---

## Deployment Pipeline

### Phase 1 (This Week)

**MVP on localhost:**
- Backend running on `http://localhost:8000`
- Mock Helius data (no API key needed)
- In-memory database (no PostgreSQL yet)

### Phase 2 (Week 2)

**Deploy to Railway + Vercel:**
- Backend: Railway (free tier)
- Frontend: Vercel (free tier)
- Database: Neon PostgreSQL (free tier)
- Domain: Parapet.ai (buy from Namecheap)

### Phase 3 (Week 3-4)

**Go live:**
- Add Stripe integration
- Add Auth0/Clerk
- Add real Helius API key
- Launch on Product Hunt

---

## Development Workflow

**Local Setup:**
```bash
# Backend
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload

# Frontend
cd frontend
npm install
npm start
```

**Testing:**
```bash
# API test (manual for now)
curl -X POST http://localhost:8000/api/score \
  -H "Content-Type: application/json" \
  -d '{"protocol_address": "11111111111111111111111111111111"}'
```

---

## Future Enhancements

1. **ML Risk Predictions**
   - Train on historical exploits
   - Predict future risk trends

2. **Insurance Products**
   - Automated insurance claims
   - Claims payout via Solana Pay

3. **Risk Alerts**
   - Monitor protocols for changes
   - Notify users of risk increases

4. **Leaderboards**
   - Safest protocols
   - Fastest growing protocols
   - Most exploited protocols

5. **Multi-Chain**
   - Ethereum support
   - Polygon support
   - Arbitrum support
