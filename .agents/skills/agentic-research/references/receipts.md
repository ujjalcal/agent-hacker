# Run receipts

Read at the start of every run. A receipt is the proof that a run
searched what it should (spec #72). `check.py` enforces it for rows
filed and articles dated from 2026-12-20 10:00 ET.

## Start
`python3 scripts/receipts.py new scheduled` (or `steered --topic "<the
maintainer's link or topic>"`, or `weekly`) writes
`runs/<YYYY-MM-DD-HHMM>.json` (ET) with every lane that is due.

## Fill, lane by lane, as you search
```json
{"id": "org-anthropic",
 "checked": ["https://www.anthropic.com/engineering", "https://www.anthropic.com/news"],
 "newest": {"title": "<newest post on those pages>", "url": "<its URL>", "date": "YYYY-MM-DD"},
 "candidates": [
   {"url": "<item URL>", "decision": "filed"},
   {"url": "<item URL>", "decision": "rejected", "reason": "marketing-only"}]}
```
- `checked`: the pages you actually opened. `data/lanes.json` sources
  are a starting point; replace them with the real listing pages.
- `newest`: the newest item on the source, whether or not you filed it.
  "Nothing new" is shown by `newest` being already filed or old. This is
  the proof: anyone can open the page and see whether it matches.
- A page you could not open: `{"id": "...", "unreachable": "<reason>"}`.
  Never invent a newest item.
- Angle lanes (`angle-*`, `industry`): `checked` holds the searches or
  pages used; `newest` is the newest relevant item found. For
  `industry`, name the industry in `checked` or a candidate reason.
- `candidates`: everything considered, with `filed`, `duplicate`,
  `rejected` or `skipped`; rejected and skipped need a reason.

## Finish, before publishing
- `filed`: every catalog URL this run added. Each row needs exactly one
  receipt.
- `articles`: every synthesis slug this run wrote.
- Steered runs need `topic`; their lanes are optional and free-named.
- Weekly runs have no lanes and no filed items: consolidation only.

## Checks
- `check.py`: every due lane present (scheduled), each lane has
  `newest` or `unreachable`, filed URLs are in the catalog, every new
  row and article appears in a receipt, weekly has no search.
- `python3 scripts/receipts.py coverage`: when each lane was last
  covered; gaps first.
- `python3 scripts/receipts.py spotcheck`: opens 3 random lanes'
  pages (seeded by the run) and checks the newest item is there. The
  reviewer runs it; a miss means the lane was not really searched.

Receipts are public in the repo but never published on the site. They
carry no private research: topics name what was searched, never the
maintainer's own work.
