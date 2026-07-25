# Morero Media — Baseline SEO Assessment
**Date:** 2026-07-11 · **Site:** https://moreromedia.co.za · **Client:** Juvane Moonsami (photography)
**Stack:** Next.js (App Router, `_next/image`) · **Data:** Screaming Frog crawl + Umami + GSC (first snapshot)

> Context: proof-of-value push. Target = generate real traffic + land ≥1 lead by ~2026-08-11
> to get Juvane committed. This is the starting-line baseline — organic footprint is ~zero.

---

## 1. The honest baseline (analytics)

| Signal | This month | Reality check |
|--------|-----------|---------------|
| Pageviews | 49 | Almost all internal |
| Unique visitors | 8 | Only referrer = `coolify.verterelabs.co.za` (our own deploy platform) |
| **Real external traffic** | **≈ 0** | No organic, social, or direct visits of note |
| GSC impressions | 1 | `/lifestyle`, avg position 8, one unknown query |
| GSC clicks | 0 | Site is effectively not yet visible in search |

**Read:** the site is brand-new and barely indexed. Nothing to "recover" — this is greenfield.
Every number above is the floor we build from.

---

## 2. Site structure (7 indexable pages + 1 broken)

| Page | Title (chars) | H1 | H2s | Words | Notes |
|------|---------------|----|-----|-------|-------|
| `/` | Morero Media \| Photography by Juvane Moonsami (45) | Morero Media | Portfolio; Let's Create Together | 71 | Thin |
| `/work` | Selected Work \| Morero Media (28) | Selected Work | **none** | 70 | Missing H2, thin |
| `/work/edgars-winter-2025` | Edgars - Winter 2025 Collection (31) | Edgars: Winter 2025 | The Brief; Execution | 79 | Case study |
| `/work/woolworths-home` | Woolworths - Home Collection (28) | Woolworths: Home | The Brief; Execution | 62 | Case study |
| `/about` | About Juvane \| Morero Media (27) | Juvane Moonsami | Humble Beginnings; Crafting Visual Stories | 201 | Only page over 200 words |
| `/lifestyle` | Lifestyle Photography \| Morero Media (36) | Editorial Love Stories | The Experience; Let's Tell Your Story | 102 | H1 ignores the keyword "lifestyle" |
| `/contact` | Contact \| Morero Media (22) | Let's Work Together | **none** | 43 | Missing H2, very thin |
| `/downloads/juvane-portfolio-2026.pdf` | — | — | — | — | **404 — broken** |

Also: `/guides` shows 1 hit in Umami but is **not in the crawl** → orphan route (unlinked stub or dead page).

---

## 3. Findings, ranked

### 🔴 High — fix this week
1. **Broken portfolio PDF (404).** `/downloads/juvane-portfolio-2026.pdf` is linked from the site
   but returns 404. This is a conversion/lead path that dead-ends. Fix the file or remove the link.
2. **No location targeting anywhere.** The site never states *where* Juvane works
   (Johannesburg? Cape Town?). Local-photography search is geo-intent ("fashion photographer
   Johannesburg"). Without a city, local ranking is essentially impossible. **Biggest organic blocker.**
3. **Barely indexed.** GSC shows 1 impression all month. Need sitemap submitted + indexing requested.

### 🟠 Medium — foundational, next 1–2 weeks
4. **Zero structured data on every page.** No `LocalBusiness`/`ProfessionalService`, no `Person`
   (Juvane), no `ImageObject`, no `BreadcrumbList`. Photographers gain a lot from LocalBusiness +
   ImageObject (image/rich results + local pack eligibility).
5. **Thin content.** 6 of 7 pages under 200 words. Google has almost no text to judge relevance.
6. **Brand-led titles, no keywords.** Titles lead with "Morero Media"/generic labels, not
   service+geo. 4 titles are under 30 chars — unused ranking real estate.
7. **Image SEO weak.** 7 portfolio images via `_next/image` with generic filenames (`JM1`–`JM4`).
   Alt text needs verification (SF export omitted the column). SF flags **missing width/height →
   CLS** on 71% of images. For a photographer, image search is a primary discovery channel.
8. **Missing H2s** on `/work` and `/contact`.
9. **No external/social links crawlable.** `external_all.csv` is empty — no Instagram or client
   links found. Missing social proof, `sameAs` signals, and a social→site funnel.

### 🟡 Low — cleanup
10. Deprecated `meta keywords` tag on every page (identical) — harmless, remove for hygiene.
11. Missing `Content-Security-Policy` header (security, not SEO; easy add on Coolify).
12. Readability "Hard/Difficult" on 3 pages — minor.
13. Resolve `/guides` orphan: build it out or remove.

---

## 4. Improvement plan (sequenced for the 1-month proof-of-value window)

**Expectation-setting:** a brand-new, thin, near-unindexed site will rarely produce a lead from
*organic SEO alone* inside a month. The realistic month-1 lead engine is **Google Business Profile
+ Instagram + direct outreach**, while we lay the SEO foundation that compounds in months 2–4.

### Tier 0 — this week (stop the bleeding + get discoverable)
- [ ] Fix or remove the 404 portfolio PDF.
- [ ] Confirm XML sitemap exists; submit in GSC; request indexing for all 7 URLs.
- [ ] **Set up / claim Google Business Profile** — the #1 fast lead lever for local photographers.
- [ ] Add Juvane's service city/region to home, about, contact.

### Tier 1 — foundational on-site (this/next week)
- [ ] Rewrite titles + meta descriptions with **service + geo** (e.g. "Fashion & Commercial
      Photographer in [City] | Morero Media"). Fill the sub-30-char titles.
- [ ] Add structured data: `LocalBusiness`/`ProfessionalService`, `Person`, `ImageObject`,
      `BreadcrumbList`, `WebSite`.
- [ ] Add H2s to `/work` and `/contact`; make `/lifestyle` H1 include "lifestyle photography".
- [ ] Image SEO: descriptive filenames + alt text (subject + genre + city); add width/height.
- [ ] Add Instagram + social links (crawlable + `sameAs`).

### Tier 2 — content depth (ranking fuel, 2–4 weeks)
- [ ] Expand thin pages to 250+ meaningful words with service + location language.
- [ ] Build service/location landing pages for money keywords: Fashion Photography [City],
      Commercial/Product Photography [City], Lifestyle/Family Photography [City].
- [ ] Add more case studies to `/work` (only Edgars + Woolworths now — both strong brand names,
      great for E-E-A-T; showcase more).
- [ ] Turn `/guides` into a real blog/content hub, or remove.

### Tier 3 — off-site / demand-gen (where month-1 leads actually come from)
- [ ] GBP posts + request client reviews.
- [ ] Instagram → website funnel with **UTM links** (pipeline already tracks UTM/campaigns).
- [ ] Local citations/directories (SA photography directories, Bing Places).
- [ ] Backlinks via named client brands (Edgars/Woolworths credits), photography networks.

---

## 5. Data sources
- Crawl: `sites/moreromedia/crawls/*.csv` (Screaming Frog, 2026-07-11)
- Analytics snapshot: `sites/moreromedia/analytics/snapshots/2026-07-11.json`
- Reports: `sites/moreromedia/analytics/reports/2026-07-11.{md,html}`
- Pipeline wiring: `moreromedia` added to SITES / GSC_PROPERTIES / CLIENT_NAMES.
