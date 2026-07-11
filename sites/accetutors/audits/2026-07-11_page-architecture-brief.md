# ACCE Tutors — Page Architecture & Keyword Brief

**Date:** 2026-07-11 · **Site:** accetutors.co.za (Next.js App Router, repo `ACCE - Copy/acce-nextjs`)
**Basis:** Google Search Console data (first capture 2026-07-11) + current site structure
**Status:** Plan/brief only — no code changes yet. Buildable via BMAD story or direct branch.

---

## 1. The problem in one line

Every subject lives on **one URL** (`/` with `#services`, `#group-classes`, `#about`… anchors).
Anchors are not separate pages, so Google has exactly **one page** to rank for Accounting, Tax,
Audit, Management Accounting, CTA and PGDA simultaneously. Result: the homepage floats at
~position 20 for "accounting tutor" and nothing else ranks. GSC confirms only **2 URLs** get any
impressions (`/` and `/guides`).

**Fix:** a hub-and-spoke of dedicated, indexable pages — one per subject and per qualification —
each with a unique title, H1 and substantive content, cross-linked. Keep the homepage sections
(they convert visitors); the new pages do the ranking.

## 2. Keyword targeting — drop ACCA, own the CA(SA) pipeline

The homepage metadata already targets the right themes (*"Undergraduate and PGDA/CTA students…
Accounting, Tax, Management Accounts & Finance, and Auditing"*). ACCA isn't mentioned — the ACCA
impressions are just Google loosely matching a thin site. Confirmed by GSC:

| Query (already earning impressions) | Impr | Position | Action |
|---|---|---|---|
| accounting tutor / tutors / tutoring | ~40 combined | 33–34 | ✅ **Target** — biggest volume |
| financial management tutor (+ variant) | ~20 | ~27 | ✅ Target |
| **cta tutors** | 6 | **3** ⭐ | ✅ **Already winning — defend & expand (fastest win)** |
| cta accountants | 4 | 33 | ✅ Target (CTA cluster) |
| finance / financial accounting tutor | ~6 | 22–34 | ✅ Target |
| acca classes near me / acca tuition providers | ~25 | 62–82 | ❌ **Ignore** — noise, not our market |

**Target theme list:** Accounting · Financial Management / Management Accounting (MAF) · Tax ·
Auditing · CTA · PGDA (+ undergraduate). SA context to weave in for depth & E-E-A-T:
CA(SA), SAICA, ITC/APC board exams, and university long-tails (UNISA, UCT, Wits, UJ, UP, Stellenbosch).

## 3. Target URL architecture

```
/                         Homepage (unchanged sections; each links out to its full page)
/subjects                 Hub — replaces the "Subjects" → /#services nav link
  /accounting-tutor       Subject spoke  ← "accounting tutor"
  /financial-management-tutor   Subject spoke  ← "financial management tutor" (MAF)
  /tax-tutor              Subject spoke  ← "tax tutor"
  /auditing-tutor         Subject spoke  ← "audit / auditing tutor"
/cta-tutor                Qualification hub ⭐ ← "cta tutors" (links to the 4 subjects)
/pgda-tutor               Qualification hub    ← "pgda tutor"
/guides + /guides/*       Already built — RELEASE (see §7)
```

Spokes (subjects) and hubs (qualifications) cross-link: every subject page links to CTA & PGDA;
each qualification page links to all four subjects; `/subjects` links to all four; the homepage
Services cards each link to their subject page.

## 4. Page-by-page specs

> Title ≤ ~60 chars, meta description ≤ ~155 chars, one `<h1>` per page, 700–900 words of
> **genuinely differentiated** content (real syllabus detail + exam technique — not templated
> doorway pages, which risk Google's scaled-content-abuse action). Add JSON-LD per page.

### 4.1 `/subjects` — Subjects hub
- **Primary kw:** accounting subjects tutoring · **Secondary:** ca(sa) tutor, pgda subjects
- **Title:** `Subjects We Tutor — Accounting, Tax, Audit & FM | ACCE`
- **Meta:** `Expert CA(SA) tutoring in Financial Accounting, Taxation, Management Accounting & Finance, and Auditing — for undergrad, PGDA and CTA students.`
- **H1:** Subjects We Tutor
- **Outline:** intro (who we help: undergrad → PGDA → CTA) → 4 subject cards linking out → group vs 1:1 → CTA (WhatsApp/book)
- **Schema:** BreadcrumbList · **Links out:** all 4 subject pages, /cta-tutor, /pgda-tutor

### 4.2 `/accounting-tutor` — Accounting (biggest opportunity)
- **Primary:** accounting tutor (27 impr, p34) · **Secondary:** financial accounting tutor, accounting tutors, accounting tutoring, tutor for accounting, unisa/cta accounting tutor
- **Title:** `Accounting Tutor for CA(SA), PGDA & CTA | ACCE Tutors`
- **Meta:** `One-on-one & group Accounting tutoring for undergrad, PGDA and CTA. Financial accounting, consolidations and IFRS — pass with ACCE Tutors.`
- **H1:** Accounting Tutoring for CA(SA) Students
- **H2s:** What we cover (financial accounting, group statements/consolidations, IFRS) · Who it's for (undergrad → PGDA → CTA) · How sessions work (1:1, group, online across SA) · Why ACCE (CA(SA) tutors, results) · Pricing snapshot + CTA · FAQ
- **Schema:** Service + FAQPage · **Links:** ← homepage Services card, /subjects; → /cta-tutor, /pgda-tutor, relevant IFRS guides

### 4.3 `/financial-management-tutor` — Management Accounting & Finance (MAF)
> Naming nuance: the site's subject is "Management Accounting"; the GSC demand is "financial
> management tutor". In CTA this is one subject (MAF). Target both.
- **Primary:** financial management tutor (~20 impr, p27) · **Secondary:** management accounting tutor, finance tutor, MAF tutor
- **Title:** `Financial Management & Management Accounting Tutor | ACCE`
- **Meta:** `Management Accounting & Financial Management (MAF) tutoring for PGDA and CTA — costing, budgeting, decision-making and finance. Book with ACCE Tutors.`
- **H1:** Management Accounting & Finance Tutoring
- **H2s:** What MAF covers (costing, budgeting, financial management, decision-making) · Who it's for · How it works · Why ACCE · CTA · FAQ
- **Schema:** Service + FAQPage · **Links:** /cta-tutor, /pgda-tutor, /subjects

### 4.4 `/tax-tutor` — Taxation
- **Primary:** tax tutor · **Secondary:** taxation tutor, tax tutor south africa, income tax act tutor
- **Title:** `Tax Tutor — Taxation for PGDA & CTA | ACCE Tutors`
- **Meta:** `Taxation tutoring for CA(SA) students — Income Tax Act, corporate tax, VAT, CGT and estate duty. Exam-focused revision with ACCE Tutors.`
- **H1:** Taxation Tutoring for PGDA & CTA
- **H2s:** What we cover (Income Tax Act, corporate tax, VAT, estate duty, CGT) · Who it's for · How it works · Why ACCE · CTA · FAQ
- **Schema:** Service + FAQPage

### 4.5 `/auditing-tutor` — Auditing
- **Primary:** auditing tutor / audit tutor · **Secondary:** auditing tutor south africa, isa tutor
- **Title:** `Auditing Tutor for CA(SA) Students | ACCE Tutors`
- **Meta:** `Auditing tutoring for undergrad, PGDA and CTA — ISA standards, the audit process, assertions and exam technique. Build confidence with ACCE Tutors.`
- **H1:** Auditing Tutoring
- **H2s:** What we cover (ISAs, audit process, assertions, reporting) · Who it's for · How it works · Why ACCE · CTA · FAQ
- **Schema:** Service + FAQPage

### 4.6 `/cta-tutor` — CTA hub ⭐ (Phase 1 priority: already position 3)
- **Primary:** cta tutors (p3) · **Secondary:** cta tutor, cta accountants, certificate in theory of accounting tutor, cta board exam tutor, ITC tutor
- **Title:** `CTA Tutor — Certificate in Theory of Accounting | ACCE`
- **Meta:** `CTA tutoring across Accounting, Tax, MAF and Auditing. Structured support for the Certificate in Theory of Accounting and the road to CA(SA). Book with ACCE.`
- **H1:** CTA Tutoring (Certificate in Theory of Accounting)
- **H2s:** What CTA is & why it's hard · The four subjects we cover (link each to its subject page) · ITC / board-exam prep · How it works (1:1, group, online) · Results & testimonials (E-E-A-T) · FAQ
- **Schema:** Course + FAQPage · **Links out:** all 4 subject pages, /pgda-tutor · **Note:** this is the strongest existing signal — treat as the flagship hub.

### 4.7 `/pgda-tutor` — PGDA hub
- **Primary:** pgda tutor · **Secondary:** postgraduate diploma in accounting tutor, pgda accounting tutor, unisa pgda tutor
- **Title:** `PGDA Tutor — Postgraduate Diploma in Accounting | ACCE`
- **Meta:** `PGDA tutoring for the Postgraduate Diploma in Accounting — Accounting, Tax, MAF and Auditing support to help you convert to CTA and CA(SA). ACCE Tutors.`
- **H1:** PGDA Tutoring (Postgraduate Diploma in Accounting)
- **H2s:** What PGDA is · Subjects we cover (link to 4 spokes) · PGDA → CTA → CA(SA) pathway · How it works · Why ACCE · FAQ
- **Schema:** Course + FAQPage · **Links out:** all 4 subject pages, /cta-tutor

## 5. Navigation & internal linking changes

- **Navbar** (`src/components/Navbar.tsx`): change `Subjects → /#services` to `Subjects → /subjects`.
  Consider a dropdown: Subjects (4 pages) + Qualifications (CTA, PGDA). Keep About / How It Works /
  Pricing / Contact as anchors for now (Phase 3 can promote them to pages).
- **Homepage `Services.tsx`:** add a "Learn more →" link on each subject card to its page.
- **Homepage:** add a short "Qualifications" mention linking to /cta-tutor and /pgda-tutor.
- **Cross-links:** implement the hub↔spoke matrix in §3 so every new page has 2–4 internal links in and out (this is what carries ranking authority to the spokes).

## 6. Next.js implementation notes (for the build phase)

- **Routes:** add `src/app/{subjects,accounting-tutor,financial-management-tutor,tax-tutor,auditing-tutor,cta-tutor,pgda-tutor}/page.tsx`. Each is a server component exporting `metadata` (mirror the homepage pattern in `src/app/page.tsx`) and rendering `<Navbar/> … <Footer/>` — or add a shared marketing `layout.tsx` so Navbar/Footer aren't repeated.
- **Reuse:** where a page's core content mirrors a homepage section (e.g. Auditing), extract the inner content into a shared component used by both the homepage section and the full page — avoids divergence.
- **Metadata:** set `title`, `description`, `alternates.canonical`, and OpenGraph/Twitter per page (the homepage already does this — copy the shape).
- **Schema:** inject JSON-LD via `<script type="application/ld+json">` (Service / Course / FAQPage). Reuse the FAQ blocks you write for each page.
- **Sitemap:** add all new routes to the existing `src/app/sitemap.ts` (currently present) so they're discoverable.
- **Don't remove** homepage sections — dedicated pages rank; homepage sections convert.

## 7. Release the guides (quick, high-value)

`/guides/groups` (parts 1–7), `/guides/ifrs-15` (1–5), `/guides/ifrs-16` are **already built** but
gated behind a "Coming Soon" badge. Releasing them directly attacks the "thin site" problem — real,
expert content is the best E-E-A-T + long-tail signal ("IFRS 15 revenue", "consolidations groups")
and gives the subject pages authoritative internal links to point at. Recommend releasing (or at
least indexing the finished ones) as part of Phase 1.

## 8. Measurement (via the ClaudeSEO GSC pipeline)

Baseline positions (2026-07-11): accounting tutor **34** · financial management tutor **27** ·
cta tutors **3**. Track each page's primary query monthly through the GSC snapshot pipeline — the
report's **Opportunities** table already surfaces exactly these queries. On publish, submit each
new URL via GSC → URL Inspection → Request Indexing. Success = target queries moving to page 1
and new URLs appearing in the "Top Pages by Search" table (currently only 2 pages).

## 9. Suggested phasing

- **Phase 1 (fastest wins):** `/cta-tutor` (defend & expand p3) + `/accounting-tutor` (biggest volume) + release guides. Update Navbar + sitemap for these.
- **Phase 2:** `/financial-management-tutor`, `/tax-tutor`, `/auditing-tutor`, `/pgda-tutor`, `/subjects` hub; wire the full internal-linking matrix + homepage "Learn more" links.
- **Phase 3:** promote About / How It Works / Pricing / Contact to real pages; add university/geo long-tail pages; add testimonials/results for E-E-A-T; publish more guides.

---
*Anti-pattern guard (carried from the PackX audit): each page must be substantive and
differentiated — real syllabus + exam technique. Templated near-duplicate pages risk Google's
scaled-content-abuse action and would undercut the whole effort.*
