import re, yaml, math
from pathlib import Path

RULES_DIR = Path(__file__).resolve().parent.parent / "rules"

def load_rules(name="nda_rules.yaml"):
    data = yaml.safe_load((RULES_DIR / name).read_text(encoding="utf-8"))
    return data["rules"], data["weights"]

def check_text(text: str, rules, weights):
    findings = []
    total_possible = sum(weights[r["severity"]] for r in rules)
    score = total_possible

    for r in rules:
        ok = True
        notes = []

        for patt in r.get("must_contain_any", []):
            if not re.search(patt, text):
                ok = False; notes.append(f"Missing pattern: {patt}")

        for patt in r.get("forbid_patterns", []):
            if re.search(patt, text):
                ok = False; notes.append(f"Forbidden pattern found: {patt}")

        # optional simple symmetry test
        for pair in r.get("require_symmetry_keywords", []):
            present = [bool(re.search(k, text, re.IGNORECASE)) for k in pair]
            if sum(present) == 1:
                ok = False; notes.append(f"Only one of {pair} present")

        if not ok:
            score -= weights[r["severity"]]
            findings.append({
                "rule_id": r["id"],
                "severity": r["severity"],
                "issue": r["description"],
                "why": r["why"],
                "notes": notes
            })

    risk_percent = 100 * (1 - (score / max(1, total_possible)))
    return round(risk_percent, 1), findings

    
