# Parapet Deployment Checklist - Week 2

**Goal:** Get MVP live at parapet.ai

---

## Phase 1: Database Setup (Monday)

### PostgreSQL (Neon - Free Tier)

- [ ] Create account at https://neon.tech
- [ ] Create new project (free tier)
- [ ] Get connection string
- [ ] Save to `.env` as `DATABASE_URL`

**Example:**
```
postgresql://user:password@ep-xxx.neon.tech/parapet
```

### Database Migrations

- [ ] Create tables:
  ```sql
  CREATE TABLE protocols (
    address VARCHAR(255) PRIMARY KEY,
    name VARCHAR(255),
    tvl_usd FLOAT,
    score INTEGER,
    risk_level VARCHAR(50),
    last_scored TIMESTAMP
  );
  
  CREATE TABLE users (
    id VARCHAR(255) PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    plan VARCHAR(50),
    stripe_customer_id VARCHAR(255)
  );
  
  CREATE TABLE scores (
    id SERIAL PRIMARY KEY,
    protocol_address VARCHAR(255),
    score INTEGER,
    breakdown JSONB,
    factors JSONB,
    created_at TIMESTAMP
  );
  ```

- [ ] Update `backend/models/protocol.py` with ORM models
- [ ] Create database connection in `main.py`
- [ ] Test database queries

---

## Phase 2: Backend Deployment (Tuesday)

### Railway Setup

1. [ ] Create account at https://railway.app
2. [ ] Create new project
3. [ ] Connect GitHub repo (parapet)
4. [ ] Configure environment:
   - [ ] `DATABASE_URL` = Neon connection string
   - [ ] `HELIUS_API_KEY` = (leave blank for now, uses mock data)
   - [ ] `PORT` = 8000
   - [ ] `DEBUG` = false
5. [ ] Deploy!
6. [ ] Get production URL (e.g., `https://parapet-backend.railway.app`)

### Post-Deploy Tests

- [ ] Check `/health` endpoint
- [ ] Test `/api/score` endpoint with curl
- [ ] Verify database connectivity
- [ ] Check logs for errors

---

## Phase 3: Frontend Deployment (Wednesday)

### Vercel Setup

1. [ ] Create account at https://vercel.com
2. [ ] Import GitHub project
3. [ ] Configure environment:
   - [ ] `VITE_API_URL` = `https://parapet-backend.railway.app`
4. [ ] Deploy!
5. [ ] Get production URL (e.g., `https://parapet.vercel.app`)

### Update Frontend

- [ ] Change API endpoint from `localhost:8000` to production URL
- [ ] Test all endpoints work
- [ ] Test scoring works end-to-end

---

## Phase 4: Domain + SSL (Thursday)

### Buy Domain

- [ ] Buy `parapet.ai` from:
  - Namecheap (cheap + easy)
  - GoDaddy
  - Other registrar

- [ ] Update DNS:
  - Frontend: Point to Vercel nameservers
  - Backend: Point to Railway (or subdomain)

**DNS Setup Example:**
```
Vercel Frontend:
A @ to vercel.com
CNAME parapet.ai to cname.vercel-dns.com

Railway Backend:
CNAME api to api.railway.app
```

- [ ] SSL certificates (automatic with Vercel + Railway)

- [ ] Update `.env` in frontend:
  - `VITE_API_URL` = `https://api.parapet.ai`

---

## Phase 5: Pre-Launch Testing (Friday)

### Functionality Tests

- [ ] Score protocol from frontend
- [ ] Save score to database
- [ ] Load scores from database
- [ ] Test with 5+ real Solana addresses
- [ ] Verify scoring accuracy

### Performance Tests

- [ ] Load testing (e.g., 100 requests/sec)
- [ ] Database query performance
- [ ] API response time (<500ms)

### Security Tests

- [ ] Check for SQL injection vulnerabilities
- [ ] Validate input sanitization
- [ ] Test CORS settings
- [ ] Check rate limiting (add if needed)

---

## Optional: Stripe Integration (Week 2, if time)

### Stripe Setup

- [ ] Create Stripe account
- [ ] Create 3 price points:
  - Free: $0/mo
  - Pro: $99/mo
  - Enterprise: custom
- [ ] Get API keys (secret + publishable)
- [ ] Save to `.env`

### Backend Changes

- [ ] Create `routes/payment.py`
- [ ] Implement `POST /api/subscribe`
  - Create Stripe customer
  - Create subscription
  - Save to `users` table
  - Return JWT token
- [ ] Add Stripe webhook handler
- [ ] Protect paid endpoints with auth

### Frontend Changes

- [ ] Create pricing page
- [ ] Add Stripe checkout button
- [ ] Redirect after payment

---

## Launch Checklist (EOW)

**Frontend:**
- [ ] Live at parapet.ai
- [ ] Can enter protocol address
- [ ] Shows risk score
- [ ] Portfolio tracker works

**Backend:**
- [ ] Live at api.parapet.ai
- [ ] All endpoints respond
- [ ] Database working
- [ ] Logs clean (no errors)

**Infrastructure:**
- [ ] Domain working
- [ ] SSL certificates valid
- [ ] Environment variables set
- [ ] Backups configured

**Marketing:**
- [ ] Landing page copy ready
- [ ] Product Hunt setup (draft)
- [ ] Twitter threads drafted
- [ ] Demo video recorded

---

## Rollback Plan

If something breaks:

1. **Backend broken?**
   - Roll back Railway deployment
   - Check database connection
   - Review recent code changes

2. **Frontend broken?**
   - Roll back Vercel deployment
   - Check API endpoint config
   - Clear browser cache

3. **Database issues?**
   - Restore from Neon backups
   - Check for locked tables
   - Verify connection limits

---

## Post-Launch (Week 3+)

Once live:

- [ ] Add Sentry for error tracking
- [ ] Add analytics (Google Analytics, Mixpanel)
- [ ] Monitor uptime
- [ ] Set up alerts for errors
- [ ] Collect user feedback
- [ ] Fix bugs + iterate

---

## Getting Help

**Railway Issues:**
- Check Railway docs: https://docs.railway.app
- Railway Discord community

**Vercel Issues:**
- Check Vercel docs: https://vercel.com/docs
- Vercel support

**Neon Issues:**
- Check Neon docs: https://neon.tech/docs
- Neon Discord community

**Stripe Issues:**
- Check Stripe docs: https://stripe.com/docs
- Stripe support

---

## Timeline

| Day | Task | Owner | Status |
|-----|------|-------|--------|
| Mon | Database + migrations | TBD | ⏳ |
| Tue | Deploy backend | TBD | ⏳ |
| Wed | Deploy frontend | TBD | ⏳ |
| Thu | Domain + DNS | TBD | ⏳ |
| Fri | Testing + launch | TBD | ⏳ |

---

**Good luck! 🚀 You've got this.**

Once this is done, we can get real feedback from beta users.
