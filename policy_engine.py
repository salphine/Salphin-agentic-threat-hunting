import yaml
from typing import Dict

class PolicyEngine:
    def __init__(self, policy_path: str = "policy.yaml"):
        with open(policy_path, 'r') as f:
            self.policy = yaml.safe_load(f)

    def evaluate(self, tool_name: str, arguments: Dict, agent_id: str) -> Dict:
        risk_score = 0
        reasons = []
        
        # 1. Tool Allowlist
        if tool_name not in self.policy.get("allowed_tools", []):
            return {
                "decision": "BLOCK",
                "risk_score": 100,
                "reason": f"Tool '{tool_name}' is not in the allowlist",
                "mitre_atlas": "AML.T0053"
            }
        
        # 2. Blocked Patterns
        arg_str = str(arguments).lower()
        for pattern in self.policy.get("blocked_patterns", []):
            if pattern.lower() in arg_str:
                risk_score += 50
                reasons.append(f"Blocked pattern detected: {pattern}")
        
        # 3. High-Risk Tools
        if tool_name in self.policy.get("approval_required", []):
            risk_score += 30
            reasons.append(f"Tool '{tool_name}' requires human approval")
        
        # 4. Agent ID Validation
        if agent_id not in self.policy.get("trusted_agents", []):
            risk_score += 20
            reasons.append(f"Agent '{agent_id}' is not in the trusted list")
        
        # 5. Decision Logic
        if risk_score >= 70:
            return {"decision": "BLOCK", "risk_score": risk_score, "reason": "; ".join(reasons), "mitre_atlas": "AML.T0053"}
        elif risk_score >= 30:
            return {"decision": "APPROVE", "risk_score": risk_score, "reason": "; ".join(reasons), "mitre_atlas": "AML.T0053"}
        else:
            return {"decision": "ALLOW", "risk_score": risk_score, "reason": "Policy passed", "mitre_atlas": None}