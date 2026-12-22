class RiskScorer:
    def __init__(self):
        self.thresholds = {
            "low": 0,
            "medium": 30,
            "high": 60,
            "critical": 90
        }

    def compute(self, baseline_result: dict, policy_result: dict) -> dict:
        baseline_score = 0
        if baseline_result.get("anomaly_detected"):
            # Count how many signals fired
            fired = sum(1 for s in baseline_result.get("signals", {}).values() if s.get("anomaly", False))
            baseline_score = min(fired * 25, 50)
        
        policy_score = policy_result.get("risk_score", 0)
        total = baseline_score + policy_score
        
        if total >= self.thresholds["critical"]:
            tier = "CRITICAL"
        elif total >= self.thresholds["high"]:
            tier = "HIGH"
        elif total >= self.thresholds["medium"]:
            tier = "MEDIUM"
        else:
            tier = "LOW"
        
        return {
            "baseline_score": baseline_score,
            "policy_score": policy_score,
            "total_risk_score": total,
            "risk_tier": tier
        }