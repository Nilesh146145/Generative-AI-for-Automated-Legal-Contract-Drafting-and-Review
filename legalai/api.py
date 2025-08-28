from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from utils.loaders import render_template
from utils.rules_engine import load_rules, check_text
from utils.audit import log

app = FastAPI(title="LegalAI Prototype")

# Request model for NDA
class NDAReq(BaseModel):
    disclosing_party: str
    receiving_party: str
    effective_date: str
    confidentiality_term_years: int
    confidential_definition: str
    purpose: str
    permitted_disclosures: str
    governing_law: str
    remedies_text: str
    entire_agreement_text: str

# Endpoint: Generate NDA
@app.post("/generate/nda")
def generate_nda_api(req: NDAReq):
    text = render_template("nda_en.j2", req.dict())
    log("api_user", "generate_nda", req.dict())
    return {"document": text}

# Endpoint: Review uploaded contract
@app.post("/review")
async def review_api(file: UploadFile = File(...)):
    content = (await file.read()).decode("utf-8", errors="ignore")
    rules, weights = load_rules()
    risk, findings = check_text(content, rules, weights)
    log("api_user", "review_contract", {"filename": file.filename, "risk": risk})
    return {"risk_percent": risk, "findings": findings}
