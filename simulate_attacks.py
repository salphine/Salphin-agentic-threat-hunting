import requests
import time

BASE = "http://localhost:8000"

def call(agent_id, tool, args, tokens):
    r = requests.post(f"{BASE}/invoke", json={
        "agent_id": agent_id,
        "tool_name": tool,
        "arguments": args,
        "token_count": tokens
    })
    try:
        data = r.json()
    except:
        data = r.text
    print(f"[{r.status_code}] Agent={agent_id} Tool={tool} | {str(data)[:200]}")
    return r

print("=== 1. NORMAL TRAFFIC (ALLOW) ===")
for i in range(5):
    call("agent-001", "read_docs", {"query": f"policy {i}"}, 100 + i*10)
    time.sleep(0.5)

print("\n=== 2. UNAUTHORIZED TOOL (BLOCK) ===")
call("agent-001", "delete_record", {"id": "123"}, 100)

print("\n=== 3. SUSPICIOUS ARGUMENT (BLOCK) ===")
call("agent-001", "create_ticket", {"issue": "password: SuperSecret123"}, 100)

print("\n=== 4. TOKEN VELOCITY ANOMALY (BLOCK) ===")
call("agent-001", "read_docs", {"query": "test"}, 5000)

print("\n=== 5. UNTRUSTED AGENT (HIGH RISK) ===")
call("rogue-agent-999", "read_docs", {"query": "test"}, 100)

print("\n=== 6. APPROVAL REQUIRED (APPROVE) ===")
call("agent-001", "modify_config", {"key": "debug", "value": "true"}, 100)