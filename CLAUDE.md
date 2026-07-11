# ClaudeSEO — SEO & Website Analytics

SEO analysis and website health tracking for Vertere Labs client sites, powered by Screaming Frog MCP.

## Sites

| Directory | Site | Purpose |
|-----------|------|---------|
| `accetutors/` | https://accetutors.co.za/ | Tutoring company client site |
| `verterelabs/` | https://verterelabs.co.za/ | Vertere Labs company site |

## Directory Structure

```
{site}/
  crawls/     # Screaming Frog crawl exports (CSV/XLSX)
  reports/    # Generated analysis reports (Markdown)
  config/     # SF config files (.seospiderconfig) per site
```

## Screaming Frog MCP Setup

Requires **Screaming Frog SEO Spider v24.0+** (MCP introduced in v24).

Install path: `D:\Program Files\Screaming Frog SEO Spider\`

**Claude Code setup:** Settings → Extensions → add "Screaming Frog SEO Spider" MCP extension.

**Key constraint:** The SF GUI must be **open** for the MCP server to run (free tier uses GUI-attached HTTP mode on port 11435). Headless/CLI mode requires a paid licence.

## Workflow

1. Run crawl via MCP tools against the target site URL
2. Export reports to `{site}/crawls/`
3. Analyse and generate summary report to `{site}/reports/`
4. Track issues over time by comparing crawl exports

## Common SEO Checks

- Broken links (4xx/5xx)
- Missing/duplicate meta titles and descriptions
- Missing H1s or duplicate H1s
- Redirect chains
- Page speed / Core Web Vitals signals
- Canonical issues
- Images missing alt text
- Sitemap coverage vs crawled URLs
