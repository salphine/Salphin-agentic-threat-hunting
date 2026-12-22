import json
from datetime import datetime
from typing import Dict

class AuditLogger:
    def __init__(self, log_file: str = "audit_events.jsonl"):
        self.log_file = log_file

    def log(self, event: Dict):
        event["timestamp"] = datetime.utcnow().isoformat() + "Z"
        with open(self.log_file, "a") as f:
            f.write(json.dumps(event) + "\n")
        return event