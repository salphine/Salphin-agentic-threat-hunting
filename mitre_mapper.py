from typing import Dict
MITRE_ATLAS = {
    "AML.T0051": "LLM Prompt Injection",
    "AML.T0053": "AI Agent Tool Invocation",
    "AML.T0054": "LLM Jailbreak",
    "AML.T0048": "AI Service Exfiltration",
    "AML.T0029": "Denial of AI Service",
    "AML.T0020": "Poison Training Data",
    "AML.T0057": "LLM Data Leakage"
}

NIST_CSF = {
    "AML.T0051": "PR.DS-01",
    "AML.T0053": "PR.AC-04",
    "AML.T0054": "DE.CM-06",
    "AML.T0048": "DE.CM-01",
    "AML.T0029": "PR.DS-04",
    "AML.T0020": "PR.DS-03",
    "AML.T0057": "PR.DS-02"
}

def map_technique(technique_id: str) -> Dict:
    return {
        "mitre_atlas": technique_id,
        "technique_name": MITRE_ATLAS.get(technique_id, "Unknown"),
        "nist_csf_control": NIST_CSF.get(technique_id, "Unknown")
    }