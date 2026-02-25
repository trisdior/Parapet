"""
Risk Scoring Engine for Solana Protocols.
Transparent, formula-based scoring with AI explanations.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any, List, Tuple
import math


@dataclass
class RiskScore:
    """Complete risk score with breakdown."""
    overall_score: int  # 0-100
    risk_level: str  # "Low", "Medium", "High", "Critical"
    breakdown: Dict[str, int]  # Component scores
    factors: List[str]  # Risk factors found
    explanation: str  # Human-readable explanation


class RiskScorer:
    """
    Calculates risk scores for Solana protocols.
    
    Scoring factors (weighted):
    1. Age Risk (15%) - Newer = riskier
    2. Holder Concentration (25%) - Whales = riskier
    3. TVL (10%) - Smaller TVL = riskier (harder to sustain)
    4. Transaction Activity (15%) - Low activity = riskier
    5. Security History (20%) - Exploits/audits
    6. Team Reputation (15%) - Unknown team = riskier
    """
    
    def __init__(self):
        self.weights = {
            "age": 0.15,
            "concentration": 0.25,
            "tvl": 0.10,
            "activity": 0.15,
            "security": 0.20,
            "team": 0.15,
        }
    
    def score(self, protocol_data: Dict[str, Any]) -> RiskScore:
        """
        Calculate risk score from protocol data.
        
        Args:
            protocol_data: Dict with keys:
                - address: str
                - age_days: int
                - tvl_usd: float
                - top_10_percent: float (0-100, % of supply)
                - gini_coefficient: float (0-1)
                - transaction_count: int
                - avg_daily_volume: float
                - known_exploits: int
                - security_audits: int
                - team_known: bool
        """
        scores = {}
        factors = []
        
        # 1. Age Score (15% weight)
        age_days = protocol_data.get("age_days", 0)
        age_score = self._score_age(age_days)
        scores["age"] = age_score
        if age_score < 40:
            factors.append(f"Very new protocol (only {age_days} days old)")
        
        # 2. Holder Concentration Score (25% weight)
        top_10 = protocol_data.get("top_10_percent", 50)
        gini = protocol_data.get("gini_coefficient", 0.5)
        concentration_score = self._score_concentration(top_10, gini)
        scores["concentration"] = concentration_score
        if concentration_score > 70:
            factors.append(f"High holder concentration ({top_10:.1f}% in top 10 holders)")
        
        # 3. TVL Score (10% weight)
        tvl = protocol_data.get("tvl_usd", 1_000_000)
        tvl_score = self._score_tvl(tvl)
        scores["tvl"] = tvl_score
        if tvl_score > 60:
            factors.append(f"Low TVL (${tvl:,.0f}) - may not sustain operations")
        
        # 4. Transaction Activity Score (15% weight)
        tx_count = protocol_data.get("transaction_count", 100)
        avg_daily = protocol_data.get("avg_daily_volume", 3)
        activity_score = self._score_activity(tx_count, avg_daily)
        scores["activity"] = activity_score
        if activity_score > 60:
            factors.append(f"Low transaction activity ({avg_daily:.1f} tx/day)")
        
        # 5. Security Score (20% weight)
        exploits = protocol_data.get("known_exploits", 0)
        audits = protocol_data.get("security_audits", 0)
        security_score = self._score_security(exploits, audits)
        scores["security"] = security_score
        if exploits > 0:
            factors.append(f"Known exploits: {exploits}")
        if audits == 0:
            factors.append("No security audits found")
        
        # 6. Team Score (15% weight)
        team_known = protocol_data.get("team_known", False)
        team_score = self._score_team(team_known)
        scores["team"] = team_score
        if not team_known:
            factors.append("Team identity unknown/anonymous")
        
        # Calculate weighted overall score
        overall = sum(
            scores[key] * self.weights[key]
            for key in scores
        )
        
        risk_level = self._risk_level(overall)
        explanation = self._generate_explanation(overall, factors, protocol_data)
        
        return RiskScore(
            overall_score=int(round(overall)),
            risk_level=risk_level,
            breakdown=scores,
            factors=factors,
            explanation=explanation
        )
    
    def _score_age(self, days: int) -> int:
        """
        Newer protocols are riskier.
        <30 days: 90 points
        30-90 days: 70 points
        90-180 days: 40 points
        >180 days: 10 points
        >2 years: 5 points
        """
        if days < 30:
            return 90
        elif days < 90:
            return 70
        elif days < 180:
            return 40
        elif days < 730:  # 2 years
            return 10
        else:
            return 5
    
    def _score_concentration(self, top_10_percent: float, gini: float) -> int:
        """
        Higher concentration = higher risk.
        Weighted average of both metrics.
        """
        # top_10_percent: 0-100
        # gini: 0-1
        # Convert to 0-100 scale
        gini_score = gini * 100
        
        # Average them
        combined = (top_10_percent + gini_score) / 2
        
        # Map to risk: high concentration (>60%) = high risk (>70 points)
        # Low concentration (<20%) = low risk (<20 points)
        return min(100, int(combined * 1.2))
    
    def _score_tvl(self, tvl_usd: float) -> int:
        """
        Lower TVL = higher risk.
        <$100k: 85 points
        <$1M: 65 points
        <$10M: 45 points
        <$100M: 25 points
        >$100M: 5 points
        """
        if tvl_usd < 100_000:
            return 85
        elif tvl_usd < 1_000_000:
            return 65
        elif tvl_usd < 10_000_000:
            return 45
        elif tvl_usd < 100_000_000:
            return 25
        else:
            return 5
    
    def _score_activity(self, tx_count: int, avg_daily: float) -> int:
        """
        Lower activity = higher risk.
        <10 tx/day: 80 points
        <50 tx/day: 60 points
        <100 tx/day: 40 points
        <500 tx/day: 20 points
        >500 tx/day: 5 points
        """
        if avg_daily < 10:
            return 80
        elif avg_daily < 50:
            return 60
        elif avg_daily < 100:
            return 40
        elif avg_daily < 500:
            return 20
        else:
            return 5
    
    def _score_security(self, exploits: int, audits: int) -> int:
        """
        Exploits and lack of audits = higher risk.
        """
        exploit_penalty = min(50, exploits * 25)
        audit_bonus = min(30, audits * 15)
        
        base_score = 70 - audit_bonus + exploit_penalty
        return min(100, max(0, base_score))
    
    def _score_team(self, team_known: bool) -> int:
        """
        Unknown team = higher risk.
        """
        return 20 if team_known else 70
    
    def _risk_level(self, score: float) -> str:
        """Convert score to risk level."""
        if score < 20:
            return "Low"
        elif score < 50:
            return "Medium"
        elif score < 75:
            return "High"
        else:
            return "Critical"
    
    def _generate_explanation(
        self,
        overall: float,
        factors: List[str],
        protocol_data: Dict[str, Any]
    ) -> str:
        """Generate human-readable explanation."""
        address = protocol_data.get("address", "unknown")
        
        lines = [
            f"Protocol: {address}",
            f"\nRisk Assessment: This protocol scores {int(overall)}/100 ({self._risk_level(overall)} Risk)",
        ]
        
        if factors:
            lines.append("\nKey Risk Factors:")
            for i, factor in enumerate(factors[:5], 1):
                lines.append(f"  {i}. {factor}")
        
        # Add advice
        if overall < 30:
            lines.append("\n✅ This is a relatively low-risk protocol. Good for conservative investors.")
        elif overall < 60:
            lines.append("\n⚠️  This protocol has moderate risks. Do your own due diligence.")
        elif overall < 80:
            lines.append("\n🚨 This protocol has significant risks. Only invest what you can afford to lose.")
        else:
            lines.append("\n⛔ This is a high-risk protocol. Exercise extreme caution.")
        
        return "\n".join(lines)
