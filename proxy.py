from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from src.baseline_engine import BehavioralBaseline
from src.policy_engine import PolicyEngine
from src.risk_scorer import RiskScorer
from src.audit_logger import AuditLogger
from src.mitre_mapper import map_technique

app = FastAPI(title="Agentic AI Threat Hunting Proxy")

baseline = BehavioralBaseline()
policy = PolicyEngine("policy.yaml")
risk = RiskScorer()
audit = AuditLogger()

class ToolCall(BaseModel):
    agent_id: str
    tool_name: str
    arguments: dict
    token_count: int = 0

@app.post("/invoke")
def invoke_tool(call: ToolCall):
    # 1. Baseline analysis
    baseline_result = baseline.analyze(call.agent_id, call.token_count, call.tool_name, len(str(call.arguments)))
    
    # 2. Policy evaluation
    policy_result = policy.evaluate(call.tool_name, call.arguments, call.agent_id)
    
    # 3. Risk scoring
    risk_result = risk.compute(baseline_result, policy_result)
    
    # 4. Decision enforcement
    decision = policy_result["decision"]
    if risk_result["risk_tier"] in ["HIGH", "CRITICAL"]:
        decision = "BLOCK"
    
    # 5. MITRE ATLAS mapping
    atlas = map_technique(policy_result.get("mitre_atlas") or "AML.T0053")
    
    # 6. Audit log
    audit_event = {
        "agent_id": call.agent_id,
        "tool_name": call.tool_name,
        "decision": decision,
        "risk_tier": risk_result["risk_tier"],
        "total_risk_score": risk_result["total_risk_score"],
        "baseline_signals": baseline_result.get("signals", {}),
        "policy_reason": policy_result.get("reason"),
        "mitre_atlas": atlas,
    }
    audit.log(audit_event)
    
    # 7. Enforce
    if decision == "BLOCK":
        raise HTTPException(status_code=403, detail=audit_event)
    elif decision == "APPROVE":
        return {"status": "PENDING_APPROVAL", "audit_event": audit_event}
    
    # 8. Record baseline for allowed calls
    baseline.record(call.agent_id, call.token_count, call.tool_name, len(str(call.arguments)), datetime.utcnow().timestamp())
    return {"status": "ALLOWED", "audit_event": audit_event}

@app.get("/dashboard")
def dashboard():
    return {
        "active_agents": list(baseline.token_history.keys()),
        "audit_log_file": audit.log_file,
        "policy_rules": len(policy.policy.get("allowed_tools", []))
    }