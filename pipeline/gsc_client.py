"""Google Search Console client — mirrors umami_client.py.

Auth: OAuth user credentials (NOT a service-account key — many orgs block key
creation via the iam.disableServiceAccountKeyCreation policy, and user OAuth is
the more secure alternative Google recommends).

Because you already have Search Console access under your own Google account, the
pipeline authorises *as you* once via a browser consent, caches a refresh token
in gsc-token.json, and reuses it headlessly thereafter. No service account, and
nothing extra to add in Search Console. See GSC-SETUP.md.

Files (repo root, both git-ignored):
  client_secret.json   OAuth client (Desktop app) downloaded from Google Cloud
  gsc-token.json       cached refresh token, created on first authorisation

Override locations via .env: GSC_CLIENT_SECRET, GSC_TOKEN_FILE.
"""
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from dotenv import load_dotenv
import paths

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
CLIENT_SECRET_FILE = os.getenv("GSC_CLIENT_SECRET") or os.path.join(paths.ROOT, "client_secret.json")
TOKEN_FILE = os.getenv("GSC_TOKEN_FILE") or os.path.join(paths.ROOT, "gsc-token.json")

# site_key -> Search Console property. Override the form (sc-domain: vs URL-prefix)
# to match exactly how the property is verified in Search Console.
GSC_PROPERTIES = {
    "accetutors": "sc-domain:accetutors.co.za",
    "verterelabs": "sc-domain:verterelabs.co.za",
    "moreromedia": "sc-domain:moreromedia.co.za",
}


class GSCAuthError(RuntimeError):
    """Raised when no usable token exists and interactive consent is required."""


def _save(creds):
    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        f.write(creds.to_json())


def load_credentials(interactive=False):
    """Return valid OAuth credentials.

    Normal pipeline runs pass interactive=False: an existing token is refreshed
    silently, but if none exists we raise instead of popping a browser mid-run.
    The one-time authorisation (interactive=True) is done via `python
    pipeline/gsc_client.py auth`.
    """
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if creds and creds.valid:
        return creds

    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            _save(creds)
            return creds
        except Exception:
            creds = None  # refresh token revoked/expired — fall through

    if not interactive:
        raise GSCAuthError(
            "No valid GSC token. Run: python pipeline/gsc_client.py auth"
        )

    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
    creds = flow.run_local_server(port=0)
    _save(creds)
    return creds


class GSCClient:
    def __init__(self, interactive=False):
        creds = load_credentials(interactive=interactive)
        # cache_discovery=False avoids a noisy warning and a file-cache dependency
        self.service = build("searchconsole", "v1", credentials=creds, cache_discovery=False)

    def list_sites(self):
        """Properties this account can access — use to verify setup."""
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


if __name__ == "__main__":
    # One-time authorisation + verification: `python pipeline/gsc_client.py auth`
    print("Authorising with Google (a browser window will open)...")
    client = GSCClient(interactive=True)
    print("Authorised. Properties this account can access:")
    for s in client.list_sites():
        print(f"  {s}")
