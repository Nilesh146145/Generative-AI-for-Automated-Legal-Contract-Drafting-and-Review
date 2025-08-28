from pathlib import Path
from jinja2 import Environment, FileSystemLoader

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

def render_template(name: str, data: dict) -> str:
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))
    tpl = env.get_template(name)
    return tpl.render(**data)
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from docx import Document
from pypdf import PdfReader

# ... render_template as above ...

def load_text(path: str) -> str:
    p = Path(path)
    if p.suffix.lower() == ".docx":
        doc = Document(p)
        return "\n".join(p.text for p in doc.paragraphs)
    if p.suffix.lower() == ".pdf":
        reader = PdfReader(str(p))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return p.read_text(encoding="utf-8")
