"""Best-effort n8n exporter. Manual review is ALWAYS required."""
import argparse
import json
import re
from pathlib import Path

DROP = {"credentials", "pinData", "staticData", "webhookId", "clientSecret",
        "apiKey", "accessToken", "refreshToken", "authorization"}
SECRET = [
    re.compile(r"(?<!\d)\d{12}(?!\d)"),
    re.compile(r"DOC-20\d{6}"),
    re.compile(r"(?i)bearer\s+\S+"),
    re.compile(r"(?i)(?:password|api[_-]?key|secret)\s*[:=]"),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
]

def clean(value):
    if isinstance(value, list):
        return [clean(item) for item in value]
    if isinstance(value, dict):
        return {key: clean(item) for key, item in value.items() if key not in DROP}
    return value

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_json")
    ap.add_argument("output_json")
    args = ap.parse_args()
    obj = json.loads(Path(args.input_json).read_text(encoding="utf-8-sig"))
    if not isinstance(obj, dict) or not isinstance(obj.get("nodes"), list):
        raise SystemExit("Not a recognized n8n workflow")
    obj = clean(obj)
    for node in obj["nodes"]:
        params = node.get("parameters", {})
        for key in ("folderId", "driveId", "fileId"):
            if key in params:
                params[key] = "REPLACE_IN_TEST_ENVIRONMENT"
    content = json.dumps(obj, indent=2, ensure_ascii=False)
    if any(pattern.search(content) for pattern in SECRET):
        raise SystemExit("Potential sensitive literals remain; no output written.")
    Path(args.output_json).write_text(content + "\n", encoding="utf-8")
    print("Candidate sanitized file created. Manual review still required.")

if __name__ == "__main__":
    main()
