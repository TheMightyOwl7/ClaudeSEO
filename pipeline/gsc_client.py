"""Google Search Console client — mirrors umami_client.py.

Auth: service account (no interactive OAuth). Create a service account in Google
Cloud, enable the Search Console API, download its JSON key, and add the service
account's email as a user on each Search Console property. See GSC-SETUP.md.

Env vars (.env):
  GSC_CREDENTIALS_FILE   path to the service-account JSON key (default: gsc-service-account.json)

GSC property per site is resolved from GSC_PROPERTIES below. Domain properties use
the "sc-domain:" prefix; URL-prefix properties use the full "https://…/" form.
"""
import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv
import paths

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
# default key location is the repo root; override with an absolute path in .env
CREDENTIALS_FILE = os.getenv("GSC_CREDENTIALS_FILE") or os.path.join(paths.ROOT, "gsc-service-account.json")

# site_key -> Search Console property. Override the form (sc-domain: vs URL-prefix)
# to match exactly how the property is verified in Search Console.
GSC_PROPERTIES = {
    "accetutors": "sc-domain:accetutors.co.za",
    "verterelabs": "sc-domain:verterelabs.co.za",
}


class GSCClient:
    def __init__(self, credentials_file=None):
        creds = service_account.Credentials.from_service_account_file(
            credentials_file or CREDENTIALS_FILE, scopes=SCOPES
        )
        # cache_discovery=False avoids a noisy warning and a file-cache dependency
        self.service = build("searchconsole", "v1", credentials=creds, cache_discovery=False)

    def list_sites(self):
        """Properties this service account can access — use to verify setup."""
        resp = self.service.sites().list().execute()
        return [s.get("siteUrl") for s in resp.get("siteEntry", [])]

    def search_analytics(self, site_url, start_date, end_date, dimensions, row_limit=1000):
        """Query the Search Analytics report.

        dimensions: e.g. ["query"], ["page"], ["query", "page"], ["country"], ["device"].
        dates: "YYYY-MM-DD" (inclusive). Returns a list of normalised rows.
        """
        body = {
            "startDate": start_date,
            "endDate": end_date,
            "dimensions": dimensions,
            "rowLimit": row_limit,
        }
        resp = self.service.searchanalytics().query(siteUrl=site_url, body=body).execute()
        rows = []
        for r in resp.get("rows", []):
            keys = r.get("keys", [])
            row = {dim: keys[i] for i, dim in enumerate(dimensions)}
            row["clicks"] = r.get("clicks", 0)
            row["impressions"] = r.get("impressions", 0)
            row["ctr"] = round(r.get("ctr", 0), 4)
            row["position"] = round(r.get("position", 0), 1)
            rows.append(row)
        return rows
