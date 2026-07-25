# ClaudeSEO — SEO & Website Analytics

SEO analysis and website health tracking for Vertere Labs client sites. Two
complementary workflows feed one consistent per-site structure:

1. **Analytics pipeline** (Python) — pulls traffic (Umami) + search performance
   (Google Search Console) into dated snapshots, then renders Markdown/HTML
   reports. This is the "what's actually happening in search & on-site" layer.
2. **Technical audits** (Screaming Frog) — crawl exports (CSV) analysed into
   audit write-ups. This is the "can Google crawl & understand it" layer.

SF covers on-site technical/on-page only. GSC + analytics cover the rest
(rankings, indexation, backlinks, field CWV, behaviour). See `README.md` for the
full mental model.

## Sites

| Site key | URL | GSC access | Notes |
|----------|-----|-----------|-------|
| `accetutors`  | https://accetutors.co.za/  | ✅ yes | Tutoring client; local-intent business |
| `verterelabs` | https://verterelabs.co.za/ | ❌ not yet | Vertere Labs company site |
| `moreromedia` | https://moreromedia.co.za/ | ✅ yes | Juvane Moonsami photography; local + image-search intent; proof-of-value push |
| `packx`       | (client)                   | ❌ no  | SF audit only + competitor benchmarks (Didget, FlexWeb) |

## Directory Structure

```
pipeline/            # Python: main, snapshot, report, html_report, clients, paths
config/              # events.yaml (marketing events for report annotation)
sites/
  {site}/
    analytics/
      snapshots/     # dated Umami+GSC snapshots (*.json) — pipeline output
      reports/       # generated Markdown + HTML reports
    crawls/          # Screaming Frog CSV exports, foldered by crawl date
    audits/          # SF audit write-ups (Markdown), session notes
    competitors/     # (packx) per-competitor SF exports
    seo-config/      # SF config files (.seospiderconfig)
_archive/            # superseded/orphan files (analyse.py, FindCreative)
```

Paths in the pipeline are anchored to the repo root via `pipeline/paths.py`, so
commands run from the repo root regardless of the working directory.

## Analytics Pipeline

```bash
pip install -r requirements.txt

python pipeline/main.py run    --site accetutors   # snapshot + md + html
python pipeline/main.py snapshot --site accetutors  # pull data only
python pipeline/main.py report   --site accetutors  # md from latest snapshot
python pipeline/main.py html     --site accetutors  # html dashboard
# omit --site to process all sites
```

- **Umami** creds: `.env` (`UMAMI_URL/USERNAME/PASSWORD`).
- **GSC** search-performance layer is optional and auto-detected. Setup steps in
  `GSC-SETUP.md`. If unconfigured, the pipeline logs a skip and runs Umami-only.

## Screaming Frog (technical audits)

Requires **Screaming Frog SEO Spider v24.0+** (MCP introduced in v24), installed
at `D:\Program Files\Screaming Frog SEO Spider\`. Add the MCP extension via
Settings → Extensions.

**Constraint:** the SF GUI must be **open** for the MCP server (free tier uses
GUI-attached HTTP mode on port 11435). Headless/CLI needs a paid licence.

Workflow: crawl the target → export CSVs to `sites/{site}/crawls/{date}/` →
analyse into `sites/{site}/audits/`. Common checks: broken links (4xx/5xx),
missing/duplicate titles & descriptions, missing/duplicate H1s, redirect chains,
CWV signals, canonicals, image alt text, sitemap coverage.
