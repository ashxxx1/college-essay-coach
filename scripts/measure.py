"""Measure a local UTF-8 draft. No network or third-party dependencies."""
import csv, re, sys
from pathlib import Path
from statistics import median

BASE = Path(__file__).resolve().parents[1]
GROUPS = {
    "self": "i me my mine myself",
    "collective": "we our ours us ourselves",
    "time": "then after before when later until now once finally during",
    "contrast": "but yet however although instead despite though",
    "reason": "because so therefore since thus why",
    "choice": "chose choose decided decide started start stopped stop tried try refused refuse",
    "reflection": "learned learnt realized realised understood wondered noticed recognized discovered thought believe felt",
    "uncertainty": "perhaps maybe might unsure uncertain doubt probably possibly",
    "future": "will hope plan intend want aim aspire",
    "sensory": "heard saw felt smelled watched tasted listened touched looked",
    "interaction": "asked said told replied explained shared taught helped listened spoke",
}
def measure(text):
    words = re.findall(r"[a-z]+(?:'[a-z]+)*|\d+(?:[.,]\d+)*", text.lower().replace("’", "'"))
    # Split common contractions for pronoun and future counts.
    stems = [w.split("'")[0] for w in words]
    return {"tokens": len(words), "questions": text.count("?"),
            **{k: sum(t in group.split() for t in stems) for k, group in GROUPS.items()}}

def main():
    with (BASE / "references/observations.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    if len(sys.argv) == 2 and sys.argv[1] == "--check":
        assert len(rows) == len({r["id"] for r in rows}) == len({r["source"] for r in rows}) == 100
        assert len({r["school"] for r in rows}) == 8
        assert all(int(r["tokens"]) >= 80 and r["url"].startswith("https://") for r in rows)
        assert all(int(r[k]) >= 0 for r in rows for k in measure(""))
        assert measure("I tried. We chose. Why?")["choice"] == 2
        print("100 records, 8 schools, 1300 numeric observations. Checks passed.")
        return
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/measure.py draft.txt OR --check")
    scores = measure(Path(sys.argv[1]).read_text(encoding="utf8"))
    if not scores["tokens"]:
        sys.exit("No tokens found. Supply a plain-text English draft.")
    short = scores["tokens"] <= 300
    peers = [r for r in rows if (int(r["tokens"]) <= 300) == short]
    print(f"Draft tokens: {scores['tokens']}. Comparison group: {len(peers)}. Counts per 100 tokens.")
    print("Indicator        Draft    Group median")
    for k in list(scores)[1:]:
        group = median(100 * int(r[k]) / int(r["tokens"]) for r in peers)
        print(f"{k:15} {100 * scores[k] / scores['tokens']:6.2f}    {group:6.2f}")
    print("Descriptive only. No targets or admissions prediction.")
if __name__ == "__main__":
    main()
