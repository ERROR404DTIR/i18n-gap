#!/usr/bin/env python3
"""Compare nested JSON locale catalogs for missing and extra keys."""
import argparse, json
from pathlib import Path

def flatten(value, prefix=""):
    out = {}
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            out.update(flatten(child, path))
    else:
        out[prefix] = value
    return out

def compare(base, other):
    a, b = set(flatten(base)), set(flatten(other))
    return {"missing": sorted(a-b), "extra": sorted(b-a)}

def self_test():
    base={"nav":{"home":"Home","about":"About"},"ok":"OK"}
    target={"nav":{"home":"Accueil"},"ok":"OK","new":"Nouveau"}
    result=compare(base,target)
    assert result["missing"] == ["nav.about"]
    assert result["extra"] == ["new"]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("base", help="reference locale JSON")
    ap.add_argument("locales", nargs="*", help="locale JSON files to compare")
    ap.add_argument("--json", dest="output", help="write report as JSON")
    ap.add_argument("--self-test", action="store_true")
    args=ap.parse_args()
    if args.self_test:
        self_test(); print("i18n-gap self-test: PASS"); return
    try:
        base=json.loads(Path(args.base).read_text(encoding="utf-8"))
        report={}
        for filename in args.locales:
            target=json.loads(Path(filename).read_text(encoding="utf-8"))
            report[filename]=compare(base,target)
        payload={"reference":args.base,"locales":report}
        rendered=json.dumps(payload,ensure_ascii=False,indent=2)
        if args.output: Path(args.output).write_text(rendered+"\n",encoding="utf-8")
        else: print(rendered)
        if any(v["missing"] or v["extra"] for v in report.values()): raise SystemExit(1)
    except (OSError,ValueError,json.JSONDecodeError) as exc: ap.error(str(exc))

if __name__=="__main__": main()
