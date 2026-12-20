#!/usr/bin/env python3
"""Run receipts (spec #72): proof that a run searched what it should.

Every run writes runs/YYYY-MM-DD-HHMM.json. A scheduled run covers every
lane in data/lanes.json that is due, and for each lane names the newest
item it saw on the source. That newest item can be checked by anyone,
so a lane that was never searched cannot be faked.

Usage:
  python3 scripts/receipts.py new scheduled|steered|weekly [--agent H] [--topic T]
      writes a skeleton receipt for now, with every due lane listed
  python3 scripts/receipts.py coverage
      when each lane was last covered, and which are overdue
  python3 scripts/receipts.py spotcheck [runs/<file>.json]
      fetches 3 lanes' checked pages (seeded by the run) and reports
      whether each newest item appears there; needs network
check.py calls validate() on every run.
"""
import json
import random
import re
import sys
import urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
LANES = ROOT / "data/lanes.json"
# Rows filed and articles dated at or after this ET time need a receipt.
CUTOFF = "2026-12-20T10:00"
ET = ZoneInfo("America/New_York")  # catalog filed_date times are ET
KINDS = ("scheduled", "steered", "weekly")
DECISIONS = ("filed", "duplicate", "rejected", "skipped")
NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-\d{4}\.json$")
RUN_ID = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$")
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def lanes():
    return json.loads(LANES.read_text())["lanes"]


def load_runs():
    out = []
    for p in sorted(RUNS.glob("*.json")) if RUNS.exists() else []:
        try:
            out.append((p, json.loads(p.read_text())))
        except json.JSONDecodeError as e:
            out.append((p, {"_error": str(e)}))
    return out


def _t(run_id):
    return datetime.strptime(run_id, "%Y-%m-%dT%H:%M")


def due_lanes(at, runs, lane_defs):
    """Lanes a scheduled run at `at` must cover."""
    due = []
    for lane in lane_defs:
        n = lane.get("cadence_days", 0)
        if n == 0:
            due.append(lane["id"])
            continue
        since = at - timedelta(days=n)
        covered = any(
            r.get("kind") == "scheduled" and RUN_ID.match(r.get("run", ""))
            and since <= _t(r["run"]) < at
            and any(e.get("id") == lane["id"] for e in r.get("lanes", []))
            for _, r in runs)
        if not covered:
            due.append(lane["id"])
    return due


def validate(rows, synth_slugs, err):
    """Receipt rules. rows: catalog; synth_slugs: {slug: kind}."""
    lane_defs = lanes()
    lane_ids = {l["id"] for l in lane_defs}
    if len(lane_ids) != len(lane_defs):
        err("data/lanes.json: duplicate lane id")
    runs = load_runs()
    catalog_urls = {r["article_url"] for r in rows}
    filed_in_receipts = {}
    articles_in_receipts = set()
    for p, r in runs:
        name = p.name
        if "_error" in r:
            err(f"runs/{name}: not valid JSON: {r['_error']}")
            continue
        if not NAME.match(name):
            err(f"runs/{name}: name must be YYYY-MM-DD-HHMM.json")
        run = r.get("run", "")
        if not RUN_ID.match(run) or name != run.replace("T", "-").replace(":", "") + ".json":
            err(f"runs/{name}: run must be YYYY-MM-DDTHH:MM matching the file name")
            continue
        kind = r.get("kind")
        if kind not in KINDS:
            err(f"runs/{name}: kind must be one of {KINDS}")
        if not re.match(r"^[a-z0-9][a-z0-9-]*$", r.get("agent", "")):
            err(f"runs/{name}: agent handle missing or malformed")
        entries = r.get("lanes", [])
        seen = set()
        for e in entries:
            lid = e.get("id", "")
            if lid in seen:
                err(f"runs/{name}: lane {lid} listed twice")
            seen.add(lid)
            if kind != "steered" and lid not in lane_ids:
                err(f"runs/{name}: unknown lane {lid}")
            if e.get("unreachable"):
                continue
            if not e.get("checked"):
                err(f"runs/{name}: lane {lid} has no checked pages")
            nw = e.get("newest") or {}
            if not (nw.get("url", "").startswith("http") and nw.get("title")
                    and DAY.match(nw.get("date", ""))):
                err(f"runs/{name}: lane {lid} needs newest "
                    "{title, url, date} or unreachable: <reason>")
            for c in e.get("candidates", []):
                if c.get("decision") not in DECISIONS:
                    err(f"runs/{name}: lane {lid} candidate decision "
                        f"must be one of {DECISIONS}")
                if c.get("decision") in ("rejected", "skipped") \
                        and not c.get("reason"):
                    err(f"runs/{name}: lane {lid} rejected candidate needs a reason")
        if kind == "scheduled":
            missing = [l for l in due_lanes(_t(run), runs, lane_defs)
                       if l not in seen]
            if missing:
                err(f"runs/{name}: scheduled run missing due lanes: "
                    + ", ".join(missing[:8])
                    + (f" (+{len(missing) - 8})" if len(missing) > 8 else ""))
        if kind == "steered" and not r.get("topic"):
            err(f"runs/{name}: steered run needs topic")
        if run >= CUTOFF:  # spec #74: the receipt is the work log
            lane_filed = {c.get("url") for e in entries
                          for c in e.get("candidates", [])
                          if c.get("decision") == "filed"}
            top_filed = set(r.get("filed", []))
            for u in sorted(top_filed - lane_filed):
                err(f"runs/{name}: filed {u} is not a filed candidate "
                    "in any lane (spec #74)")
            for u in sorted(lane_filed - top_filed):
                err(f"runs/{name}: lane candidate {u} marked filed but "
                    "missing from filed (spec #74)")
            if kind == "steered" and not any(
                    e.get("checked") for e in entries):
                err(f"runs/{name}: steered run needs at least one lane "
                    "with checked pages (spec #74)")
            times = [row["filed_date"] for row in rows
                     if row["article_url"] in top_filed]
            for sl in r.get("articles", []):
                m = re.match(r"^(\d{4}-\d{2}-\d{2})-(\d{2})(\d{2})", sl)
                if m:
                    times.append(f"{m.group(1)}T{m.group(2)}:{m.group(3)}")
            if times and min(times) < run:
                err(f"runs/{name}: receipt started at {run}, after work "
                    f"dated {min(times)}; start it first (spec #74)")
        if kind == "weekly" and (entries or r.get("filed")):
            err(f"runs/{name}: weekly is consolidation only: "
                "no lanes, no filed items")
        for u in r.get("filed", []):
            if u not in catalog_urls:
                err(f"runs/{name}: filed URL not in catalog: {u}")
            if u in filed_in_receipts:
                err(f"runs/{name}: {u} also filed in {filed_in_receipts[u]}")
            filed_in_receipts[u] = name
        for s in r.get("articles", []):
            if s not in synth_slugs:
                err(f"runs/{name}: article {s} has no synthesis")
            articles_in_receipts.add(s)
    for row in rows:
        if row["filed_date"] >= CUTOFF \
                and row["article_url"] not in filed_in_receipts:
            err(f"row filed {row['filed_date']} has no run receipt: "
                f"{row['tab_title'][:50]} (spec #72)")
    for slug in synth_slugs:
        m = re.match(r"^(\d{4}-\d{2}-\d{2})-(\d{2})(\d{2})", slug)
        if m and f"{m.group(1)}T{m.group(2)}:{m.group(3)}" >= CUTOFF \
                and slug not in articles_in_receipts:
            err(f"synthesis {slug} has no run receipt (spec #72)")


def cmd_new(argv):
    kind = argv[0] if argv else ""
    if kind not in KINDS:
        sys.exit(f"kind must be one of {KINDS}")
    agent = argv[argv.index("--agent") + 1] if "--agent" in argv else "lattu"
    topic = argv[argv.index("--topic") + 1] if "--topic" in argv else ""
    now = datetime.now(ET).replace(tzinfo=None).strftime("%Y-%m-%dT%H:%M")
    rec = {"run": now, "kind": kind, "agent": agent}
    if kind == "steered":
        rec["topic"] = topic
    ids = due_lanes(_t(now), load_runs(), lanes()) if kind == "scheduled" else []
    defs = {l["id"]: l for l in lanes()}
    rec["lanes"] = [{"id": i, "checked": list(defs[i]["sources"]),
                     "newest": {"title": "", "url": "", "date": ""},
                     "candidates": []} for i in ids]
    rec["filed"] = []
    rec["articles"] = []
    RUNS.mkdir(exist_ok=True)
    path = RUNS / (now.replace("T", "-").replace(":", "") + ".json")
    path.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"{path.relative_to(ROOT)}: {len(ids)} lanes to cover")


def cmd_coverage():
    runs = [r for _, r in load_runs() if RUN_ID.match(r.get("run", ""))]
    now = datetime.now(ET).replace(tzinfo=None)
    for lane in lanes():
        last = max((r["run"] for r in runs
                    if any(e.get("id") == lane["id"] and not e.get("unreachable")
                           for e in r.get("lanes", []))), default="never")
        n = lane.get("cadence_days", 0)
        limit = timedelta(days=n) if n else timedelta(hours=6)
        late = last == "never" or now - _t(last) > limit
        print(f"{'GAP ' if late else 'ok  '} {lane['id']:32} last {last}")


def cmd_spotcheck(argv):
    runs = load_runs()
    if not runs:
        sys.exit("no receipts")
    path = Path(argv[0]) if argv else runs[-1][0]
    rec = json.loads(path.read_text())
    entries = [e for e in rec.get("lanes", []) if not e.get("unreachable")]
    random.seed(rec.get("run", ""))
    for e in random.sample(entries, min(3, len(entries))):
        nw = e.get("newest", {})
        for page in e.get("checked", [])[:3]:
            try:
                req = urllib.request.Request(
                    page, headers={"User-Agent": "agent-hacker-spotcheck"})
                html = urllib.request.urlopen(req, timeout=20).read().decode(
                    "utf-8", "ignore")
            except Exception as ex:
                print(f"?    {e['id']}: {page} unreachable ({ex})")
                continue
            tail = nw.get("url", "").rstrip("/").split("/")[-1]
            ok = tail and tail in html
            print(f"{'ok  ' if ok else 'MISS'} {e['id']}: newest "
                  f"{nw.get('url')} {'found' if ok else 'not found'} on {page}")
            break


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "new":
        cmd_new(sys.argv[2:])
    elif cmd == "coverage":
        cmd_coverage()
    elif cmd == "spotcheck":
        cmd_spotcheck(sys.argv[2:])
    else:
        sys.exit(__doc__)
