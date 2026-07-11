import argparse
import snapshot as snap_mod
import report as report_mod
import html_report as html_mod
from umami_client import UmamiClient


def cmd_snapshot(args):
    client = UmamiClient()
    print("Authenticated.\n")
    gsc_client = snap_mod.init_gsc()
    if gsc_client:
        print("GSC connected.\n")
    websites = client.get_websites()
    website_list = websites if isinstance(websites, list) else websites.get("data", [])
    for site_key in _sites(args):
        print(f"Snapshotting {snap_mod.SITES[site_key]}...")
        snap_mod.take_snapshot(client, website_list, site_key, gsc_client=gsc_client)
    print("\nDone.")


def cmd_report(args):
    for site_key in _sites(args):
        print(f"Generating report for {report_mod.SITES[site_key]}...")
        report_mod.generate_report(site_key, getattr(args, "snapshot_date", None))
    print("\nDone.")


def cmd_html(args):
    for site_key in _sites(args):
        print(f"Generating HTML report for {html_mod.SITES[site_key]}...")
        html_mod.generate_html(site_key, getattr(args, "snapshot_date", None))
    print("\nDone.")


def cmd_run(args):
    cmd_snapshot(args)
    print()
    cmd_report(args)
    print()
    cmd_html(args)


def _sites(args):
    return [args.site] if getattr(args, "site", None) else list(snap_mod.SITES.keys())


def main():
    parser = argparse.ArgumentParser(description="ClaudeSEO analytics CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_snap = sub.add_parser("snapshot", help="Pull and save Umami snapshot")
    p_snap.add_argument("--site", choices=list(snap_mod.SITES.keys()))

    p_rep = sub.add_parser("report", help="Generate report from latest snapshot")
    p_rep.add_argument("--site", choices=list(report_mod.SITES.keys()))
    p_rep.add_argument("--snapshot-date", dest="snapshot_date", metavar="YYYY-MM-DD")

    p_html = sub.add_parser("html", help="Generate HTML dashboard from latest snapshot")
    p_html.add_argument("--site", choices=list(html_mod.SITES.keys()))
    p_html.add_argument("--snapshot-date", dest="snapshot_date", metavar="YYYY-MM-DD")

    p_run = sub.add_parser("run", help="Snapshot + markdown report + HTML dashboard")
    p_run.add_argument("--site", choices=list(snap_mod.SITES.keys()))

    args = parser.parse_args()
    {"snapshot": cmd_snapshot, "report": cmd_report, "html": cmd_html, "run": cmd_run}[args.command](args)


if __name__ == "__main__":
    main()
