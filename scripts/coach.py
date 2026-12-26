"""Offline task lookup and text limits. Drafts stay on this device."""
import argparse
import json
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[1] / "dataset/workflows.json").read_text(encoding="utf-8"))
modes = data["modes"]
sources = {r["id"]: r for r in data["sources"]}


def lookup(key):
    return next((r for r in modes if key in (str(r["id"]), r["command"])), None)


def read(path):
    # Ignore a single editor-added terminal newline. Keep internal spaces.
    return Path(path).read_text(encoding="utf-8-sig").removesuffix("\n")


def fits(body, words=None, chars=None):
    return bool(body.strip()) and (words is None or len(body.split()) <= words) and (
        chars is None or len(body) <= chars)


def ucas(parts):
    issues = [f"Answer {i} is blank or below 350 characters"
              for i, s in enumerate(parts, 1) if not s.strip() or len(s) < 350]
    if sum(map(len, parts)) > 4000:
        issues.append("Combined length exceeds 4000 characters")
    return issues


def check():
    assert [r["id"] for r in modes] == list(range(1, 44))
    assert len(sources) == len({r["url"] for r in sources.values()}) == 34
    assert len({r["group"] for r in modes}) == 7
    for r in modes:
        assert lookup(str(r["id"])) == lookup(r["command"]) == r
        assert all(r[k] for k in ("name", "action", "example", "test"))
        assert sources[r["source"]]["url"].startswith("https://")
    assert lookup("unknown") is None
    assert fits("a b", 2, 3) and not fits("a b", 1) and not fits("a b", chars=2)
    assert not fits("  ")
    assert not ucas(["a"*350, "b"*350, "c"*3300])
    assert len(ucas(["a"*349, "b"*350, "c"*3300])) == 1
    assert len(ucas(["a"*350, "b"*350, "c"*3301])) == 1
    print("43 task lookups, 34 source records and length checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true")
    group.add_argument("--ucas", nargs=3, metavar="FILE")
    group.add_argument("--file")
    parser.add_argument("task", nargs="?")
    parser.add_argument("--words", type=int)
    parser.add_argument("--chars", type=int)
    a = parser.parse_args()
    if a.task and (a.file or a.ucas or a.check):
        parser.error("Choose a task or a file operation")
    if any(x is not None and (x < 1 or not a.file) for x in (a.words, a.chars)):
        parser.error("Limits require --file and positive integers")
    if a.check:
        check()
    elif a.ucas:
        parts = [read(f) for f in a.ucas]
        print("Characters including spaces:", *map(len, parts), "Total:", sum(map(len, parts)))
        issues = ucas(parts)
        print("\n".join(issues) or "Within length limits")
        return int(bool(issues))
    elif a.file:
        body = read(a.file)
        print(len(body.split()), "words,", len(body), "characters including spaces")
        if not fits(body, a.words, a.chars):
            print("Empty or over limit")
            return 1
    elif a.task in (None, "menu", "1"):
        for r in modes:
            print(r["group"], r["id"], r["command"], "-", r["name"])
    else:
        r = lookup(a.task.lower())
        if not r:
            parser.error("Unknown task. Try menu")
        print(r["name"], r["action"], r["example"], r["test"], sources[r["source"]]["url"], sep="\n")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, UnicodeError) as error:
        raise SystemExit(str(error))
