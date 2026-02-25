# Parapet - Quick Start Guide

**Get the API running in 5 minutes.**

---

## Option 1: Test Scoring Engine (No Setup)

The risk scorer works standalone - no external dependencies.

```bash
cd parapet
python test_api.py
```

**Output:**
```
TEST 1: RISKY PROTOCOL
Score: 84/100 (Critical)
Factors: High concentration, Low TVL, Exploited, etc.

TEST 2: SAFE PROTOCOL
Score: 20/100 (Low)
```

This proves the scoring logic is working correctly.

---

## Option 2: Run Full API (5 min setup)

### Step 1: Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Start Server
```bash
python -m uvicorn main:app --reload
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

### Step 3: Test the API

**Visit in browser:**
```
http://localhost:8000/docs
```

This opens the interactive Swagger UI where you can test endpoints.

**Or use curl:**
```bash
curl -X POST http://localhost:8000/api/score \
  -H "Content-Type: application/json" \
  -d '{
    "protocol_address": "EPjFWaLb3odcccccccccccccccccccccccccccccccc",
    "age_days": 90
  }'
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
  "factors": [...],
  "explanation": "..."
}
```

---

## Option 3: Run Frontend (Local Development)

### Step 1: Install Dependencies
```bash
cd frontend
npm install
```

### Step 2: Start Dev Server
```bash
npm run dev
```

Visit: `http://localhost:5173`

**Note:** You need the backend running on `http://localhost:8000` for the frontend to work.

---

## API Endpoints

### Health Check
```bash
GET http://localhost:8000/health
```

### Score a Protocol
```bash
POST http://localhost:8000/api/score
Content-Type: application/json

{
  "protocol_address": "EPjFWaLb3odcccccccccccccccccccccccccccccccc",
  "age_days": 90
}
```

### Get Detailed Analysis
```bash
GET http://localhost:8000/api/protocol/EPjFWaLb3odcccccccccccccccccccccccccccccccc
```

---

## Understanding the Score

**0-20 (Low Risk):** Safe
- Mature protocol, high TVL, good track record
- Good for conservative investors

**20-50 (Medium Risk):** Moderate
- Some concerns but generally safe
- Do your own research

**50-75 (High Risk):** Risky
- Multiple warning signs
- Only invest what you can afford to lose

**75-100 (Critical Risk):** Extreme
- Major red flags
- Very high risk of loss

---

## What Gets Scored?

The engine analyzes 6 factors:

1. **Age** (15%) - Newer = riskier
2. **Holder Concentration** (25%) - Whales = riskier
3. **TVL** (10%) - Smaller = riskier
4. **Activity** (15%) - Lower = riskier
5. **Security** (20%) - Exploits = riskier
6. **Team** (15%) - Anonymous = riskier

---

## Common Issues

**"Connection refused"**
- Backend is not running
- Make sure you ran `python -m uvicorn main:app --reload`

**"Invalid address"**
- Address is too short or malformed
- Solana addresses are 44 characters
- Example: `EPjFWaLb3odcccccccccccccccccccccccccccccccc`

**"CORS error"**
- Frontend and backend are on different URLs
- Backend has CORS enabled, should be fine

---

## Development Tips

### Mock Data
The API works without external API keys:
- Uses mock Helius data (can be replaced with real API key later)
- No database needed yet (works in memory)
- Perfect for testing scoring logic

### Debug Scoring
Edit `backend/main.py` and change any test protocol data to see how scores change.

### Test Different Scenarios
Edit `test_api.py` to test different protocol characteristics:
- Change `age_days`, `tvl_usd`, `top_10_percent`, etc.
- Run `python test_api.py` to see new scores

---

## What's Next?

**This Week:**
- [x] API working
- [ ] Deploy to Railway (backend)
- [ ] Deploy to Vercel (frontend)

**Next Week:**
- [ ] Add database (PostgreSQL)
- [ ] Add authentication
- [ ] Add payments (Stripe)

---

## Need Help?

Check the docs:
- `docs/API.md` - Full API documentation
- `docs/ARCHITECTURE.md` - System design
- `docs/ROADMAP.md` - Feature roadmap

Or read the code - it's well-documented!

---

**That's it! You're ready to test Parapet.** 🚀
