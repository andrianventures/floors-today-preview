# Floors Today — independent booking-site concept

Public static preview for a proposed Webflow build. **Not affiliated with or approved by Floors Today, LLC.** This is a design and interaction study only; it does not create appointments, submit leads, call a phone, track visitors, or install pixels. Never use it to collect real customer information.

## Scope

23 pages generated from `build.py` into `docs/`: 7 core pages, 4 product pages, 6 illustrative area pages, booking and confirmation pages, 2 menu-free ad landing pages, and privacy/SMS draft pages. The brief calls this “about 21,” but its enumerated page groups total **23**. Preview has `noindex,nofollow` and `robots.txt` disallowing indexing. The sitemap is a route inventory, not a request to index this preview.

Designed from the Firefly trade-site structure (sticky header, strong service CTA, split photo hero, mobile action hierarchy) and transformed for this offer-first flooring booking flow. Original layout and draft text; no copy or imagery taken from the named competitor references. Placeholder monogram stands in for the owner’s brand kit. Interior stock photographs, not Floors Today jobs, sourced from Unsplash image URLs `photo-1600607687939-ce8a6c25118c` and `photo-1600607687920-4e2a09cf159d` (verify image licensing/approval before official use). No authentic before/after pairs were supplied; the photos are explicitly captioned as illustrative inspiration.

## Demo interaction

Two-step form has labeled name, mobile, email, address, ZIP, product interest, room count, and home-year controls. Hidden page URL, UTM source/medium/campaign, fbclid, UTC timestamp and consent-version fields are populated in browser. Sample ZIP allowlist gates progress and explains that the owner’s real list is pending. Checkbox defaults unchecked; wording is explicitly a **demo acknowledgment, not legally valid SMS or marketing consent**. Submitting displays a local-only summary and says no lead was sent; the confirmation page is never reached by this demo. No phone number has been invented.

## Production gap — pass/fail items not yet fulfilled

Build the actual Webflow site **inside the client’s workspace from day one**. Install their approved logo, copy, before/after photos, ZIP list, phone number, consent text/version and legal policies. Send a server-side or native event-driven form submission to their Zapier Catch Hook → Floorzap; never expose a writable Zapier webhook publicly in this GitHub Pages preview. Log the exact consent copy/version, UTC time, IP from the trusted server/proxy (not client-side JS), source URL/UTMs/fbclid and delivery status. Make Zapier retry/error handling observable and verify owner-phone delivery under 60 seconds with a timed synthetic test; a Webflow form success state alone is not confirmation. If a calendar booking is distinct from a lead, fire `Schedule`/booked-appointment conversion only after actual appointment confirmation, with browser/server event-ID deduplication. Implement Meta Pixel/CAPI, GA4/GTM in client-owned accounts with consent handling and test events; reserve source-based phone swap. Measure mobile LCP on the published site, target <2.5s, audit accessibility, add final-domain canonicals/sitemap and Search Console, record owner editing handoff, include 30 days of fixes. None of those tests can be claimed against this static preview.

The source site references are https://refloor.com/ and https://thelvppros.com/; they informed the general offer-led flow and local conversational tone, not reused creative.

## Build and preview

```sh
python3 build.py
python3 -m http.server 8765 --directory docs
```

GitHub Pages serves the `main` branch `/docs`. Static preview ownership is Andrian Ventures; the **production site, domain, Webflow billing, Zapier, Floorzap, Google, and Meta accounts must belong to Floors Today, LLC**. This preview repo is not the client’s official site or a substitute for the paid Webflow test.
