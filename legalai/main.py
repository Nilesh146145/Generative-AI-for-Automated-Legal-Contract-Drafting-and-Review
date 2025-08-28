from datetime import date
from pathlib import Path
from utils.loaders import render_template

def generate_nda(params: dict) -> Path:
    text = render_template("nda_en.j2", params)
    out = Path("outputs") / f"NDA_{params['disclosing_party']}_{date.today()}.txt"
    out.write_text(text, encoding="utf-8")
    return out

if __name__ == "__main__":
    params = {
        "disclosing_party": "Alpha Corp",
        "receiving_party": "Beta Ltd",
        "effective_date": str(date.today()),
        "confidential_definition": "all non-public business, technical, and financial info",
        "purpose": "discussions regarding a potential services engagement",
        "confidentiality_term_years": 3,
        "permitted_disclosures": "to employees/advisors under similar obligations, as required by law",
        "governing_law": "California, USA",
        "remedies_text": "breach may cause irreparable harm; injunctive relief available",
        "entire_agreement_text": "this NDA is the entire agreement and may be amended only in writing",
    }
    path = generate_nda(params)
    print(f"Generated: {path}")
from utils.loaders import load_text
from utils.rules_engine import load_rules, check_text

def review_contract(path: str):
    text = load_text(path)
    rules, weights = load_rules()
    risk, findings = check_text(text, rules, weights)
    print(f"\nRisk Score: {risk}% (higher = riskier)")
    for f in findings:
        print(f"- [{f['severity']}] {f['issue']} — Why: {f['why']}")
        for n in f["notes"]:
            print(f"    • {n}")

# quick smoke test:
if __name__ == "__main__":
    # generate, then review the generated file
    from datetime import date
    from utils.loaders import render_template
    out_text = render_template("nda_en.j2", {
        "disclosing_party": "Alpha Corp",
        "receiving_party": "Beta Ltd",
        "effective_date": str(date.today()),
        "confidential_definition": "all non-public business, technical, and financial info",
        "purpose": "discussions regarding a potential services engagement",
        "confidentiality_term_years": 3,
        "permitted_disclosures": "to employees/advisors under similar obligations, as required by law",
        "governing_law": "California, USA",
        "remedies_text": "breach may cause irreparable harm; injunctive relief available",
        "entire_agreement_text": "this NDA is the entire agreement and may be amended only in writing",
    })
    path = Path("outputs") / "NDA_test.txt"
    path.write_text(out_text, encoding="utf-8")
    print(f"Generated: {path}")
    review_contract(str(path))
from utils.audit import log
# after generate:
log("demo_user","generate_nda", params)
# after review:
log("demo_user","review_contract", {"path": str(path), "risk": risk, "findings": [f["rule_id"] for f in findings]})


from difflib import HtmlDiff
def save_versioned(text: str, name: str):
    from datetime import datetime
    p = Path("outputs") / f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    p.write_text(text, encoding="utf-8")
    return p

def html_diff(old_path: str, new_path: str) -> Path:
    a = Path(old_path).read_text(encoding="utf-8").splitlines()
    b = Path(new_path).read_text(encoding="utf-8").splitlines()
    html = HtmlDiff().make_file(a, b, old_path, new_path)
    out = Path("outputs") / "redline.html"
    out.write_text(html, encoding="utf-8")
    return out

