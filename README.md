# LegalAI Prototype – Automated Contract Drafting & Review

This is a prototype system built for the **Generative AI for Automated Legal Contract Drafting and Review** assessment.  
It demonstrates how AI + rule-based systems can generate legal contracts, review them for risks, explain findings, and maintain audit trails.

---

## 🚀 Features Implemented

- **Contract Generation**
  - Fill dynamic templates (e.g., NDA) using structured inputs.
  - Output in `.txt` (can extend to DOCX/PDF).
  
- **Risk Review & Explainability**
  - YAML-based rule engine (regex + patterns).
  - Flags missing/forbidden clauses.
  - Provides **explanations ("why")** for each risk.

- **Audit Trail**
  - SQLite database logs all actions.
  - Tracks who did what + when + hash of inputs.

- **Version Control & Redlines**
  - Saves timestamped drafts in `outputs/`.
  - Simple **HTML redline** (using Python’s `difflib.HtmlDiff`).

- **API (FastAPI)**
  - `/generate/nda` → generate NDA contract from JSON.
  - `/review` → upload a contract and get risk score + findings.

---

## 🗂️ Project Structure
legalai/
│ api.py # FastAPI endpoints
│ main.py # CLI generation + review
│ README.md # Documentation
│
├─ utils/ # Helper modules
│ ├─ init.py
│ ├─ loaders.py
│ ├─ rules_engine.py
│ └─ audit.py
│
├─ templates/ # Contract templates
│ └─ nda_en.j2
│
├─ rules/ # Risk rule definitions
│ └─ nda_rules.yaml
│
├─ outputs/ # Generated contracts + audit logs
│ ├─ audit.db
│ ├─ NDA_*.txt
│ └─ redline.html


---

## ⚙️ Installation

### 1. Create environment
```bash
conda create -n legalai python=3.11 -y
conda activate legalai

2. Install dependencies
pip install fastapi uvicorn python-multipart jinja2 pydantic rich pyyaml regex python-docx pypdf

▶️ Running
Option A: CLI

Generate + review from terminal:

python main.py


Outputs go to the outputs/ folder.
Risk score + explanations are printed in the console.

Option B: API

Start server:

uvicorn api:app --reload


Open docs in browser:
👉 http://127.0.0.1:8000/docs

/generate/nda → fill JSON fields, get NDA contract.

/review → upload a contract .txt file, see risks.

📌 Next Steps (if expanded to full system)

Fine-tune LLM on 10M+ legal docs for clause drafting.

Add multi-jurisdiction compliance checks (GDPR, HIPAA, etc).

Implement explainable AI dashboard.

Scale to 100K+ contracts/month with distributed architecture.

Integrate blockchain for contract immutability.

👤 Author

Nilesh Singh

Contact: [nileshs1595@gmail.com / https://github.com/Nilesh146145]
