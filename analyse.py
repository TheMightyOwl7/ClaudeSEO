import os
from datetime import datetime, timedelta, timezone
from umami_client import UmamiClient

SITES = {
    "accetutors": "accetutors.co.za",
    "verterelabs": "verterelabs.co.za",
}

DAYS = 30


def ms(dt):
    return int(dt.timestamp() * 1000)


def format_duration(seconds):
    if seconds is None:
        return "N/A"
    m, s = divmod(int(seconds), 60)
    return f"{m}m {s}s"


def generate_report(client, site_dir, domain, website):
    now = datetime.now(timezone.utc)
    start = now - timedelta(days=DAYS)
    start_ms, end_ms = ms(start), ms(now)
    website_id = website["id"]

    stats = client.get_stats(website_id, start_ms, end_ms)
    pageviews_data = client.get_pageviews(website_id, start_ms, end_ms)
    top_pages = client.get_metrics(website_id, start_ms, end_ms, metric_type="path", limit=10)
    referrers = client.get_metrics(website_id, start_ms, end_ms, metric_type="referrer", limit=10)

    date_str = now.strftime("%Y-%m-%d")
    lines = [
        f"# {domain} — Traffic Report",
        f"**Period:** Last {DAYS} days (to {date_str})",
        "",
        "## Overview",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| Pageviews | {stats.get('pageviews', 0):,} |",
        f"| Unique Visitors | {stats.get('visitors', 0):,} |",
        f"| Bounce Rate | {round(stats.get('bounces', 0) / max(stats.get('visits', 1), 1) * 100, 1)}% |",
        f"| Avg Session Duration | {format_duration(stats.get('totaltime', 0) // max(stats.get('visits', 1), 1))} |",
        "",
        "## Top Pages",
        "| Page | Views |",
        "|------|-------|",
    ]

    for page in (top_pages if isinstance(top_pages, list) else top_pages.get("data", [])):
        lines.append(f"| `{page.get('x', '/')}` | {page.get('y', 0):,} |")

    lines += [
        "",
        "## Top Referrers",
        "| Referrer | Visits |",
        "|----------|--------|",
    ]

    for ref in (referrers if isinstance(referrers, list) else referrers.get("data", [])):
        name = ref.get("x") or "Direct / None"
        lines.append(f"| {name} | {ref.get('y', 0):,} |")

    lines += [
        "",
        "## Daily Pageviews",
        "| Date | Pageviews |",
        "|------|-----------|",
    ]

    pv_list = pageviews_data if isinstance(pageviews_data, list) else pageviews_data.get("pageviews", [])
    for entry in pv_list:
        day = entry.get("x", "")
        if isinstance(day, int):
            day = datetime.fromtimestamp(day / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
        lines.append(f"| {day} | {entry.get('y', 0):,} |")

    report_dir = os.path.join(site_dir, "reports")
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, f"{date_str}.md")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"  Report written: {report_path}")


def main():
    client = UmamiClient()
    print("Authenticated.\n")

    websites = client.get_websites()
    website_list = websites if isinstance(websites, list) else websites.get("data", [])

    print("Websites found in Umami:")
    for w in website_list:
        print(f"  {w['id']} — {w.get('domain', '')} ({w.get('name', '')})")
    print()

    for site_dir, domain in SITES.items():
        match = next((w for w in website_list if domain in w.get("domain", "")), None)
        if not match:
            print(f"  WARNING: {domain} not found in Umami — skipping")
            continue
        print(f"Generating report for {domain}...")
        generate_report(client, site_dir, domain, match)

    print("\nDone.")


if __name__ == "__main__":
    main()
