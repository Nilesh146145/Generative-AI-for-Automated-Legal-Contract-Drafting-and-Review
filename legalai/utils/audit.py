import sqlite3, hashlib, json, time
from pathlib import Path
DB = Path("outputs") / "audit.db"

def _init():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS audit (
        id INTEGER PRIMARY KEY,
        ts REAL,
        actor TEXT,
        action TEXT,
        input_hash TEXT,
        metadata TEXT
    )""")
    conn.commit(); conn.close()
_init()

def log(actor: str, action: str, payload: dict):
    inp = json.dumps(payload, sort_keys=True).encode()
    h = hashlib.sha256(inp).hexdigest()
    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO audit (ts, actor, action, input_hash, metadata) VALUES (?,?,?,?,?)",
                 (time.time(), actor, action, h, json.dumps(payload)))
    conn.commit(); conn.close()
