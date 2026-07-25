import os
import json
import argparse
from datetime import datetime, timedelta, timezone
from umami_client import UmamiClient
import paths

try:
    from gsc_client import GSCClient, GSC_PROPERTIES
except ImportError:  # google libs not installed — GSC layer stays optional
    GSCClient, GSC_PROPERTIES = None, {}

SITES = {
    "accetutors": "accetutors.co.za",
    "verterelabs": "verterelabs.co.za",
    "moreromedia": "moreromedia.co.za",
}


def init_gsc():
    """Return a GSCClient if creds are configured, else None (pipeline runs Umami-only)."""
    if GSCClient is None:
        return None
    try:
        client = GSCClient()  # interactive=False: refreshes silently, never pops a browser
        client.list_sites()   # cheap call that fails fast on bad/missing creds
        return client
    except Exception as e:
        print(f"  GSC skipped — {e}")
        return None


def ms(dt):
    return int(dt.timestamp() * 1000)


def ds(dt):
    return dt.strftime("%Y-%m-%d")


def compute_windows(ref):
    return {
        "week_current":  {"label": f"{ds(ref - timedelta(days=7))} – {ds(ref)}",  "start_date": ds(ref - timedelta(days=7)),  "end_date": ds(ref),  "start_ms": ms(ref - timedelta(days=7)),  "end_ms": ms(ref)},
        "week_prior":    {"label": f"{ds(ref - timedelta(days=14))} – {ds(ref - timedelta(days=7))}",  "start_date": ds(ref - timedelta(days=14)), "end_date": ds(ref - timedelta(days=7)), "start_ms": ms(ref - timedelta(days=14)), "end_ms": ms(ref - timedelta(days=7))},
        "month_current": {"label": f"{ds(ref - timedelta(days=30))} – {ds(ref)}", "start_date": ds(ref - timedelta(days=30)), "end_date": ds(ref), "start_ms": ms(ref - timedelta(days=30)), "end_ms": ms(ref)},
        "month_prior":   {"label": f"{ds(ref - timedelta(days=60))} – {ds(ref - timedelta(days=30))}", "start_date": ds(ref - timedelta(days=60)), "end_date": ds(ref - timedelta(days=30)), "start_ms": ms(ref - timedelta(days=60)), "end_ms": ms(ref - timedelta(days=30))},
    }


def normalise_pageviews(raw):
    entries = raw if isinstance(raw, list) else raw.get("pageviews", [])
    result = []
    for e in entries:
        x = e.get("x", "")
        if isinstance(x, int):
            d = datetime.fromtimestamp(x / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
        else:
            d = str(x)[:10]
        result.append({"date": d, "count": e.get("y", 0)})
    return result


def normalise_metrics(raw):
    entries = raw if isinstance(raw, list) else raw.get("data", [])
    return [{"name": e.get("x") or "", "count": e.get("y", 0)} for e in entries]


def fetch_gsc_window(gsc_client, gsc_property, window):
    """Search Console performance for a window: aggregate totals, top queries, pages,
    plus device/country splits. Empty dimensions = one aggregate total row."""
    sd, ed = window["start_date"], window["end_date"]
    totals = gsc_client.search_analytics(gsc_property, sd, ed, [], row_limit=1)
    return {
        "property": gsc_property,
        "totals":  totals[0] if totals else None,
        "query":   gsc_client.search_analytics(gsc_property, sd, ed, ["query"],   row_limit=100),
        "page":    gsc_client.search_analytics(gsc_property, sd, ed, ["page"],    row_limit=100),
        "device":  gsc_client.search_analytics(gsc_property, sd, ed, ["device"],  row_limit=5),
        "country": gsc_client.search_analytics(gsc_property, sd, ed, ["country"], row_limit=15),
    }


def fetch_window(client, website_id, window, full=True, gsc_client=None, gsc_property=None):
    s, e = window["start_ms"], window["end_ms"]
    result = dict(window)
    result["stats"] = client.get_stats(website_id, s, e)

    if full:
        result["pageviews_daily"] = normalise_pageviews(client.get_pageviews(website_id, s, e))
        result["metrics"] = {
            "referrer": normalise_metrics(client.get_metrics(website_id, s, e, metric_type="referrer", limit=30)),
            "path":     normalise_metrics(client.get_metrics(website_id, s, e, metric_type="path",     limit=20)),
            "query":    normalise_metrics(client.get_metrics(website_id, s, e, metric_type="query",    limit=30)),
            "device":   normalise_metrics(client.get_metrics(website_id, s, e, metric_type="device",   limit=5)),
            "country":  normalise_metrics(client.get_metrics(website_id, s, e, metric_type="country",  limit=15)),
        }
    else:
        result["pageviews_daily"] = []
        result["metrics"] = {
            "referrer": normalise_metrics(client.get_metrics(website_id, s, e, metric_type="referrer", limit=30)),
            "path": [], "query": [], "device": [], "country": [],
        }

    if gsc_client and gsc_property:
        try:
            result["gsc"] = fetch_gsc_window(gsc_client, gsc_property, window)
        except Exception as ex:
            print(f"    GSC fetch failed for {window['label']}: {ex}")
            result["gsc"] = None
    else:
        result["gsc"] = None

    return result


def take_snapshot(client, website_list, site_key, ref=None, gsc_client=None):
    if ref is None:
        ref = datetime.now(timezone.utc)

    domain = SITES[site_key]
    website = next((w for w in website_list if domain in w.get("domain", "")), None)
    if not website:
        print(f"  WARNING: {domain} not found in Umami — skipping")
        return None

    website_id = website["id"]
    windows = compute_windows(ref)
    gsc_property = GSC_PROPERTIES.get(site_key) if gsc_client else None

    snap_dir = paths.snapshots_dir(site_key)
    os.makedirs(snap_dir, exist_ok=True)
    existing = [f for f in os.listdir(snap_dir) if f.endswith(".json")]

    print(f"  week_current  ({windows['week_current']['label']})...")
    week_current = fetch_window(client, website_id, windows["week_current"], full=True, gsc_client=gsc_client, gsc_property=gsc_property)
    print(f"  week_prior    ({windows['week_prior']['label']})...")
    week_prior = fetch_window(client, website_id, windows["week_prior"], full=False, gsc_client=gsc_client, gsc_property=gsc_property)
    print(f"  month_current ({windows['month_current']['label']})...")
    month_current = fetch_window(client, website_id, windows["month_current"], full=True, gsc_client=gsc_client, gsc_property=gsc_property)
    print(f"  month_prior   ({windows['month_prior']['label']})...")
    month_prior = fetch_window(client, website_id, windows["month_prior"], full=False, gsc_client=gsc_client, gsc_property=gsc_property)

    snap_date = ref.strftime("%Y-%m-%d")
    snapshot = {
        "snapshot_date": snap_date,
        "site": site_key,
        "domain": domain,
        "website_id": website_id,
        "captured_at": ref.isoformat(),
        "is_baseline": len(existing) == 0,
        "windows": {
            "week_current": week_current,
            "week_prior": week_prior,
            "month_current": month_current,
            "month_prior": month_prior,
        },
    }

    snap_path = os.path.join(snap_dir, f"{snap_date}.json")
    with open(snap_path, "w", encoding="utf-8") as f:
        json.dump(snapshot, f, indent=2)

    flag = " (baseline)" if snapshot["is_baseline"] else ""
    print(f"  Saved: {snap_path}{flag}")
    return snap_path


def main():
    parser = argparse.ArgumentParser(description="Take Umami analytics snapshots")
    parser.add_argument("--site", choices=list(SITES.keys()), help="Specific site (default: all)")
    args = parser.parse_args()

    client = UmamiClient()
    print("Authenticated.\n")

    gsc_client = init_gsc()
    if gsc_client:
        print("GSC connected.\n")

    websites = client.get_websites()
    website_list = websites if isinstance(websites, list) else websites.get("data", [])

    sites = [args.site] if args.site else list(SITES.keys())
    for site_key in sites:
        print(f"Snapshotting {SITES[site_key]}...")
        take_snapshot(client, website_list, site_key, gsc_client=gsc_client)

    print("\nDone.")


if __name__ == "__main__":
    main()
