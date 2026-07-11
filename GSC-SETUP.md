# Google Search Console — Setup (accetutors first)

This wires **real search-performance data** (queries, clicks, impressions, CTR,
average position) into the snapshot pipeline — the layer Screaming Frog and Umami
can't see. Auth is a **service account** (no interactive login), so `main.py run`
stays fully automated.

## One-time Google-side setup

1. **Google Cloud project + API**
   - Go to <https://console.cloud.google.com/> → create/select a project.
   - APIs & Services → Library → search **"Google Search Console API"** → **Enable**.

2. **Create a service account**
   - APIs & Services → Credentials → *Create credentials* → *Service account*.
   - Name it e.g. `claudeseo-gsc`. No roles needed (GSC access is granted inside
     Search Console, not via IAM). Click *Done*.
   - Open the service account → *Keys* → *Add key* → *Create new key* → **JSON**.
   - Save the downloaded file as `gsc-service-account.json` in the repo root
     (`D:\Projects\ClaudeSEO\`). It is git-ignored (see below).

3. **Grant the service account access in Search Console**
   - Copy the service account email (looks like
     `claudeseo-gsc@<project>.iam.gserviceaccount.com`).
   - Go to <https://search.google.com/search-console> → select the **accetutors**
     property → *Settings* → *Users and permissions* → *Add user*.
   - Paste the email, permission **Full** (or Restricted — read is enough), *Add*.

That's it. Repeat step 3 for verterelabs whenever you get access there.

## Repo-side config

Add to `.env` (only if you didn't use the default filename/location):

```
GSC_CREDENTIALS_FILE=gsc-service-account.json
```

Confirm the property strings in `pipeline/gsc_client.py` → `GSC_PROPERTIES` match how each
property is verified in Search Console:
- **Domain property** (covers all subdomains/protocols): `sc-domain:accetutors.co.za`
- **URL-prefix property**: `https://accetutors.co.za/`  ← use this form instead if
  that's how it's verified.

## Install & verify

```bash
pip install -r requirements.txt

# Sanity check: list properties the service account can see.
python -c "import sys; sys.path.insert(0,'pipeline'); from gsc_client import GSCClient; print(GSCClient().list_sites())"
```

If that prints `['sc-domain:accetutors.co.za', ...]`, you're connected. Then:

```bash
python pipeline/main.py snapshot --site accetutors
```

The snapshot JSON will now contain a `gsc` block per window (`week_current`,
`month_current`) with top queries, top pages, and device/country splits. If GSC
isn't configured, the pipeline prints a skip notice and runs Umami-only as before.

## Notes

- **Data lag:** GSC data is ~2–3 days behind. The most recent day or two of a
  window may show zero — that's expected, not a bug.
- **Security:** `gsc-service-account.json` is a credential. It's added to
  `.gitignore` — never commit it.
