"""Rebuild the course coaching splits from original practice material. Python 3.9+."""
from pathlib import Path
from collections import Counter
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset"

def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def build():
    sources, exercises = read("courses.csv"), read("practice.csv")
    assert len(sources) == len(exercises) == 90
    by_id = {r["id"]: r for r in exercises}
    assert len(by_id) == len({r["id"] for r in sources}) == 90
    assert len({r["passage"] for r in exercises}) == 90
    assert len({(r["url"], r["locator"]) for r in sources}) == 90
    assert len({(r["university"], r["subject"]) for r in sources}) == 90
    with (ROOT / "references/observations.csv").open(encoding="utf-8") as f:
        previous = {r["url"]: r["id"] for r in csv.DictReader(f) if "essay-library/" in r["url"]}
    splits = {"train": [], "eval": []}
    schools = {k: set() for k in splits}
    for row in sources:
        assert all(row[k].strip() for k in row if k != "prior_id")
        assert row["url"].startswith("https://")
        assert row["prior_id"] == previous.get(row["url"], "")
        group = row["split"]
        schools[group].add(row["university"])
        ex = by_id[row["id"]]
        assert ex["passage"].strip() and ex["feedback"].strip()
        context = "UK subject-focused personal statement" if row["region"] == "UK" else "US college essay"
        prompt = f"Review this fictional {context} excerpt. Subject context: {row['subject']}. Give one focused critique or question. Do not invent details.\n\n{ex['passage']}"
        splits[group].append({"messages": [
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": ex["feedback"]}]})
    assert not schools["train"] & schools["eval"]
    assert len(schools["train"] | schools["eval"]) == 36
    assert [len(splits[k]) for k in ("train","eval")] == [72,18]
    url_groups = {g: {r["url"] for r in sources if r["split"] == g} for g in splits}
    assert not url_groups["train"] & url_groups["eval"]
    assert all(r["region"] in {"US", "UK"} for r in sources)
    for group, records in splits.items():
        dest = DATA / (group + ".jsonl")
        dest.write_text("".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records), encoding="utf-8")
        assert [json.loads(line) for line in dest.read_text(encoding="utf-8").splitlines()] == records
    print("90 cases, 36 universities, 72 train, 18 eval.", dict(Counter(r["evidence"] for r in sources)))

if __name__ == "__main__":
    build()
