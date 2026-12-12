import json
from pathlib import Path

def analyze(case):
    return [r["id"] for r in case["records"] if r["value"] >= case["threshold"]]

if __name__ == "__main__":
    cases = json.loads(Path(__file__).with_name("cases.json").read_text())
    for case in cases:
        print(case["id"], ",".join(analyze(case)))
