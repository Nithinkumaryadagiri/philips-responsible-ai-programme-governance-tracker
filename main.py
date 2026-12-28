from dataclasses import dataclass
from datetime import date
import json

@dataclass
class Control:
    name: str
    owner: str
    due: date
    evidence_attached: bool
    severity: int  # 1 low to 5 critical

    def validate(self):
        if not 1 <= self.severity <= 5:
            raise ValueError("severity must be 1 to 5")

def control_status(control, today):
    control.validate()
    if control.evidence_attached and today <= control.due:
        return "compliant"
    if not control.evidence_attached and today > control.due:
        return "overdue_missing_evidence"
    if today > control.due:
        return "overdue"
    return "evidence_pending"

def governance_risk_score(controls, today):
    """Severity weighted share of non compliant controls, 0 to 100."""
    if not controls:
        return 0.0
    total = sum(c.severity for c in controls)
    bad = sum(c.severity for c in controls if control_status(c, today) != "compliant")
    return round(100 * bad / total, 1)

def audit_pack(controls, today):
    return [{"control": c.name, "owner": c.owner,
             "status": control_status(c, today), "severity": c.severity}
            for c in sorted(controls, key=lambda c: -c.severity)]

if __name__ == "__main__":
    today = date(2027, 3, 1)
    demo = [Control("Bias evaluation review", "AI lead", date(2027, 2, 20), True, 5),
            Control("Data privacy assessment", "DPO office", date(2027, 2, 25), False, 5),
            Control("Model card publication", "Programme office", date(2027, 3, 15), False, 3)]
    print(json.dumps({"risk_score": governance_risk_score(demo, today),
                      "controls": audit_pack(demo, today)}, indent=2))
