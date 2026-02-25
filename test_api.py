#!/usr/bin/env python3
"""
Quick test script to verify the risk scoring engine works.
No external dependencies needed (mocks Helius data).
"""

import sys
sys.path.insert(0, 'backend')

from models.risk_scorer import RiskScorer

def test_scoring():
    """Test the risk scoring formula."""
    scorer = RiskScorer()
    
    # Test case 1: New, risky protocol
    risky_protocol = {
        "address": "11111111111111111111111111111111",
        "age_days": 15,  # Very new
        "tvl_usd": 50_000,  # Low TVL
        "top_10_percent": 60,  # High concentration
        "gini_coefficient": 0.75,  # High inequality
        "transaction_count": 100,  # Low activity
        "avg_daily_volume": 3,  # Very low
        "known_exploits": 1,  # Has been exploited
        "security_audits": 0,  # No audits
        "team_known": False,  # Anonymous
    }
    
    score = scorer.score(risky_protocol)
    print("=" * 60)
    print("TEST 1: RISKY PROTOCOL")
    print("=" * 60)
    print(f"Address: {score.explanation.split()[1]}")
    print(f"Overall Score: {score.overall_score}/100")
    print(f"Risk Level: {score.risk_level}")
    print("\nBreakdown:")
    for key, val in score.breakdown.items():
        print(f"  {key:15s}: {val:3d}/100")
    print("\nRisk Factors:")
    for factor in score.factors:
        print(f"  [!] {factor}")
    
    # Test case 2: Safe, mature protocol
    safe_protocol = {
        "address": "EPjFWaLb3odcccccccccccccccccccccccccccccccc",
        "age_days": 1000,  # 2+ years old
        "tvl_usd": 500_000_000,  # $500M+ TVL
        "top_10_percent": 15,  # Low concentration
        "gini_coefficient": 0.3,  # Low inequality
        "transaction_count": 50000,  # High activity
        "avg_daily_volume": 1667,  # Very high
        "known_exploits": 0,  # No exploits
        "security_audits": 3,  # Multiple audits
        "team_known": True,  # Known team
    }
    
    score2 = scorer.score(safe_protocol)
    print("\n" + "=" * 60)
    print("TEST 2: SAFE PROTOCOL")
    print("=" * 60)
    print(f"Address: {score2.explanation.split()[1]}")
    print(f"Overall Score: {score2.overall_score}/100")
    print(f"Risk Level: {score2.risk_level}")
    print("\nBreakdown:")
    for key, val in score2.breakdown.items():
        print(f"  {key:15s}: {val:3d}/100")
    print("\nRisk Factors:")
    if score2.factors:
        for factor in score2.factors:
            print(f"  • {factor}")
    else:
        print("  [OK] No major risk factors")
    
    # Verify scoring makes sense
    assert score.overall_score > score2.overall_score, "Risky protocol should have higher score"
    assert score.risk_level in ["High", "Critical"], f"Risky protocol should be High/Critical, got {score.risk_level}"
    assert score2.risk_level in ["Low", "Medium"], f"Safe protocol should be Low/Medium, got {score2.risk_level}"
    
    print("\n" + "=" * 60)
    print("[PASS] ALL TESTS PASSED")
    print("=" * 60)
    print(f"\nScoring formula is working correctly!")
    print(f"Risky protocol: {score.overall_score}/100 ({score.risk_level})")
    print(f"Safe protocol:  {score2.overall_score}/100 ({score2.risk_level})")

if __name__ == "__main__":
    test_scoring()
