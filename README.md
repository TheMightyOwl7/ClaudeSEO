# ClaudeSEO

SEO analysis + website analytics for Vertere Labs client sites.

## The mental model — SEO is four quadrants, not one

Screaming Frog is excellent but only covers **one** quadrant. Holding all four
stops the work from becoming "fix whatever SF flagged" and nothing else:

| Quadrant | Question | Tool here |
|----------|----------|-----------|
| **Technical / on-page** | Can Google crawl & understand it? | Screaming Frog → `sites/{site}/crawls` + `audits` |
| **Search & behaviour** | What's actually happening in search + on-site? | GSC + Umami → analytics pipeline |
| **Demand / targeting** | What should we even target? | keyword/competitor research (manual, in `audits`) |
| **Authority / local** | Does anyone vouch for us? | backlinks, Google Business Profile (external) |

The analytics pipeline in this repo owns the **search & behaviour** quadrant —
the data SF can't see (real queries, clicks, impressions, position, indexation,
field Core Web Vitals, traffic behaviour).

## Layout

```
pipeline/   Python — data pipeline (see below)
config/     events.yaml (marketing events overlaid onto reports)
sites/      per-site data: analytics/ (snapshots+reports), crawls/, audits/, competitors/
_archive/   superseded / orphan files
```

## Quick start

```bash
pip install -r requirements.txt
python pipeline/main.py run --site accetutors   # snapshot + markdown + html
```

Commands: `snapshot` (pull data) · `report` (markdown) · `html` (dashboard) ·
`run` (all three). Omit `--site` to process every site.

## Data sources

- **Umami** (traffic/behaviour) — creds in `.env`.
- **Google Search Console** (search performance) — optional, auto-detected.
  Setup: [`GSC-SETUP.md`](GSC-SETUP.md). Unconfigured → pipeline runs Umami-only.
- **Screaming Frog** (technical crawl) — see [`CLAUDE.md`](CLAUDE.md).

## Sites

| Site | GSC | Status |
|------|-----|--------|
| accetutors | ✅ | analytics live; GSC layer ready to activate |
| verterelabs | ❌ | analytics live (Umami only) |
| packx | ❌ | SF audit + competitor benchmark only |
