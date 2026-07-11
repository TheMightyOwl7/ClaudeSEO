# PackX SEO — Session Notes & Handoff

**Date:** 2026-07-10
**Focus:** Competitor benchmark (Didget & FlexWeb) + scoping what the crawl data can't tell us.
**Pick up:** Next session — start at §5 "Next actions."

Companion docs in `PackX/AuditDocs/09July2026/`:
- `SEO-Audit-PackX-2026-07-09.md` — original technical/on-page audit (the baseline)
- `Competitor-Benchmark-PackX-vs-Didget-FlexWeb.md` — full competitor comparison
- `SESSION-NOTES-2026-07-10.md` — this file

---

## 1. Where PackX stands (baseline)

7-page WordPress + Elementor brochure site. Technically clean (all 200, indexable, good canonicals/meta descriptions) but almost nothing to rank: **0 H1s site-wide**, **0 schema**, no blog, no industry/product/geo pages, 3 pages under 200 words. The problem is *missing assets*, not *broken tech*.

## 2. Competitor benchmark — key findings

**Two different kinds of threat:**

- **Didget** ("the long-standing leader") — a **paper tiger on SEO**. Ranks on brand/age/reputation, not on-page. Damning crawl evidence: meta description is the literal string "Didget" (6 chars) on *every* page; 6 pages share the identical title "Didget | offerings"; H1s are artsy brand lines ("*Creativity never goes out of style*") that rank for nothing; 12 thin pages (median 188 words), no schema. → **Beatable on non-branded commercial queries.**

- **FlexWeb** ("SEO locked in on point") — **the real benchmark; earned reputation.** 38 pages on a three-axis architecture: 7 industry pages, 6 product pages, 6 geo/city landing pages (JHB, Pretoria, Durban, Cape Town, Gqeberha, SADC), + a blog with 5 long-form posts. Keyword+geo titles/H1s, cert-led meta (BRC/ISO/HACCP), ~800-word median. → **The playbook to copy.**

**PackX vs both:** both competitors have H1s on every page; PackX has zero. Elevates the audit's §2.1 H1 fix from best-practice to urgent.

**PackX's opening:** it's a *Pinetown (KZN)* manufacturer. Didget ignores local SEO; FlexWeb (Germiston) only has a Durban landing *page*. Local pack + LocalBusiness schema + GBP + KZN reviews is winnable ground.

## 3. Data caveats (don't quote as fact without checking)

- **Schema "zero on all three" is unconfirmed for FlexWeb.** Screaming Frog misses JS/plugin-injected JSON-LD if structured-data extraction wasn't enabled. **Verify** a FlexWeb page in Google Rich Results Test / view-source before telling the client they have no schema.
- **Competitor platforms are NOT confirmed.** Their crawls were lighter-config than PackX's (didn't capture asset/resource URLs). Didget's external calls (FontAwesome, cdnjs, Google Fonts) suggest a hand-built/agency site; FlexWeb's platform is inconclusive. "No WordPress indicators" is partly a shallow-crawl artifact, not proof.

## 4. Platform verdict — WordPress is a POSITIVE for PackX

WP + Elementor is the ideal platform for the content-expansion play (Rank Math/Yoast auto-schema + meta, spin up 30+ pages with no dev). The competitors' apparent bespoke builds are a *scaling disadvantage* — likely why Didget is stuck at 12 pages. **The problem isn't the platform; it's that PackX underuses it.** Watch-outs: plugin/perf bloat (the 5.2 MB GIF), security patching + headers, and Elementor rendering headings as H2 (root cause of the H1 bug).

## 5. Next actions (resume here)

**Data we still need (crawl can't provide) — priority order:**
1. **Google Search Console access** (free, highest value) — real impressions/clicks/positions/queries + page-2 near-misses. → *Need Luke to grant access or pull exports.*
2. **Keyword volume + rankings + backlinks** — Ahrefs or Semrush. Confirms which industry/geo pages are worth building first, who actually ranks, and the Didget "brand-not-SEO" thesis. → *Decision: which tool / budget?*
3. **PageSpeed Insights / CrUX** field Core Web Vitals for PackX key pages (free).
4. **Rich Results Test** on FlexWeb + PackX (free) — settle the schema question.
5. **Local SEO check** — GBP status, map-pack presence, NAP/citation consistency, reviews (BrightLocal or manual).

**KEY REFRAME — we're building the site with AI.** This changes the whole calculus:
- **Content-volume moat disappears.** FlexWeb's 38-page advantage was *effort*; AI removes that constraint. PackX can match or exceed it in days. So the content build is now the FAST part — no reason to stop at 38 pages. Platform/WordPress question becomes nearly irrelevant for content velocity.
- **New bottleneck = factual accuracy, not volume.** AI will confidently invent barrier specs, laminate structures, MOQ terms and — critically — **BRCGS/certification claims**. Every technical + cert claim needs human verification. Getting BRCGS wrong on a B2B food-packaging site is a trust-killer.
- **Avoid Google's scaled-content-abuse trap.** 40 thin templated pages with the city swapped = exactly what the helpful-content/spam systems demote. Win with AI *drafting differentiated, substantive* pages (real product detail, real local relevance), NOT AI mass-producing doorway pages.
- **Off-page stays hard — AI doesn't touch it.** Backlinks, GBP, reviews, rankings, domain authority = Didget's entire moat. As everyone gets AI content, off-page/local becomes *relatively more* important — it's where PackX actually wins. Strategy splits: **on-page/content = solved, go wide fast; off-page/local/authority = the real, still-manual differentiator.**

**Build work (from audit roadmap, now benchmark-sharpened):**
6. Fix the **0-H1 bug** on all 7 pages (Elementor → set primary heading to H1). Quickest high-impact win.
7. Install Rank Math/Yoast → auto Organization + LocalBusiness schema; adopt FlexWeb's title/meta formula (`{keyword} + {SA/city} | BRCGS/no-MOQ | Pack X`).
8. **AI-build the three-axis page set** (industry + product + geo), aiming to meet/exceed FlexWeb's 38 — but each page substantive & differentiated, with a human pass on all technical/cert claims. Industry pages first (imagery already exists).
9. AI-draft the blog (2 reusable angles from FlexWeb: EPR/recyclable, BRC/HACCP) — human-review for accuracy before publish.
10. **Prioritise the off-page/local plan** (GBP, reviews, citations, links) — now the real differentiator once content is AI-cheap.

**Open questions for Luke:**
- Which verticals drive the most revenue? (decides industry-page build order)
- National (all SA) or KZN/Durban-led focus? (how hard to lean on local)
- Ahrefs/Semrush budget available, or stay free-tools-only for now?
- Can we get GSC + GA4 access for PackX?

---
*Session ends 2026-07-10. All analysis derived from Screaming Frog exports in `PackX/AuditDocs/` and `PackX/Competitors/`.*
