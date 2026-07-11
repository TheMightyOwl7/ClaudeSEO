# PackX — Competitor SEO Benchmark

**Subject:** https://packx.co.za/ (7 pages)
**Competitors:** Didget (https://didget.co.za/) — *"long-standing leader"* · FlexWeb (https://www.flexweb.co.za/) — *"SEO locked in on point"*
**Data:** Screaming Frog crawl exports, `PackX/Competitors/`
**Date:** 2026-07-10

> This closes out §8.1 of the PackX audit ("who are the competitors killing it?"). Headline finding: the two competitors are **not** the same kind of threat. One of them ("the leader") has genuinely weak SEO and is beatable on-page within weeks. The other has a textbook programmatic content strategy and is the real benchmark to chase.

---

## 1. The one-screen summary

| Signal | **PackX** | **Didget** (the "leader") | **FlexWeb** (SEO "on point") |
|---|:--:|:--:|:--:|
| Indexable HTML pages | **7** | 12 | **38** |
| H1 on every page | ❌ **0 pages** | ✅ 12/12 | ✅ 38/38 |
| H1 style | — (none) | Brand/artsy ("*Creativity never goes out of style*") | **Keyword + geo** ("*Frozen Food Packaging South Africa*") |
| Median word count | ~340 | 188 | **800** (max 1,600) |
| Keyword-rich page titles | Partial | ❌ all "Didget \| offerings" | ✅ every title geo+keyword |
| Meta descriptions | ✅ good | ❌ **broken** — literally "Didget" (6 chars) on every page | ✅ 144–214 chars, keyword+cert loaded |
| Industry landing pages | 0 | 0 (generic "offerings") | **7** (frozen, beverage, FMCG, pet food, snack, pharma, agriculture) |
| Product pages | 0 | 6 "offerings" | **6** (barrier films, liner bags, stand-up pouches, roll-form, thermoforming, laminates) |
| Geo/city landing pages | 0 | 0 | **6** (JHB, Pretoria, Durban, Cape Town, Gqeberha, SADC export) |
| Blog / resource hub | 0 | 0 | ✅ blog + **5 long-form posts** |
| Structured data (schema) | ❌ none | ❌ none | ❌ none *(in export — verify manually, see §4)* |

---

## 2. Didget — the "leader" is a paper tiger on SEO 🟢 *beatable*

Didget is the long-standing name in the field, but the crawl shows their ranking strength is **not** coming from SEO. It's brand, age, reputation, and probably backlinks. Their on-page is genuinely poor:

- **Meta descriptions are broken.** Every single page's meta description is the literal string `Didget` (6 characters). That's a null tag — Google will rewrite their snippets from scratch on every page.
- **Titles are duplicated and keyword-free.** Six pages all share the title `Didget | offerings`. No product, no geo, no differentiation. Google can't tell the shrink-sleeves page from the flexible-packaging page from the title.
- **H1s are a design-agency mood board**, not SEO: "*Art challenges technology*", "*Creativity never goes out of style*", "*Everybody needs a Muse…*". Beautiful, ranks for nothing.
- **12 thin pages** (median 188 words), no blog, no industry pages, no geo pages, no schema.

**What this means for PackX:** Didget is winning *despite* their SEO, on brand equity and history. That's the hardest moat to attack head-on — but it also means **their organic search footprint is soft**. A PackX site with proper keyword-targeted pages can out-rank Didget on commercial, non-branded queries ("stand-up pouches south africa", "coffee packaging supplier", etc.) even while Didget keeps the branded and reputation-driven traffic. Don't be intimidated by the "leader" label — on the axis this audit measures, PackX can pass them.

## 3. FlexWeb — this is the real benchmark 🔴 *the model to copy*

FlexWeb is what "SEO locked in on point" actually looks like. They've built a **programmatic content + local SEO machine**, and it's the blueprint PackX's roadmap (Phase 2) should be measured against:

- **38 indexable pages vs your 7** — and every one is a deliberate ranking asset, not a brochure page.
- **A three-axis page architecture** covering the whole intent matrix:
  - **Industry pages** (`/industries/…`): frozen food, beverage, FMCG, pet food, snack foods, pharmaceutical, agriculture — the exact verticals the PackX audit told you to build (you already have the icon set for coffee/tea/dairy/frozen/pet care/snacks/etc.).
  - **Product pages** (`/products/…`): barrier films, liner bags, stand-up pouches, roll-form films, thermoforming films.
  - **Geo landing pages**: `flexible-packaging-{johannesburg,pretoria,durban,cape-town,gqeberha}` + a `-sadc` export page. One page per city they want to rank in.
- **Titles & H1s are textbook**: every title is `{Product/Industry} + South Africa/City | {Differentiator} | Flexweb`, and the H1 mirrors it. Meta descriptions run 144–214 chars and lead with their trust stack (**BRC, ISO, HACCP certified**) — the same play PackX should run with its **BRCGS** certification.
- **A real blog** with genuine long-form content: EPR compliance & recyclable packaging, a complete guide to flexible packaging films (2025), BRC/HACCP for food processors, stand-up pouches vs traditional bags, how to get the best packaging quote. This is top-of-funnel capture PackX has zero of.
- **~800-word median, up to 1,600** — 2–4× the depth of both PackX and Didget.

FlexWeb is a Germiston/Gauteng manufacturer leaning hard on geo pages. **PackX's opening is KZN/Durban**: FlexWeb has a Durban *landing page* but isn't Durban-based. A Pinetown-based manufacturer with real local signals (LocalBusiness schema, GBP, reviews) can own "flexible packaging Durban / KZN / Pinetown" more credibly than they can.

---

## 4. Schema caveat (verify before quoting to the client)

The Screaming Frog exports show **zero structured data on all three sites**, including FlexWeb. For a site this dialled-in, that's suspicious — SF only reports schema if structured-data extraction + JS rendering were enabled during the crawl, and JSON-LD injected by a plugin/head script can be missed by an HTML-only crawl. **Before stating "FlexWeb has no schema" to anyone, spot-check one of their pages** in Google's Rich Results Test or view-source for `application/ld+json`. If FlexWeb *does* have Organization/LocalBusiness/Product schema, that's one more gap PackX needs to close, not an area of parity. (Didget's broken meta + thin pages make schema a moot point for them.)

---

## 5. What changes in the PackX plan

Nothing in the original audit's roadmap is wrong — this benchmark **sharpens the priorities** and sets concrete targets:

1. **The "no H1" bug is now urgent, not just a best-practice.** Both competitors have H1s on every page; PackX has zero on all 7. This is the single biggest, cheapest on-page gap. (Audit §2.1)
2. **Copy FlexWeb's three-axis architecture**, in this order of leverage for PackX:
   - **Industry pages first** — you already have the vertical imagery; FlexWeb proves the format ranks. Target: 6–8 pages (coffee, pet food, snacks, health & beauty, frozen, dairy…).
   - **Product/feature pages** — stand-up pouches, resealable/zipper, spouts, barrier laminates. Map your existing feature icons to FlexWeb's `/products/` set.
   - **Geo pages** — at minimum a Durban/KZN page, then Gauteng/Cape Town. Lean into your Pinetown location as a *real* local advantage over Germiston-based FlexWeb.
3. **Adopt FlexWeb's title/meta formula**: `{Keyword} + {SA/City} | {BRCGS / no-MOQ / digital short-run} | Pack X`. Lead descriptions with the **BRCGS** cert the way FlexWeb leads with BRC/ISO/HACCP.
4. **Start the blog** — FlexWeb's 5 posts are capturing informational search PackX can't touch with a brochure site. Two of their angles (EPR/recyclable, BRC/HACCP) are directly reusable given your sustainability + BRCGS positioning.
5. **Win the local game outright.** Didget ignores it, FlexWeb only has a Durban *page*. LocalBusiness schema + Google Business Profile + KZN reviews is winnable ground and directly attacks the "leader."

### Target scoreboard (where PackX needs to get to)
| Milestone | Now | Beat Didget | Match FlexWeb |
|---|:--:|:--:|:--:|
| Pages with a keyword H1 | 0 | 7 | 38+ |
| Total ranking pages | 7 | 12+ | 35–40 |
| Industry pages | 0 | any | 7 |
| Geo pages | 0 | 1 | 6 |
| Blog posts | 0 | 1 | 5+ |
| Median words/page | ~340 | 350 | 800 |

**Bottom line:** treat Didget as the brand you chip away at on non-branded commercial queries, and FlexWeb as the on-page playbook you literally copy the structure of. The audit's Phase 2 content build is no longer optional polish — it's the exact thing separating a 7-page brochure from the 38-page machine currently owning the category.

---
*Data source: Screaming Frog exports in `PackX/Competitors/Didget/` and `PackX/Competitors/FlexWeb/`. Companion to `SEO-Audit-PackX-2026-07-09.md`.*
