"""Look up coaching notes locally. No private draft input or network required."""
import argparse
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "dataset"

def records(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--school", default="")
    parser.add_argument("--subject", default="")
    parser.add_argument("--region", choices=["US", "UK"])
    parser.add_argument("--evidence", default="")
    parser.add_argument("--split", choices=["train","eval","all"], default="train")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--practice", action="store_true", help="Include fictional passage and feedback outside evaluation")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    def match(value, query):
        return all(term in value.casefold() for term in query.casefold().split())
    found = [r for r in records("courses.csv")
             if match(r["university"], args.school) and match(r["subject"], args.subject)
             and (not args.region or args.region == r["region"])
             and (not args.evidence or r["evidence"] == args.evidence)
             and args.split in ("all", r["split"])]
    if not found:
        print("No match. Try a broader field or use --split all outside evaluation.")
        return
    examples = {r["id"]: r for r in records("practice.csv")} if args.practice else {}
    print(f"{len(found)} matches. Showing {min(args.limit, len(found))}.")
    for r in found[:args.limit]:
        print("{id} | {university} | {subject} | {basis} | {evidence} | {split}".format(**r))
        print("{observation}\n{url} ({locator})".format(**r))
        if args.practice:
            print("Fictional example: {passage}\nCoach: {feedback}".format(**examples[r["id"]]))

if __name__ == "__main__":
    main()
