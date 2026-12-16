# Site and build

Read only when changing the site or build. `check.py` enforces the data
rules; fix what it reports.

- One page only. No permalink/archive/category/company duplicate pages;
  those URLs redirect home (`_redirects`).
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
- Plain `Synthesis · Articles` line under the tagline.
- Calm typography (maintainer, 2026-12-16, vs Meta research page):
  title/brand weight ≤800, generous padding and line-height, readable
  measure (~72ch body), quiet borders/chips. Kicker shows kind + date
  once; the position control shows count only (`1 of 73`) — never
  repeat the kicker line. Synthesis bodies render mixed format:
  markdown paragraphs as paragraphs, `- ` lines as bullets.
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
- Filters combine: type chips + Company dropdown + Date dropdown (All
  time/Today/This week/This month/Last 3 months, anchored to the feed
  update date) + Sort dropdown (Published date default, 20/page /
  Recently added by `filed_date`, 40/page). The Date dropdown follows
  the sort: published day in Published view, filed day in Recently
  added.
- Company dropdown: orgs with 3+ rows listed by count; the rest grouped
  as one "Others (small)" entry. Display only; rows keep their real org.
- Faceted counts from articles at load. Date-grouped cards.
- Mobile: full width, compact header, chips one scroll row, dropdowns
  compact.
- Publish allowlist only: Cloudflare Pages build command
  `python3 scripts/build.py --dist dist`, output directory `dist`. The
  site must never serve repo files; `_redirects` guards are the
  backstop, not the control.
- `_headers` carries the CSP, nosniff, referrer-policy,
  frame-ancestors. Synthesis bodies are sanitized at build (allowlist
  tags; https article links and `#s/<id>` permalink links only).
- Keep `robots.txt`, `sitemap.xml` (homepage only), `llms.txt`,
  `feed.xml`, meta/JSON-LD; the build updates sitemap/RSS on publish.
- Never hand-edit generated files: `index.html` data arrays,
  `data/catalog.csv`, `feed.xml`, `sitemap.xml`,
  `syntheses-archive.json`. Edit `data/catalog.json` and
  `syntheses/*.md`; run the build.
