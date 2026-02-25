# Parapet Roadmap - MVP to Launch

## Timeline: 4 Weeks

---

## WEEK 1: Foundation (This Week)

### Core Build (Tue-Thu)

**✅ Backend Foundation**
- [x] Set up FastAPI project structure
- [x] Create risk scoring formula (6-factor model)
- [x] Integrate Helius API (mock + real)
- [x] Build POST /api/score endpoint (working MVP)
- [x] Add GET /api/protocol/:address endpoint
- [x] Documentation (API.md, ARCHITECTURE.md)

**Deliverable by EOW:** First API endpoint works. Can score a protocol.

```bash
curl -X POST http://localhost:8000/api/score \
  -H "Content-Type: application/json" \
  -d '{"protocol_address": "11111111111111111111111111111111", "age_days": 90}'
```

**Frontend Start**
- [ ] Create React app (Vite)
- [ ] Basic layout (header, search, results)
- [ ] ScoreCard component (display score + breakdown)
- [ ] Call /api/score endpoint
- [ ] Show results

**Testing**
- [ ] Manual API tests (curl, Postman)
- [ ] Test with real Solana addresses (if API key available)
- [ ] Validate scoring logic

---

## WEEK 2: MVP Features

### Backend

- [ ] Database setup (Neon PostgreSQL)
  - [ ] Create tables (protocols, users, scores)
  - [ ] Migrations
  - [ ] Save scores to database

- [ ] Authentication (JWT tokens)
  - [ ] POST /api/auth/signup
  - [ ] POST /api/auth/login
  - [ ] Protect endpoints with @requires_auth

- [ ] Better data pipeline
  - [ ] Cache protocol scores (24h TTL)
  - [ ] Batch score multiple protocols
  - [ ] Add error handling + retries

- [ ] Stripe integration
  - [ ] POST /api/subscribe endpoint
  - [ ] Create Stripe customer
  - [ ] Webhook for payment confirmation

### Frontend

- [ ] Dashboard page
  - [ ] Search box → call /api/score
  - [ ] Show risk score + breakdown
  - [ ] Display factors + explanation

- [ ] Portfolio Tracker
  - [ ] Add multiple protocols
  - [ ] Aggregate risk score
  - [ ] Remove protocols

- [ ] Pricing page
  - [ ] Free tier info
  - [ ] Pro ($99/mo)
  - [ ] Enterprise (custom)
  - [ ] Stripe integration

- [ ] Auth UI
  - [ ] Sign up form
  - [ ] Login form
  - [ ] Logout button
  - [ ] Protected routes

- [ ] Styling
  - [ ] Tailwind CSS
  - [ ] Responsive design
  - [ ] Dark mode (optional)

### Deployment

- [ ] Deploy backend to Railway
  - [ ] Set up PostgreSQL (Neon)
  - [ ] Configure environment variables
  - [ ] Test in production

- [ ] Deploy frontend to Vercel
  - [ ] Connect Git repo
  - [ ] Set API endpoint to Railway
  - [ ] Test live

- [ ] Domain
  - [ ] Buy Parapet.ai
  - [ ] Configure DNS
  - [ ] SSL certificate

---

## WEEK 3: Beta Launch

### MVP Refinement

- [ ] Bug fixes from testing
- [ ] Performance optimization
  - [ ] Optimize scoring formula
  - [ ] Cache Helius queries
  - [ ] Database indexing

- [ ] Enhanced explanations
  - [ ] GPT-4 integration (optional)
  - [ ] Better factor explanations

- [ ] Real Helius data
  - [ ] Use real API key
  - [ ] Validate against live protocols
  - [ ] Adjust scoring if needed

### Beta Testing

- [ ] Get 3 beta users (friends, Discord, Twitter)
- [ ] Collect feedback
- [ ] Track metrics
  - [ ] Scores calculated
  - [ ] Users signed up
  - [ ] Conversion to paid

### Marketing Prep

- [ ] Product Hunt setup
  - [ ] Create Product Hunt account
  - [ ] Prepare description + screenshots
  - [ ] Arrange launch day

- [ ] Twitter presence
  - [ ] Create account (@ParapetAI)
  - [ ] Share progress updates
  - [ ] Engage with community

- [ ] Documentation
  - [ ] API documentation (live Swagger)
  - [ ] Getting started guide
  - [ ] FAQ

---

## WEEK 4: Go Live

### Final Polishing

- [ ] Fix remaining bugs
- [ ] Performance tuning
- [ ] Security audit (basic)
- [ ] User feedback implementation

### Launch

- [ ] Product Hunt launch (Thursday)
  - [ ] Post at 12:01 AM UTC
  - [ ] Monitor for upvotes
  - [ ] Respond to comments

- [ ] Twitter launch
  - [ ] Share Product Hunt link
  - [ ] Tell the story
  - [ ] Engage with community

- [ ] Outreach
  - [ ] Email crypto VCs
  - [ ] Post in Discord communities
  - [ ] Comment on relevant Reddit threads

### Target: First Paying Customer(s)

- Aim for 3-5 signups
- At least 1 paid subscription
- Get testimonials + feedback

---

## Success Metrics

### Week 1 (End)
- ✅ POST /api/score endpoint working
- ✅ Can calculate risk score for any Solana address
- ✅ Basic frontend displays results

### Week 2 (End)
- 10+ protocols scored
- 5+ users signed up (free tier)
- Live at parapet.ai
- Basic API working

### Week 3 (End)
- 3 beta users actively using
- 50+ protocols in database
- Bug fixes implemented
- Product Hunt ready

### Week 4 (End)
- 50+ total users
- 3-5 paying customers
- Positive feedback/testimonials
- Ready for seed funding pitch

---

## Potential Blockers & Mitigation

| Blocker | Impact | Mitigation |
|---------|--------|-----------|
| Helius API rate limits | Can't fetch data | Use mocks, then upgrade API plan |
| PostgreSQL setup | Can't persist data | Use Neon free tier, simple migrations |
| Stripe integration | Can't collect payments | Skip for MVP, add after launch |
| User authentication | Can't track users | Use Clerk (easiest integration) |
| Solana address validation | Bad scores | Validate on-chain or use regex |

---

## Weekly Progress Log

Each morning, log:
- What was built yesterday
- What's blocking progress
- What's next

Post to Telegram for visibility.

---

## MVP Definition

**Minimum:** What users must do before we launch
1. ✅ Enter protocol address
2. ✅ Get risk score (0-100)
3. ✅ See breakdown of factors
4. ✅ Subscribe to Pro plan
5. Create account + login
6. Save portfolio (optional for MVP)

**Launch when:** All 4 required features work end-to-end.

---

## Post-MVP (Week 5+)

If things go well:
- Insurance product (claims payout)
- Risk alerts (monitor + notify)
- Leaderboards (safest protocols)
- Multi-chain (Ethereum, Polygon)
- API rate limit enforcement
- Advanced analytics dashboard
