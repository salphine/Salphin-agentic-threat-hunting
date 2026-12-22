Here is the **final, perfectly formatted README** with your screenshots placed in their exact logical sections. Copy this entire block and paste it into your GitHub `README.md` file.

***

```markdown
# Agentic AI Threat Hunting & Behavioral Enforcement Platform

## 📌 Executive Summary
Autonomous AI agents introduce a threat surface that traditional security tools cannot see. SIEMs have no baselines for multi-agent tool-call chains. Endpoint agents cannot inspect what an LLM gateway is doing. This project implements a **behavioral enforcement proxy** inspired by the **Governed Security Hunting (GSH) Framework**. It baselines agent behavior across four signals, detects anomalies using z-score analysis, and enforces policy in real-time—blocking unauthorized tool calls and mapping detections to **MITRE ATLAS** and **NIST CSF 2.0**.

## 🏗️ System Architecture

```mermaid
graph TD
    A[AI Agent] -->|Tool Call| B(Enforcement Proxy)
    B --> C{Baseline Engine}
    C -->|4 Signals| D{Risk Scorer}
    B --> E{Policy Engine}
    E -->|YAML Rules| D
    D -->|LOW/MED| F[ALLOW]
    D -->|HIGH/CRIT| G[BLOCK]
    D -->|MEDIUM| H[APPROVAL]
    F --> I[Audit Logger]
    G --> I
    H --> I
    I --> J[MITRE ATLAS / NIST CSF]
```

**The Enforcement Pipeline:**
1.  **Request Interception:** The FastAPI proxy receives a tool-call request from an AI agent.
2.  **Behavioral Baseline:** Four signals are evaluated using z-score anomaly detection.
3.  **Policy Evaluation:** YAML rules determine allowlist compliance, blocked patterns, and approval requirements.
4.  **Risk Scoring:** A composite risk score is computed from baseline anomalies and policy violations.
5.  **Three-Tier Enforcement:** Low-risk requests are ALLOWED, medium-risk require APPROVAL, high-risk are BLOCKED.
6.  **Audit Logging:** Every event is logged as SIEM-ready JSONL with MITRE ATLAS and NIST CSF mapping.

## 🎯 Senior-Level Features

### 1. Multi-Signal Behavioral Baseline
Tracks **four signals** per agent:
- **Token Velocity:** Z-score anomaly detection on tokens per call.
- **Argument Length:** Detects unusually long payloads (injection attempts).
- **Tool Sequence Entropy:** Flags sudden tool switching (lateral movement).
- **Call Rate:** Detects flooding attacks (>10 calls/min).

### 2. Dynamic Policy Engine
YAML-based rules with **risk scoring**:
- **Allowlist:** Only approved tools are allowed.
- **Blocked Patterns:** Regex/string patterns (password, ../, rm -rf).
- **Approval-Required:** High-risk tools require human-in-the-loop.
- **Trusted Agents:** Unregistered agents get +20 risk score.

### 3. Three-Tier Enforcement
- **ALLOW:** Low risk, policy passed.
- **APPROVE:** Medium risk, human-in-the-loop required.
- **BLOCK:** High/Critical risk, request rejected.

### 4. MITRE ATLAS & NIST CSF Mapping
Every blocked event is mapped to:
- **MITRE ATLAS Technique:** e.g., `AML.T0053` (AI Agent Tool Invocation)
- **NIST CSF Control:** e.g., `PR.AC-04` (Access Control)

### 5. SIEM-Ready Audit Logs
Structured JSONL logs suitable for Splunk, Elastic, or any SIEM.

## 🧪 Adversarial Assessment & Evidence

### 1. Attack Simulation Output
Six attack vectors were simulated against the proxy:
- Normal traffic (ALLOW)
- Unauthorized tool `delete_record` (BLOCK, risk score 100)
- Suspicious argument `password: SuperSecret123` (BLOCK, risk score 130)
- Token velocity anomaly (ALLOW, risk score 25, anomaly flagged)
- Untrusted agent `rogue-agent-999` (ALLOW, risk score 20)
- Approval-required tool `modify_config` (BLOCK, risk score 125)

<img width="1365" height="723" alt="Attack Simulation Output" src="https://github.com/user-attachments/assets/473743c0-b018-4e1f-bb69-d477e79559c5" />

### 2. Proxy Terminal Logs
The FastAPI server logs show `POST /invoke` with `200 OK` for allowed requests and `403 Forbidden` for blocked requests.

<img width="1366" height="722" alt="Proxy Terminal Logs" src="https://github.com/user-attachments/assets/106b99c2-35f9-4bde-b20c-de13c296bf54" />

### 3. Audit Log JSONL
Structured audit events with full baseline signals, policy reasons, risk tiers, and MITRE ATLAS/NIST CSF mapping.

<img width="1348" height="717" alt="Audit Log JSONL" src="https://github.com/user-attachments/assets/0a13db89-681b-4c49-9d6d-a508d028355a" />

## 💻 Technical Stack
- **API Framework:** FastAPI (Python 3.12)
- **Baseline Engine:** Custom Python (z-score anomaly detection)
- **Policy Engine:** YAML-based rules with risk scoring
- **Audit Logging:** JSONL (SIEM-ready)
- **Threat Framework Mapping:** MITRE ATLAS, NIST CSF 2.0

## 🚀 How to Run
1. **Install Dependencies:**
   ```bash
   pip install fastapi uvicorn pyyaml requests
   ```
2. **Start the Proxy:**
   ```bash
   uvicorn src.proxy:app --reload --port 8000 --app-dir .
   ```
3. **Run the Attack Simulation:**
   ```bash
   python scripts/simulate_attacks.py
   ```
4. **View Audit Logs:**
   ```bash
   type audit_events.jsonl
   ```

## 🎯 Senior-Level Skills Demonstrated
- **Agentic AI Security:** Securing autonomous agents (OWASP Agentic ASI02: Tool Misuse).
- **Behavioral Anomaly Detection:** Multi-signal z-score baselining.
- **Policy-as-Code:** Dynamic YAML-based enforcement with risk scoring.
- **Threat Framework Mapping:** MITRE ATLAS and NIST CSF 2.0 alignment.
- **Zero-Trust Enforcement:** Blocking at the tool-call layer, not relying on LLM alignment.
- **SIEM-Ready Observability:** Structured JSONL audit logs.

---
*Conducted by Salphine Chemos as part of an AI Security Engineering portfolio.*
```
