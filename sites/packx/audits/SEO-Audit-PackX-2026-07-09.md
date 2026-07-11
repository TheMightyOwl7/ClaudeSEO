# PackX — Comprehensive SEO Audit

**Site:** https://packx.co.za/
**Crawl date:** 2026-07-09 (Screaming Frog SEO Spider)
**Audit date:** 2026-07-09
**Platform:** WordPress + Elementor Pro (Hello Elementor theme)
**Business:** Pack X — flexible / custom packaging (pouches, digital short-run printing, no-MOQ), B2B. KZN, South Africa (Cowie Park, Unit 7, 3 Olivier Road, Pinetown, 3610).

---

## 1. Executive Summary

The good news: **the technical foundation is clean.** Every page returns 200, every page is indexable, canonicals are correct and self-referencing, meta robots are `index, follow`, meta descriptions are present and well-written, and 94% of pages respond in under a second. There are no broken links, no redirect chains, no duplicate content, and no crawl traps. Nothing is *actively broken*.

The bad news, and the reason competitors are outranking you: **there is almost nothing to rank.** This is a 7-page brochure site. Google can only rank pages that exist and that target queries — and right now the site has:

- **7 indexable HTML pages** total (home, our-solutions, solutions-for-brands, solutions-for-converters, sustainability, about-us, lets-talk)
- **0 H1 tags** across the entire site
- **0 structured data / schema markup** of any kind
- **0 blog / resource / industry / product-detail pages**
- **3 of 7 pages under 200 words** of content

Competitors "killing the game" are almost certainly winning on **content depth and topical coverage** (blog, industry pages, product-specific landing pages) plus **local SEO signals** (schema, Google Business Profile, reviews) — none of which PackX currently has. This audit is therefore less about *fixing errors* and more about **building the assets that generate rankings.**

### Overall Scorecard

| Area | Grade | Notes |
|------|:---:|-------|
| Crawlability & indexation | A | Clean. All 200, all indexable, correct canonicals. |
| On-page fundamentals | D | **No H1s anywhere.** Short titles. Thin content. |
| Structured data | F | None. Zero schema markup site-wide. |
| Content depth & breadth | F | 7 pages, no blog, no industry/product pages. |
| Site architecture / internal linking | C | Flat & clean but nav-only; no contextual links. |
| Page speed / assets | C | Fast HTML, but a **5.2 MB GIF** and mis-served images. |
| Meta data (titles/descriptions) | B− | Descriptions strong; titles short & one weak. |
| Local SEO readiness | D | Physical address exists but no LocalBusiness schema/NAP structure. |
| Security headers | D | All major headers missing (low SEO impact, real trust impact). |

---

## 2. Critical Issues (fix first — highest impact)

### 2.1 Every page is missing an H1  🔴
**All 7 pages have zero H1 tags** (`h1_all.csv` — H1-1 Length = 0 on every URL). The Elementor theme is rendering the main page headings as H2 (see `h2_all.csv`: "Next-Gen Flexible Packaging", "Sustainable Packaging", etc.).

The H1 is one of the strongest on-page relevance signals Google uses. Every page currently sends a weaker, ambiguous signal about what it's about.

**Fix:** In Elementor, set the primary heading of each page to H1 (Heading widget → HTML Tag → H1). One H1 per page, containing the primary keyword. Suggested:

| Page | Suggested H1 |
|------|--------------|
| Home | Next-Gen Flexible Packaging & Custom Pouches |
| our-solutions | Custom Packaging Solutions — No Minimum Order |
| solutions-for-brands | Flexible Packaging Solutions for Brands |
| solutions-for-converters | Digital Print Packaging for Converters |
| sustainability | Sustainable & Eco-Friendly Flexible Packaging |
| about-us | About Pack X |
| lets-talk | Contact Pack X — Let's Talk Packaging |

### 2.2 Zero structured data (schema markup)  🔴
`structured_data_all.csv` shows 0 types, 0 features on every page. The site has **no** Organization, LocalBusiness, Product, BreadcrumbList, or WebSite schema.

This is a major miss for a business with a physical location and a defined product range. Schema is how you earn rich results, feed Google's Knowledge Graph, and strengthen local relevance — all things competitors likely have.

**Fix (priority order):**
1. **Organization + LocalBusiness** schema on the home/about pages — name, logo, address (you already have the full Pinetown address), phone, `info@packx.co.za`, opening hours, `sameAs` (social profiles), and the BRCGS certification as a credential. This directly supports local pack / map rankings.
2. **WebSite** schema with `SearchAction` (optional).
3. **Product / Service** schema on the solutions pages.
4. **BreadcrumbList** once a deeper page hierarchy exists.

Easiest route on WordPress: install a schema plugin (Rank Math or Yoast SEO both generate Organization/LocalBusiness automatically) rather than hand-coding JSON-LD in Elementor.

### 2.3 Thin content & only 7 pages — the core ranking gap  🔴
Word counts (`content_all.csv`):

| Page | Words | Flesch / Readability |
|------|:---:|---|
| our-solutions | 570 | 46.6 (Hard) |
| sustainability | 533 | 29.1 (**Very Hard**) |
| about-us | 482 | 56.5 (Fairly Hard) |
| home | 339 | 46.6 (Hard) |
| solutions-for-brands | 162 | 67.1 (Normal) |
| solutions-for-converters | **135** | 35.3 (Hard) |
| lets-talk | **94** | 75.8 (Fairly Easy) |

Three pages fall below the 200-word threshold. More importantly, **7 pages cannot compete with sites that have 30–100+.** You have the raw material for a much larger site already sitting in your image library — the crawl reveals industry icons for **coffee, tea, dairy, frozen, pet care, snacks, confectionery, alcoholic drinks, health & beauty, sport, vitamins/supplements, dried meat, home care, industrial, CRD** — but none of these have pages.

**Fix — this is where the real SEO growth is:**
- **Industry landing pages** — "Coffee Packaging", "Pet Food Pouches", "Snack Packaging", etc. Each targets a distinct, commercial-intent keyword cluster you're currently invisible for. Start with your 4–6 highest-value verticals.
- **Product/feature pages** — you have images for resealable zippers, tear notches, spouts, clear windows, hang holes, handles, spot varnish, special laminates, rounded corners. Each is a searchable product feature. Bundle into a "Pouch Options & Features" page or individual pages.
- **A blog / resource hub** — even 1–2 posts/month on packaging topics ("What is a stand-up pouch?", "Digital vs flexo printing", "Recyclable flexible packaging in South Africa") builds topical authority and captures top-of-funnel search.
- Expand the three thin pages to 300+ words with genuinely useful copy.
- Improve readability on `sustainability` (Very Hard) and the Hard pages — shorter sentences, simpler words. This helps both users and featured-snippet eligibility.

---

## 3. High-Priority Issues

### 3.1 5.2 MB animated GIF  🟠
`images_all.csv`: `Pouch_rotate_single.gif` = **5,216,481 bytes (5.2 MB)**. A single asset larger than most entire web pages. GIF is the worst possible format for this.

**Fix:** Convert to MP4/WebM video (typically 90–95% smaller) or an optimised animated WebP, with `loading="lazy"` and `preload="none"`. This alone will meaningfully improve LCP/load on whichever page it sits on.

Also: `machine-03-1-1.png` = 205 KB — re-export as WebP.

### 3.2 Page titles: short & one weak  🟠
`page_titles_all.csv` — four titles are under 30 characters / 200px, leaving keyword real estate unused, and one is genuinely weak:

| Page | Current title | Issue → Suggested |
|------|---------------|---------|
| about-us | `Packaging - PackX` | Doesn't say "About", wastes the tag. → **About Pack X — Custom Flexible Packaging SA** |
| lets-talk | `Lets Talk - PackX` | Missing apostrophe; generic. → **Contact Pack X — Custom Packaging Quotes** |
| sustainability | `Sustainability - PackX` | Thin. → **Sustainable Flexible Packaging — Pack X** |
| home | `PackX - Flexible Packaging` | OK but could add geo/USP. → **Pack X — Custom Flexible Packaging & Pouches, SA** |

Add the location ("South Africa" / "SA") to key titles — you're competing in a defined geographic market and geo-modifiers help.

### 3.3 Internal linking is navigation-only  🟠
Every page has exactly ~7 outlinks = the main nav menu (`links_all.csv`, `internal_all.csv`). There are **no contextual, in-body internal links with descriptive anchor text**, and the issues report flags "Internal Outlinks With No Anchor Text" on all pages (likely the logo/image links).

Flat + clean is fine, but you're not distributing link equity or reinforcing keyword relevance. Once industry/product pages exist, interlink them with descriptive anchors (e.g. body copy on `our-solutions` linking to "coffee packaging" and "resealable pouch options").

**Fix:** Add descriptive anchor text to the no-anchor links; add 3–5 contextual body links per page as the site grows.

---

## 4. Medium-Priority Issues

- **Images missing alt text** (2 flagged) + no alt on decorative images. Audit all `<img>` alt attributes — descriptive alt for content images, empty `alt=""` for decorative. Alt text also feeds image search, a real channel for a visual product like packaging.
- **"Bad content type" on ~50 URLs** (`issues_overview` + `url_all` shows blank Content-Type on `.webp` files). The server is serving WebP images without a proper `image/webp` MIME header. Combined with the missing `X-Content-Type-Options: nosniff`, this can cause rendering/caching quirks. Fix at the server/CDN level.
- **Verify XML sitemap & robots.txt.** The crawl exports don't surface a discovered `sitemap.xml` or `robots.txt` — confirm one exists at `/sitemap.xml` and is submitted in Google Search Console. With only 7 pages it's not urgent for discovery, but it's foundational and required before the content expansion.
- **PDF is indexable** — `PACKX_Enquiry_Form_v10_template_ALT.pdf` is crawlable/indexable. Fine, but consider whether you want a raw form PDF ranking; if not, `X-Robots-Tag: noindex` on it.
- **No external outbound links** — zero external outlinks site-wide. Not a penalty, but a few authoritative outbound references (e.g. BRCGS, recycling standards) on relevant pages is a mild trust signal.

---

## 5. Low-Priority / Technical Hygiene

- **Security headers missing on all 121 URLs:** `Content-Security-Policy`, `HSTS`, `X-Frame-Options`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`. Minimal direct SEO impact (HSTS is a minor trust signal), but they're best practice and cheap to add via server config / a WP security plugin. Recommended baseline: HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: SAMEORIGIN`.
- **Multiple H2s per page** — flagged as a warning only; not an issue *once real H1s exist*. Right now it's a symptom of 2.1. After adding H1s, ensure a logical H1→H2→H3 hierarchy.
- **GTM present** (`GT-MQDTXCFL`) — good, tracking is installed. Confirm GA4 is actually firing through it and that Google Search Console is connected.

---

## 6. What's Working (don't break it)

- ✅ All pages return 200; no 404s, no broken internal links, no redirect chains.
- ✅ All pages indexable with correct self-referencing canonicals and `index, follow`.
- ✅ Meta descriptions present on all 7 pages, well-written, good length (120–141 chars).
- ✅ Fast server response — 94% of URLs under 1 second.
- ✅ HTTPS site-wide; responsive Hello Elementor theme; `en-ZA` language set correctly.
- ✅ No duplicate or near-duplicate content.

---

## 7. Prioritised Action Roadmap

### Phase 1 — Foundations (week 1–2, quick wins)
1. Add a unique H1 to all 7 pages (§2.1).
2. Install Rank Math/Yoast → auto-generate Organization + LocalBusiness schema (§2.2).
3. Rewrite the 4 weak/short page titles (§3.2).
4. Convert the 5.2 MB GIF to video/WebP; compress the 205 KB PNG (§3.1).
5. Confirm sitemap.xml + robots.txt exist and submit/verify in Google Search Console (§4).
6. Add missing image alt text (§4).

### Phase 2 — Content expansion (month 1–3, the real growth lever)
7. Build 4–6 **industry landing pages** for your top verticals (coffee, pet food, snacks, health & beauty, etc.) (§2.3).
8. Build a **pouch features/options page** (or set) from existing feature imagery (§2.3).
9. Expand the 3 thin pages past 300 words; simplify readability on `sustainability` (§2.3).
10. Interlink new pages with descriptive anchor text (§3.3).
11. Add Product/Service schema to solutions & industry pages (§2.2).

### Phase 3 — Authority & local (ongoing)
12. Launch a blog/resource hub — 1–2 posts/month on packaging topics (§2.3).
13. Optimise/claim **Google Business Profile**, get customer reviews, ensure NAP consistency (address matches LocalBusiness schema).
14. Server hardening: content-type headers + security headers (§4, §5).
15. Begin light off-page work (industry directories, supplier listings, partnerships) — brochure sites with few backlinks lose to competitors with links.

---

## 8. To Sharpen Phase 2 (info that would help)

This audit is complete on the technical/on-page side from the crawl. To turn the content roadmap into a targeted keyword strategy, the following would help:

1. **Who are the competitors "killing it"?** Names/URLs — I can benchmark their page count, content depth, schema, and keyword targets against PackX to pinpoint exactly where the gap is.
2. **Target keywords / priority verticals** — which industries or products drive the most revenue? That decides which industry pages to build first.
3. **Geographic focus** — national (all SA) or KZN/Durban-led? Changes how hard we lean on local SEO.
4. **Google Search Console + GA4 access** — actual impressions/clicks/queries would show what you *already* rank for (and near-miss opportunities on page 2), which no crawl can reveal.
5. **Brand/USP detail** — you mentioned Pack X is owned by an entity you work for; knowing the positioning (no-MOQ, digital short-run, sustainability, speed) helps me weight the messaging in titles/H1s/content.

---
*Data source: Screaming Frog crawl exports, `PackX/AuditDocs/09July2026/`. 121 URLs crawled (7 HTML pages, 1 PDF, 113 assets).*
