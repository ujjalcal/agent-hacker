# Site and build

Read only when changing the site or build. `check.py` enforces the data
rules; fix what it reports.

- Two pages (maintainer, 2026-12-16, superseding the Dec 14 one-page
  rule): `/` Analysis — synthesis reader + Recently filed strip (5
  titles each deep-linking `/news?sort=added#card-<hash>` to that
  exact News card, highlighted; only All news links the generic
  `/news?sort=added`), no full feed; `/news` News —
  the full filed library with type/company/date/sort filters. Nav
  `Analysis · News` on both, current page marked. No
  archive/category/company duplicate pages; repo-path URLs redirect
  home (`_redirects`), `/news` never redirects. Style blocks in
  `index.html`/`news.html` must stay identical (checker-enforced):
  one design system, layout split only.
- Synthesis chips above the card: Latest (default, all kinds) ·
  Updates (`Update` + legacy `Daily`) · Deep dives · Weekly.
  Prev/next and "N of M" count within the selected chip. Selecting
  Updates, Deep dives or Weekly loads `syntheses-archive.json` so
  older items are included.
- Synthesis permalinks: `/#s/<id>` (id = file name without
  `SYNTHESIS-`/`.md`, lowercased) opens the carousel at that synthesis
  on the Latest chip, loading the archive first if it is older. The
  kicker carries a copy-link control. In synthesis markdown, link a
  synthesis as `[title](#s/<id>)`; the checker validates the id.
- Page-size cap: only syntheses from the last 30 days, max 60, are
  embedded in `index.html`; older ones are generated into
  `syntheses-archive.json` and lazy-loaded when the reader pages back.
- Compact masthead (spec #56): desktop brand + tagline on one line
  with `Analysis · News` and the theme toggle on the same row,
  right-aligned, no divider; phone smaller brand, tagline small
  under it, links + toggle on one row. Card header is one row:
  kicker + Copy link left, position and arrows right (phone: compact
  `‹ N of M ›` arrows, Copy link an icon button with the same
  accessible label). First synthesis text line targets: ≤340 px at
  1440×900, ≤300 px on iPhone 13.
- Width (spec #58): desktop synthesis card fits the text — card
  about 810 px (72ch text + padding), centered, masthead and chips
  aligned to the same column, no empty right panel; News cards keep
  the wider wrap. Phone (≤760 px): no card frame (no border,
  shadow or inner padding), one 16 px page margin each side, chips,
  title, kicker row and body on that same edge (~358 px text at
  390 px). Title uses the full text width (`max-width:72ch`).
- Calm typography (maintainer, 2026-12-16, vs Meta research page):
  title/brand weight ≤800, readable measure (~72ch body), quiet
  borders/chips. Kicker shows kind + date once; the position
  control shows count only (`1 of 73`) — never repeat the kicker
  line. Synthesis bodies render mixed format: markdown paragraphs
  as paragraphs, `- ` lines as bullets.
- Dark mode: CSS variables only (`:root` light, `:root[data-theme="dark"]`
  dark, `prefers-color-scheme` copy as no-JS fallback — keep the two dark
  blocks identical). Head inline script sets `data-theme` before paint from
  `localStorage` `agent-hacker-theme`, else system preference; toggle at
  the right end of the masthead nav line. New colors go in variables, never
  hardcoded, so both themes stay readable. Dark accent is Meta-like blue
  (maintainer 2026-12-16; light keeps green). HTML + archive JSON serve
  `Cache-Control: no-cache, must-revalidate` and the archive fetch uses
  `cache:"no-cache"` — a stale cached page once made a palette change look
  applied to the first synthesis only; all syntheses share one stylesheet.
- News filters combine: type chips + Company dropdown + Date dropdown (All
  time/Today/This week/This month/Last 3 months, anchored to the feed
  update date) + Sort dropdown (Published date default, 20/page /
  Recently added by `filed_date`, 40/page). The Date dropdown follows
  the sort: published day in Published view, filed day in Recently
  added.
- Company dropdown: orgs with 3+ rows listed by count; the rest grouped
  as one "Others (small)" entry. Display only; rows keep their real org.
- Faceted counts from items at load. Date-grouped cards. Filter state
  lives in URL params (`type`, `company`, `date`, `sort`, `page`,
  `s`) so a filtered News view is shareable; changing a filter
  rewrites the URL in place.
- Cross-links: a synthesis meta "Based on N items" (Weekly/Daily:
  "Based on N cited items · P filed that week/day/period") links
  `/news?s=<slug>`, filtering News to the catalog rows linked in the
  synthesis body (Since-published tail excluded), with a banner and
  Clear link. N always equals that filtered count — `check.py`
  guards it for every synthesis; P is the period count stored in
  the meta. News cards cited by a synthesis carry "Cited in:"
  links to `/#s/<id>`, newest first, capped at three. Both are
  build-derived (`CITED` map + card `c` field) and checker-verified
  against the markdown.
- Mobile: full width inside the 16 px margin, compact header,
  chips wrap, dropdowns compact; no horizontal scroll at
  320/390/412 px.
- Publish allowlist only: Cloudflare Pages build command
  `python3 scripts/build.py --dist dist`, output directory `dist`. The
  site must never serve repo files; `_redirects` guards are the
  backstop, not the control.
- `_headers` carries the CSP, nosniff, referrer-policy,
  frame-ancestors. Synthesis bodies are sanitized at build (allowlist
  tags; https article links, `#s/<id>` permalink links and
  `/news?s=<slug>` Based-on links only).
- Keep `robots.txt`, `sitemap.xml` (`/` and `/news`), `llms.txt`,
  `feed.xml`, meta/JSON-LD; the build updates sitemap/RSS on publish.
- Page layout and scripts live in `templates/index.html` and
  `templates/news.html`. The build writes `index.html`, `news.html`,
  `news-data.js` (the News page's ARTICLES and CITED data),
  `syntheses-archive.json` and `sitemap.xml` to the repo root; they are
  gitignored and never committed. Never hand-edit generated files
  (those, plus `data/catalog.csv` and `feed.xml`). Edit
  `data/catalog.json` and `syntheses/*.md`; `check.py` runs the build
  first.

## Sequence diagrams (2026-12-16, maintainer-requested)
Synthesis markdown may carry ```mermaid sequenceDiagram fences. build.py
renders the subset to inline SVG at build time — pure Python, no JS, no
CDN (CSP forbids external scripts). Supported: declared participants
(`participant Id as Label`), `->>` calls (solid), `-->>` replies
(dashed), `Note over A,B:`, and `opt`/`alt`/`loop`/`else`/`end` frames.
Conventions, learned from a broken first render (maintainer screenshot
2026-12-16): actor ids are `[A-Za-z][A-Za-z0-9_]*` — no hyphens, because
a hyphen-eating id regex turned `Extract-->>Orch` into a phantom
participant `Extract-`; messages/notes may reference only participants
declared above them (undeclared = build error, never a new lifeline);
check.py asserts rendered actor labels equal the declared list.
Keep actors few and labels short; references and evidence tags stay in
the step-by-step text. Sanitizer admits only generated SVG tags/attrs
with regex-validated values; author HTML never passes through. CSS:
.seq-diagram (responsive, horizontal-scroll fallback, theme variables).
Before publishing any diagram change, self-render the built page to
images at desktop and phone widths, light and dark, and inspect them —
grep for SVG presence is not verification.
