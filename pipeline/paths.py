"""Filesystem layout helpers — anchored to the repo root, not the current
working directory. Lets the pipeline be run from anywhere (e.g. `python
pipeline/main.py` from the repo root)."""
import os

# repo root = parent of the pipeline/ directory this file lives in
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITES_DIR = os.path.join(ROOT, "sites")
CONFIG_DIR = os.path.join(ROOT, "config")


def snapshots_dir(site_key):
    return os.path.join(SITES_DIR, site_key, "analytics", "snapshots")


def reports_dir(site_key):
    return os.path.join(SITES_DIR, site_key, "analytics", "reports")


def events_file():
    return os.path.join(CONFIG_DIR, "events.yaml")
