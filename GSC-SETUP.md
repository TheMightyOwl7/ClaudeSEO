# Google Search Console — Setup (accetutors first)

Wires **real search-performance data** (queries, clicks, impressions, CTR, average
position) into the snapshot pipeline — the layer Screaming Frog and Umami can't see.

**Auth = OAuth user credentials, not a service-account key.** Most Google Workspace
orgs block downloadable SA keys (`iam.disableServiceAccountKeyCreation`), and user
OAuth is the more secure alternative Google recommends. Because you already have
Search Console access under your own account, the pipeline authorises *as you* once
via a browser, caches a refresh token, and runs headlessly after that. No service
account, and nothing to add inside Search Console.

## One-time Google-side setup

1. **Google Cloud project + API**
   - <https://console.cloud.google.com/> → create/select a project.
   - APIs & Services → Library → **"Google Search Console API"** → **Enable**.

2. **OAuth consent screen**
   - APIs & Services → OAuth consent screen (new UI: "Google Auth Platform → Audience").
   - **User type: External.** ⚠️ Consumer Gmail accounts (e.g. `hornerluke3@gmail.com`)
     must use External, even if a Cloud org (e.g. `hornerluke3-org`) shows up. A
     consumer identity *owns* the org resource but isn't a *managed member* of it, so
     "Internal" rejects your own login with "…can only be used within its organization."
   - Add your Google account under **Test users**.
   - **Publishing status → Publish app → In production.** Required: an External app left
     in *Testing* expires its refresh token every 7 days; published keeps it alive.
   - On first auth you'll see an "unverified app" warning (sensitive scope, not
     Google-reviewed) — click **Advanced → Go to … (unsafe)**. Safe for your own account.

3. **Create the OAuth client**
   - APIs & Services → Credentials → *Create credentials* → *OAuth client ID*.
   - Application type: **Desktop app**. Create.
   - Download the JSON → save as `client_secret.json` in the repo root
     (`D:\Projects\ClaudeSEO\`). It is git-ignored.

That's the entire Google side — no service account, no Search Console user changes.

## Authorise + verify (one time, opens a browser)

```bash
pip install -r requirements.txt

python pipeline/gsc_client.py auth
```

A browser opens → sign in with the Google account that has accetutors in Search
Console → allow. A `gsc-token.json` (git-ignored) is written and the script prints
the properties you can access, e.g. `sc-domain:accetutors.co.za`. Done.

## Config check

Confirm the property strings in `pipeline/gsc_client.py` → `GSC_PROPERTIES` match how
each property is verified in Search Console:
- **Domain property** (covers all subdomains/protocols): `sc-domain:accetutors.co.za`
- **URL-prefix property**: `https://accetutors.co.za/`  ← use this form if that's how
  it's verified instead.

## Run

```bash
python pipeline/main.py snapshot --site accetutors
```

Snapshots now carry a `gsc` block per window (`week_current`, `month_current`) with
top queries, top pages, and device/country splits. If auth isn't done yet, the
pipeline prints `GSC skipped — …` and runs Umami-only (never pops a browser mid-run).

## Notes

- **Data lag:** GSC data is ~2–3 days behind; the most recent day or two of a window
  may read zero. Expected, not a bug.
- **Token longevity:** with an **Internal** consent screen the refresh token doesn't
  expire on a schedule. If it's ever revoked, just re-run `python pipeline/gsc_client.py auth`.
- **Secrets:** `client_secret.json` and `gsc-token.json` are both git-ignored — never commit them.
- **No-code alternative:** `gcloud auth application-default login --scopes=https://www.googleapis.com/auth/webmasters.readonly,https://www.googleapis.com/auth/cloud-platform`
  also works (ADC) if you prefer the gcloud CLI over an OAuth client — but the flow above is self-contained.
