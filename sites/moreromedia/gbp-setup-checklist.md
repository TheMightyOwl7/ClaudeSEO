# Google Business Profile — Setup Checklist (Morero Media)

**Client:** Juvane Moonsami (photography) · **Site:** https://moreromedia.co.za
**Business type:** Service-Area Business (SAB) — Durban + KwaZulu-Natal
**Created:** 2026-07-11 · Owner of this doc: Luke @ Vertere Labs

> Context: Tier 3 of the 2026-07-11 baseline SEO assessment. GBP + Instagram + reviews
> are the realistic month-1 lead engine while on-site SEO compounds. Start verification
> EARLY (can take 1–2 weeks).

---

## Ownership model (decide first)

- **Recommended:** create under **Juvane's own Google account** (he = Owner), then he adds
  **Luke as Manager** (Settings → People & access → Add → Manager). Manager edits everything
  except delete/transfer. Keeps his business identity his.
- **Faster for proof-of-value:** Luke creates it (Luke = Owner), get it live, **transfer
  primary ownership to Juvane later**. Fine short-term — just don't skip the transfer.
- **Hard rule:** ONE profile only. Duplicates get suppressed and are painful to merge.

---

## Do I need an exact physical location?

**Yes — for verification, but NO it won't be shown publicly.**

- As a Service-Area Business, Google still requires a **real street address** during setup to
  verify the business exists (his home or studio address is fine).
- When asked *"Do you want to add a location customers can visit?"* → **No** (unless he has a
  public studio with signage + set hours). This **hides** the address from the public listing.
- You then set **service areas** (Durban, Umhlanga, Ballito, etc.) instead of a pinned storefront.
- Do NOT invent or use a fake address / virtual office — that's a guideline violation and a
  common suspension cause. Use his actual address, just keep it hidden.

---

## 1. Create & claim
- [ ] google.com/business → sign in with the intended **Owner** account (ideally Juvane's).
- [ ] Business name: **Morero Media** exactly as on the site — NO keyword stuffing
      ("Morero Media Durban Photographer" = violation risk).
- [ ] Search first to confirm no existing/duplicate listing to claim.

## 2. Business type — Service-Area Business
- [ ] "Add a location customers can visit?" → **No** (unless public studio exists).
- [ ] Enter his **real address** for verification (kept hidden — see section above).
- [ ] Service areas: Durban + KZN towns (Umhlanga, Ballito, Pinetown, Westville,
      Pietermaritzburg, etc.). Matches the site's "Durban + KZN" scope.

## 3. Category & attributes
- [ ] **Primary category: `Photographer`** (or `Commercial photographer` if offered — pick the
      one closest to his money service).
- [ ] Additional: `Photography studio`, `Wedding photographer`, `Portrait studio` — only ones
      he genuinely does (couples + brand).
- [ ] Attributes: "Online appointments"; "Identifies as Black-owned" if he qualifies + wants it
      (real discovery signal in SA); others as applicable.

## 4. Core info — must match the website exactly (NAP consistency)
- [ ] Phone: same number as the site.
- [ ] Website: **https://moreromedia.co.za**
- [ ] Hours: realistic contact hours or "by appointment".
- [ ] **Description (750 chars max):** draft —
  > Morero Media is a Durban-based photography studio led by Juvane Moonsami, specialising in
  > commercial, fashion and lifestyle photography across KwaZulu-Natal and South Africa. From
  > brand campaigns and product shoots to editorial and couples sessions, Morero Media delivers
  > striking, story-driven imagery. Past work includes campaigns for Edgars and Woolworths.
  > Book a shoot in Durban or across KZN.

## 5. Photos & branding (a photographer's GBP lives or dies on image quality)
- [ ] Logo (square) + cover photo (landscape hero).
- [ ] 10–20 of his best REAL shots (once available).
- [ ] A couple of him working (owner/team feel).
- [ ] Name files descriptively before upload.

## 6. Services / products
- [ ] Services w/ short keyword descriptions: Commercial, Fashion, Product, Lifestyle,
      Editorial, Couples/Engagement.
- [ ] Optionally add "Products" as visual service cards (nice gallery for photographers).

## 7. Verification (budget time)
- [ ] Complete Google's prompt — in SA usually **video verification** (walkthrough of
      equipment/branding/location) or postcard.
- [ ] Takes a few days to ~2 weeks. Nothing public until verified — **start early**.

## 8. After it's live (ongoing lead engine)
- [ ] **Reviews** — biggest local lever. Get 5+ genuine reviews fast (past clients, collaborators,
      Edgars/Woolworths contacts). Grab the review short-link → add a "Leave a review" button to
      the site + email signature.
- [ ] **Google Posts** 1×/week (recent shoot / BTS) — activity is a ranking signal.
- [ ] **Q&A** — seed + answer 2–3 common questions ("Do you shoot outside Durban?",
      "Commercial + couples?").
- [ ] **UTM the website link** so GBP traffic shows in the pipeline analytics.
- [ ] Add **Bing Places** (same info, ~10 min, meaningful extra SA reach).

---

## Wire-back into the site (once live)
- [ ] Add the GBP profile URL to the JSON-LD `sameAs` array in
      `src/components/seo/StructuredData.tsx` (currently Instagram only).
- [ ] Add a "Leave a Review" button using the GBP review short-link.

## Blockers needing Juvane
- Real photos (section 5) and real client review contacts (section 8) — both require his time.
- The listing can go live and start verifying now with the basics; photos + reviews follow.
