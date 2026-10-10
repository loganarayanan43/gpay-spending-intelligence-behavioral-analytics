"""Fail-closed basic screening for accidental nonsynthetic data in a repository.

Not a guarantee of privacy. Review all files and Git history manually.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
BAD_FILENAMES = {".env", "credentials.json", "secrets.json"}
IGNORE = {".git", "__pycache__", "output", ".venv", "venv"}
TEXT_EXTS = {".md", ".csv", ".json", ".py", ".yml", ".yaml", ".sql", ".txt"}
FILE_NAME_RE = re.compile(r"DOC-20\d{6}[-_A-Za-z0-9.]*")
UPI_RE = re.compile(r"(?<!\d)\d{12}(?!\d)")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ISSUES = []

for path in ROOT.rglob("*"):
    if not path.is_file() or any(part in IGNORE for part in path.relative_to(ROOT).parts):
        continue
    rel = path.relative_to(ROOT).as_posix()
    if path.name in BAD_FILENAMES or path.suffix.lower() in {".pbix", ".dump", ".backup", ".pem", ".pfx", ".key"}:
        ISSUES.append(rel + ": restricted file name/type")
    if path.suffix.lower() not in TEXT_EXTS or rel == "scripts/privacy_audit.py":
        continue
    contents = path.read_text(encoding="utf-8-sig", errors="replace")
    if FILE_NAME_RE.search(contents):
        ISSUES.append(rel + ": private-style source filename")
    if EMAIL_RE.search(contents):
        ISSUES.append(rel + ": possible personal email")
    if rel.startswith("data/"):
        if any(not m.group().startswith("990000") for m in UPI_RE.finditer(contents)):
            ISSUES.append(rel + ": non-synthetic UPI ID")
for issue in ISSUES:
    print("REVIEW:", issue)
sys.exit(1 if ISSUES else 0)
