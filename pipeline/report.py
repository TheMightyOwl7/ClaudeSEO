import os
import json
import glob
import argparse
from datetime import datetime, timezone
from urllib.parse import parse_qs
import paths

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

SITES = {
    "accetutors": "accetutors.co.za",
    "verterelabs": "verterelabs.co.za",
    "moreromedia": "moreromedia.co.za",
}

ORGANIC_PATTERNS = [
    "google.", "bing.", "yahoo.com", "duckduckgo.", "yandex.",
    "ecosia.", "baidu.", "search.brave.com", "gemini.google.",
]

SOCIAL_PATTERNS = [
    "instagram.com", "l.instagram.com", "facebook.com", "fb.com",
    "twitter.com", "t.co", "linkedin.com", "tiktok.com",
    "youtube.com", "pinterest.com", "reddit.com",
]

SOCIAL_DISPLAY = {
    "instagram.com": "Instagram", "l.instagram.com": "Instagram", "m.instagram.com": "Instagram",
    "facebook.com": "Facebook", "m.facebook.com": "Facebook", "lm.facebook.com": "Facebook", "fb.com": "Facebook",
    "twitter.com": "Twitter/X", "t.co": "Twitter/X",
    "linkedin.com": "LinkedIn", "lnkd.in": "LinkedIn",
    "tiktok.com": "TikTok",
    "youtube.com": "YouTube",
    "pinterest.com": "Pinterest",
    "reddit.com": "Reddit",
}


def classify_referrer(name):
    if not name:
        return "direct"
    n = name.lower()
    if any(p in n for p in ORGANIC_PATTERNS):
        return "organic"
    if any(p in n for p in SOCIAL_PATTERNS):
        return "social"
    return "referral"


def attribute_channels(refs):
    ch = {"organic": 0, "social": 0, "direct": 0, "referral": 0, "total": 0}
    for e in refs:
        c = classify_referrer(e["name"])
        ch[c] += e["count"]
        ch["total"] += e["count"]
    return ch


def format_delta(cur, prior):
    if prior == 0:
        return "+{} (new)".format(cur) if cur > 0 else "—"
    diff = cur - prior
    pct = diff / prior * 100
    sign = "+" if diff >= 0 else ""
    return f"{sign}{diff} ({sign}{pct:.0f}%)"


def format_pp_delta(cur, prior):
    if cur is None or prior is None:
        return "—"
    diff = cur - prior
    sign = "+" if diff >= 0 else ""
    return f"{sign}{diff:.1f}pp"


# ── GSC (search-performance) formatting ──────────────────────────────────────
def fmt_pos(p):
    """Average SERP position. Lower is better; 1 = top of page 1, ~10 = bottom of p1."""
    return f"{p:.1f}" if p else "—"


def fmt_ctr(ctr):
    return f"{ctr * 100:.2f}%" if ctr is not None else "—"


def _pct(ctr):
    return ctr * 100 if ctr is not None else None


def format_position_delta(cur, prior):
    """Position delta where a DROP in the number is an improvement in ranking."""
    if cur is None or prior is None:
        return "—"
    diff = round(cur - prior, 1)
    if diff == 0:
        return "±0.0"
    return f"{diff:.1f} (better)" if diff < 0 else f"+{diff:.1f} (worse)"


def render_gsc_section(wc, wp, mc, mp):
    """Search Console section: summary deltas, top queries, ranking opportunities, top pages."""
    def gsc(w):
        return w.get("gsc") or {}

    if not gsc(wc) and not gsc(mc):
        return [
            "## Search Performance (Google Search Console)", "",
            "*(GSC not connected for this site — see `GSC-SETUP.md`)*", "",
        ]

    def tot(w):
        return gsc(w).get("totals") or {}

    wct, wpt, mct, mpt = tot(wc), tot(wp), tot(mc), tot(mp)

    L = [
        "## Search Performance (Google Search Console)", "",
        "| Metric | This Week | vs Last Week | This Month | vs Last Month |",
        "|--------|-----------|--------------|------------|---------------|",
        f"| Clicks | {wct.get('clicks',0):,} | {format_delta(wct.get('clicks',0), wpt.get('clicks',0))} | {mct.get('clicks',0):,} | {format_delta(mct.get('clicks',0), mpt.get('clicks',0))} |",
        f"| Impressions | {wct.get('impressions',0):,} | {format_delta(wct.get('impressions',0), wpt.get('impressions',0))} | {mct.get('impressions',0):,} | {format_delta(mct.get('impressions',0), mpt.get('impressions',0))} |",
        f"| CTR | {fmt_ctr(wct.get('ctr'))} | {format_pp_delta(_pct(wct.get('ctr')), _pct(wpt.get('ctr')))} | {fmt_ctr(mct.get('ctr'))} | {format_pp_delta(_pct(mct.get('ctr')), _pct(mpt.get('ctr')))} |",
        f"| Avg Position | {fmt_pos(wct.get('position'))} | {format_position_delta(wct.get('position'), wpt.get('position'))} | {fmt_pos(mct.get('position'))} | {format_position_delta(mct.get('position'), mpt.get('position'))} |",
        "",
        "*Position: lower is better (1 = top of page 1, ~10 = bottom of page 1). \"better/worse\" = ranking direction, not the raw number.*",
        "",
    ]

    queries = sorted(gsc(mc).get("query", []), key=lambda r: r["impressions"], reverse=True)

    L += [
        "### Top Queries (This Month)",
        "| Query | Impressions | Clicks | Avg Position |",
        "|-------|-------------|--------|--------------|",
    ]
    for r in queries[:15]:
        L.append(f"| {r['query']} | {r['impressions']:,} | {r['clicks']:,} | {fmt_pos(r['position'])} |")
    if not queries:
        L.append("| *(no query data yet — GSC needs a few days)* | | | |")
    L.append("")

    # Opportunities: queries earning impressions but stuck on page 2+ (few/no clicks)
    opps = sorted(
        [r for r in queries if r["position"] and r["position"] > 10 and r["impressions"] >= 3],
        key=lambda r: r["impressions"], reverse=True,
    )
    L += ["### Opportunities — seen but not ranking (position > 10, ≥3 impressions)", ""]
    if opps:
        L += [
            "You appear for these searches but rank on page 2+, so they earn few/no clicks. "
            "Highest impressions = biggest upside from a content/relevance push.",
            "",
            "| Query | Impressions | Avg Position |",
            "|-------|-------------|--------------|",
        ]
        for r in opps[:15]:
            L.append(f"| {r['query']} | {r['impressions']:,} | {fmt_pos(r['position'])} |")
    else:
        L.append("*(none flagged this window)*")
    L.append("")

    pages = sorted(gsc(mc).get("page", []), key=lambda r: (r["clicks"], r["impressions"]), reverse=True)
    L += [
        "### Top Pages by Search (This Month)",
        "| Page | Clicks | Impressions | CTR | Avg Position |",
        "|------|--------|-------------|-----|--------------|",
    ]
    for r in pages[:10]:
        L.append(f"| `{r['page']}` | {r['clicks']:,} | {r['impressions']:,} | {fmt_ctr(r['ctr'])} | {fmt_pos(r['position'])} |")
    if not pages:
        L.append("| *(no page data yet)* | | | | |")
    L.append("")

    return L


def bounce_rate(stats):
    v = stats.get("visits", 0)
    return round(stats.get("bounces", 0) / v * 100, 1) if v else None


def avg_session(stats):
    v = stats.get("visits", 0)
    return stats.get("totaltime", 0) // v if v else None


def fmt_dur(secs):
    if secs is None:
        return "N/A"
    m, s = divmod(int(secs), 60)
    return f"{m}m {s}s"


def organic_share(refs):
    organic = sum(e["count"] for e in refs if classify_referrer(e["name"]) == "organic")
    total = sum(e["count"] for e in refs)
    return round(organic / total * 100, 1) if total else None


def parse_utm(query_metrics):
    campaigns = {}
    for entry in query_metrics:
        q = entry["name"]
        if not q or "utm_" not in q:
            continue
        parsed = parse_qs(q)
        key = parsed.get("utm_campaign", parsed.get("utm_source", ["unknown"]))[0]
        if key not in campaigns:
            campaigns[key] = {
                "campaign": key,
                "source": parsed.get("utm_source", [""])[0],
                "medium": parsed.get("utm_medium", [""])[0],
                "visits": 0,
            }
        campaigns[key]["visits"] += entry["count"]
    return sorted(campaigns.values(), key=lambda x: x["visits"], reverse=True)


def load_events(site_key):
    if not HAS_YAML:
        return []
    try:
        with open(paths.events_file(), "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        return [e for e in (data.get("events") or []) if e.get("site") in (site_key, "all")]
    except FileNotFoundError:
        return []


def filter_events(events, start, end):
    return [e for e in events if start <= str(e.get("date", "")) <= end]


def load_all_snapshots(site_key):
    files = sorted(glob.glob(os.path.join(paths.snapshots_dir(site_key), "*.json")))
    result = []
    for f in files:
        with open(f, "r", encoding="utf-8") as fp:
            result.append(json.load(fp))
    return result


def render_report(snapshot, events):
    site_key = snapshot["site"]
    domain = snapshot["domain"]
    snap_date = snapshot["snapshot_date"]
    all_snaps = load_all_snapshots(site_key)

    wc = snapshot["windows"]["week_current"]
    wp = snapshot["windows"]["week_prior"]
    mc = snapshot["windows"]["month_current"]
    mp = snapshot["windows"]["month_prior"]

    wc_s, wp_s, mc_s, mp_s = wc["stats"], wp["stats"], mc["stats"], mp["stats"]
    wc_refs = wc["metrics"]["referrer"]
    wp_refs = wp["metrics"]["referrer"]
    mc_refs = mc["metrics"]["referrer"]
    mp_refs = mp["metrics"]["referrer"]

    wc_ch, wp_ch = attribute_channels(wc_refs), attribute_channels(wp_refs)
    mc_ch, mp_ch = attribute_channels(mc_refs), attribute_channels(mp_refs)

    L = []

    # ── Header ──────────────────────────────────────────────────────────────
    L += [
        f"# {domain} — Marketing Analytics Report",
        f"**Snapshot Date:** {snap_date}  ",
        f"**This Week:** {wc['label']}  |  **This Month:** {mc['label']}",
        "", "---", "",
    ]

    # ── Summary ──────────────────────────────────────────────────────────────
    wc_br, wp_br = bounce_rate(wc_s), bounce_rate(wp_s)
    mc_br, mp_br = bounce_rate(mc_s), bounce_rate(mp_s)

    L += [
        "## Summary", "",
        "| Metric | This Week | vs Last Week | This Month | vs Last Month |",
        "|--------|-----------|--------------|------------|---------------|",
        f"| Pageviews        | {wc_s.get('pageviews',0):,} | {format_delta(wc_s.get('pageviews',0), wp_s.get('pageviews',0))} | {mc_s.get('pageviews',0):,} | {format_delta(mc_s.get('pageviews',0), mp_s.get('pageviews',0))} |",
        f"| Unique Visitors  | {wc_s.get('visitors',0):,} | {format_delta(wc_s.get('visitors',0), wp_s.get('visitors',0))} | {mc_s.get('visitors',0):,} | {format_delta(mc_s.get('visitors',0), mp_s.get('visitors',0))} |",
        f"| Bounce Rate      | {f'{wc_br}%' if wc_br is not None else 'N/A'} | {format_pp_delta(wc_br, wp_br)} | {f'{mc_br}%' if mc_br is not None else 'N/A'} | {format_pp_delta(mc_br, mp_br)} |",
        f"| Avg Session      | {fmt_dur(avg_session(wc_s))} | — | {fmt_dur(avg_session(mc_s))} | — |",
        "",
    ]

    # ── Channel Attribution ──────────────────────────────────────────────────
    L += ["## Channel Attribution", ""]

    for period, cur_ch, pri_ch, label in [
        ("This Week",  wc_ch, wp_ch, "vs Last Week"),
        ("This Month", mc_ch, mp_ch, "vs Last Month"),
    ]:
        L += [
            f"### {period}",
            f"| Channel | Visits | Share | {label} |",
            "|---------|--------|-------|---------|",
        ]
        total = cur_ch["total"]
        for ch in ["organic", "social", "direct", "referral"]:
            cur, pri = cur_ch[ch], pri_ch[ch]
            share = f"{round(cur/total*100)}%" if total else "—"
            L.append(f"| {ch.title()} | {cur} | {share} | {format_delta(cur, pri)} |")
        L.append("")

    L += ["### Top Referrers (This Week)", "| Source | Channel | Visits |", "|--------|---------|--------|"]
    for ref in sorted(wc_refs, key=lambda x: x["count"], reverse=True)[:10]:
        name = ref["name"] or "(direct / none)"
        L.append(f"| {name} | {classify_referrer(ref['name']).title()} | {ref['count']} |")
    L.append("")

    # ── SEO Performance ──────────────────────────────────────────────────────
    wc_org = organic_share(wc_refs)
    wp_org = organic_share(wp_refs)
    mc_org = organic_share(mc_refs)
    mp_org = organic_share(mp_refs)

    L += [
        "## SEO Performance", "",
        f"**Organic Share — Week:** {f'{wc_org}%' if wc_org is not None else 'N/A'} "
        f"(was {f'{wp_org}%' if wp_org is not None else 'N/A'} last week) — {format_pp_delta(wc_org, wp_org)}",
        "",
        f"**Organic Share — Month:** {f'{mc_org}%' if mc_org is not None else 'N/A'} "
        f"(was {f'{mp_org}%' if mp_org is not None else 'N/A'} last month) — {format_pp_delta(mc_org, mp_org)}",
        "",
        "### Top Pages (This Week)",
        "| Page | Views |",
        "|------|-------|",
    ]
    pages_wc = wc["metrics"].get("path", [])
    for p in pages_wc[:10]:
        L.append(f"| `{p['name']}` | {p['count']:,} |")
    if not pages_wc:
        L.append("*(no data)*")

    L += ["", "### Top Pages (This Month)", "| Page | Views |", "|------|-------|"]
    pages_mc = mc["metrics"].get("path", [])
    for p in pages_mc[:10]:
        L.append(f"| `{p['name']}` | {p['count']:,} |")
    if not pages_mc:
        L.append("*(no data)*")
    L.append("")

    # ── Search Performance (Google Search Console) ────────────────────────────
    L += render_gsc_section(wc, wp, mc, mp)

    # ── Social Media Impact ───────────────────────────────────────────────────
    mc_social_refs = {e["name"]: e["count"] for e in mc_refs if classify_referrer(e["name"]) == "social"}
    wc_social_refs = {e["name"]: e["count"] for e in wc_refs if classify_referrer(e["name"]) == "social"}

    L += ["## Social Media Impact", ""]
    if mc_social_refs or wc_social_refs:
        platform_month = {}
        for name, count in mc_social_refs.items():
            p = SOCIAL_DISPLAY.get(name.lower(), name)
            platform_month[p] = platform_month.get(p, 0) + count

        platform_week = {}
        for name, count in wc_social_refs.items():
            p = SOCIAL_DISPLAY.get(name.lower(), name)
            platform_week[p] = platform_week.get(p, 0) + count

        L += ["| Platform | This Month | This Week |", "|----------|------------|-----------|"]
        all_platforms = sorted(set(list(platform_month) + list(platform_week)),
                               key=lambda p: platform_month.get(p, 0), reverse=True)
        for p in all_platforms:
            L.append(f"| {p} | {platform_month.get(p, 0)} | {platform_week.get(p, 0)} |")
    else:
        L.append("*(no social traffic recorded — social referrers will appear here once campaigns run)*")
    L.append("")

    # ── Campaign Tracking (UTM) ───────────────────────────────────────────────
    utm = parse_utm(mc["metrics"].get("query", []))
    L += ["## Campaign Tracking (UTM)", ""]
    if utm:
        L += ["| Campaign | Source | Medium | Visits (This Month) |", "|----------|--------|--------|---------------------|"]
        for c in utm:
            L.append(f"| {c['campaign']} | {c['source'] or '—'} | {c['medium'] or '—'} | {c['visits']} |")
    else:
        L.append("*(no UTM-tagged traffic yet — add `?utm_source=instagram&utm_campaign=...` to campaign links)*")
    L.append("")

    # ── Marketing Events ─────────────────────────────────────────────────────
    month_events = filter_events(events, mc["start_date"], mc["end_date"])
    week_events  = filter_events(events, wc["start_date"], wc["end_date"])

    L += ["## Marketing Events", ""]
    if month_events:
        L += [
            f"### This Month ({mc['label']})",
            "| Date | Type | Event |",
            "|------|------|-------|",
        ]
        for e in sorted(month_events, key=lambda x: str(x.get("date", ""))):
            L.append(f"| {e.get('date')} | {str(e.get('type','')).title()} | {e.get('title','')} |")
        if week_events:
            L += [
                "",
                f"### This Week ({wc['label']})",
                "| Date | Type | Event |",
                "|------|------|-------|",
            ]
            for e in sorted(week_events, key=lambda x: str(x.get("date", ""))):
                L.append(f"| {e.get('date')} | {str(e.get('type','')).title()} | {e.get('title','')} |")
    else:
        L.append("*(no events logged — add entries to `events.yaml` to track campaign impact)*")
    L.append("")

    # ── Device Breakdown ─────────────────────────────────────────────────────
    mc_devices = mc["metrics"].get("device", [])
    if mc_devices:
        total_d = sum(d["count"] for d in mc_devices)
        L += [
            "## Device Breakdown", "",
            "| Device | This Month | Share |",
            "|--------|------------|-------|",
        ]
        for d in mc_devices:
            share = f"{round(d['count']/total_d*100)}%" if total_d else "—"
            L.append(f"| {d['name'].title()} | {d['count']} | {share} |")
        L.append("")

    # ── Historical Trend ──────────────────────────────────────────────────────
    L += ["## Historical Trend", ""]
    if len(all_snaps) >= 2:
        L += [
            "| Date | Weekly PVs | Weekly Visitors | Organic % |",
            "|------|------------|-----------------|-----------|",
        ]
        for s in all_snaps:
            s_wc = s["windows"]["week_current"]
            org = organic_share(s_wc["metrics"]["referrer"])
            L.append(
                f"| {s['snapshot_date']} | "
                f"{s_wc['stats'].get('pageviews',0)} | "
                f"{s_wc['stats'].get('visitors',0)} | "
                f"{f'{org}%' if org is not None else '—'} |"
            )
    else:
        L.append("*No trend data yet — run again next week to begin tracking.*")
    L.append("")

    # ── Daily Pageviews ───────────────────────────────────────────────────────
    daily = mc.get("pageviews_daily", [])
    if daily:
        L += [
            "## Daily Pageviews (This Month)", "",
            "| Date | Pageviews |",
            "|------|-----------|",
        ]
        for entry in daily:
            L.append(f"| {entry['date']} | {entry['count']:,} |")
        L.append("")

    # ── Footer ────────────────────────────────────────────────────────────────
    snap_path = os.path.join(paths.snapshots_dir(site_key), f"{snap_date}.json")
    L += [
        "---",
        f"*Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | Snapshot: {snap_path}*",
    ]

    return "\n".join(L) + "\n"


def generate_report(site_key, snapshot_date=None):
    snap_dir = paths.snapshots_dir(site_key)

    if snapshot_date:
        snap_path = os.path.join(snap_dir, f"{snapshot_date}.json")
    else:
        files = sorted(glob.glob(os.path.join(snap_dir, "*.json")))
        if not files:
            print(f"  No snapshots found for {site_key} — run: python pipeline/main.py snapshot")
            return None
        snap_path = files[-1]

    with open(snap_path, "r", encoding="utf-8") as f:
        snapshot = json.load(f)

    events = load_events(site_key)
    md = render_report(snapshot, events)

    report_dir = paths.reports_dir(site_key)
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, f"{snapshot['snapshot_date']}.md")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"  Report written: {report_path}")
    return report_path


def main():
    parser = argparse.ArgumentParser(description="Generate analytics reports from snapshots")
    parser.add_argument("--site", choices=list(SITES.keys()))
    parser.add_argument("--snapshot-date", dest="snapshot_date", help="YYYY-MM-DD (default: latest)")
    args = parser.parse_args()

    sites = [args.site] if args.site else list(SITES.keys())
    for site_key in sites:
        print(f"Generating report for {SITES[site_key]}...")
        generate_report(site_key, args.snapshot_date)

    print("\nDone.")


if __name__ == "__main__":
    main()
