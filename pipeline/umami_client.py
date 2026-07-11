import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("UMAMI_URL", "").rstrip("/")
USERNAME = os.getenv("UMAMI_USERNAME")
PASSWORD = os.getenv("UMAMI_PASSWORD")


def get_token():
    res = requests.post(f"{BASE_URL}/api/auth/login", json={"username": USERNAME, "password": PASSWORD})
    res.raise_for_status()
    return res.json()["token"]


class UmamiClient:
    def __init__(self):
        self.token = get_token()
        self.headers = {"Authorization": f"Bearer {self.token}"}

    def _get(self, path, params=None):
        res = requests.get(f"{BASE_URL}/api{path}", headers=self.headers, params=params)
        if not res.ok:
            raise RuntimeError(f"GET {path} → {res.status_code}: {res.text}")
        return res.json()

    def get_websites(self):
        return self._get("/websites")

    def get_stats(self, website_id, start_at, end_at):
        return self._get(f"/websites/{website_id}/stats", {
            "startAt": start_at,
            "endAt": end_at,
        })

    def get_pageviews(self, website_id, start_at, end_at, unit="day", timezone="UTC"):
        return self._get(f"/websites/{website_id}/pageviews", {
            "startAt": start_at,
            "endAt": end_at,
            "unit": unit,
            "timezone": timezone,
        })

    def get_metrics(self, website_id, start_at, end_at, metric_type="url", limit=10):
        return self._get(f"/websites/{website_id}/metrics", {
            "startAt": start_at,
            "endAt": end_at,
            "type": metric_type,
            "limit": limit,
        })
