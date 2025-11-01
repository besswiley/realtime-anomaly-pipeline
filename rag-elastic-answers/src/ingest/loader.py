from pathlib import Path
import pandas as pd

def load_markdown_dir(path: str):
    rows = []
    for p in Path(path).rglob("*.md"):
        rows.append({"path": str(p), "text": p.read_text(encoding="utf-8")})
    return pd.DataFrame(rows)
