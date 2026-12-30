# millenniumchambers.in

Source for the Millennium Chambers website, served free by GitHub Pages from the `docs/` folder.

## Updating the site

1. Edit or add a page in `content/<url-slug>.md` (first line `# Page title`).
2. Add or update its entry in `pages.json` (SEO title, meta description, page type, optional image).
3. Run `python3 build.py` (needs `pip install markdown`). This regenerates `docs/`, including `sitemap.xml` and `llms.txt`.
4. Commit and push to `main`. GitHub Pages publishes in about a minute.

## Guides for founders

The guides are listed in `GUIDES` in `build.py` and grouped in `GUIDE_CATS`. A new guide needs a line in `GUIDES` and its slug in one category of `GUIDE_CATS` (the build stops if a guide is in no category). The grouping drives the home page section, the footer, the sidebar, the hub page `/startup-legal-guides-india`, the breadcrumb on each guide (Home / Guides / Category / Guide), the `articleSection` in its schema and the `Guides: <category>` sections of `llms.txt`.

## Startup Insights

Each issue is its own page. To add one:

1. Create `content/startup-insights/<YYYY-MM-DD>.md`: first line `# Headline of the issue`, then `## Startup Insights, <date>`, a one-paragraph summary, and the `### Funding Roundup`, `### Regulatory Watch`, `### Founder Takeaway` and `### Sources` sections. End with a link line to all issues and the previous issue.
2. Add `"startup-insights/<YYYY-MM-DD>"` to `pages.json` with `title` (60 characters or fewer), `description`, `"type": "article"` and `"date": "<YYYY-MM-DD>"`.
3. Add one line for the issue at the top of the list in `content/startup-insights.md`. Do not paste the issue itself into that file.

## Law in the News

A daily page on the law behind a trending search, one for India and one for the United States. At most three pages for each country are listed as current. On the third day after its date a page moves to the archive list, "Earlier topics". It is never deleted: its address stays live, so Google and shared links do not reach a missing page.

To add a topic:

1. Create `content/law-in-the-news/<region>-<YYYY-MM-DD>-<short-slug>.md`, where `<region>` is `india` or `us`. First line `# Headline`, then `## Law in the News, India, <date>` (or `United States`), a short opening paragraph that stays visible, then `### What happened`, `### What the law says`, `### What it means for a business or founder`, `### Text of the law` and `### Sources`. End with a link line back to `/law-in-the-news`.
2. Add the slug to `pages.json` with `title` (60 characters or fewer), `description`, `"type": "article"` and `"date"`.
3. In `content/law-in-the-news.md`, add one line at the top of the list under `### India` or `### United States`, in the same form as the Startup Insights list, and delete the line `No topics at present.` in that section.
4. If `"law-in-the-news"` is not yet in `pages.json`, add it (`title`, `description`, `"type": "article"`, `"nav": "Law in the News"`). The menu link appears by itself once it is listed.

A third list, `### India, from the source`, holds pages that reproduce an official text which is free to republish (a judgment, Gazette notification, Act or Bill, committee report, or an official release whose terms allow it). File name `content/law-in-the-news/source-<YYYY-MM-DD>-<short-slug>.md`; sub-title `## Law in the News, From the source, <date>`; sections `### Why people are searching for it`, `### What the document says`, `### The text`, `### Permission to reproduce` and `### Sources`. Same rule of three current pages, then the archive, and the same steps as above.

To archive a topic (Varun's instruction of 30 December 2026; it replaces the earlier rule of deleting pages after three days, including where a task brief still says "remove" or "delete"): in `content/law-in-the-news.md`, cut the topic's line from its country list and paste it, unchanged, at the top of the list under `### Earlier topics`. Keep its content file and its `pages.json` entry. `build.py` then adds the "Earlier topic" note to the page by itself. If a country's list becomes empty, put back `No topics at present.` Do not write in a page that it will be taken down.

If an archived page is found to be wrong, correct it and add `"updated": "<YYYY-MM-DD>"` to its `pages.json` entry. Delete a page only when Varun asks.

`docs/assets/` holds the stylesheet, favicon and images. Photos are from Unsplash, free under the Unsplash License.

## Photo credits (Unsplash License)

- `startup-team-laptops.webp` (startup-lawyer-gurgaon-gurugram): Annie Spratt
- `rupee-notes.webp` (debt-recovery-lawyer-gurgaon): rupixen
- `mobile-payment.webp` (nbfc-fintech-lawyer-gurgaon): Jonas Leupe
- `handshake.webp` (legal-retainer-outside-counsel-startups): Cytonn Photography
- `handshake-table.webp` (india-legal-counsel-foreign-companies): Rock Staar
- `brand-sketches.webp` (trademark-registration-startups-india): Hal Gatewood
- `team-at-work.webp` (esop-startups-india-legal-guide): Cherrydeck
- `padlock-keyboard.webp` (dpdp-act-compliance-startups-india): Towfiqu barbhuiya
- `signing-agreement.webp` (founders-agreement-startups-india): Scott Graham
- `reviewing-documents.webp` (term-sheet-startups-india): Olena Kholina
- `rupee-coins-notes.webp` (msme-delayed-payment-recovery-msmed-act): rupixen
- `scales-of-justice.webp` (reply-to-legal-notice-gurugram): Sasun Bughdaryan
- `papers-and-pen.webp` (business-registrations-licences-india): 2H Media
- `laptop-and-papers.webp` (licences-gurugram-startup-first-90-days): 2H Media
- `spice-market.webp` (fssai-registration-licence-2026-turnover-limits): Caitlin James
- `desk-filings.webp` (mca-filings-after-company-incorporation-india): 2H Media
- `gurgaon-city.webp` (hrera-advocate-gurugram): Richard Khuptong
- `delhi-skyline.webp` (startup-lawyer-delhi): Zoshua Colah
- `office-meeting.webp` (startup-lawyer-noida): Smartworks Coworking
- `cash-in-hand.webp` (cheque-bounce-section-138-guide-businesses): Dileesh Kumar
- `employees-at-desks.webp` (non-compete-clause-india-section-27-startups): Israel Andrade
- `workplace-training.webp` (posh-external-member-internal-committee): Smartworks Coworking
- `robot-hand.webp` (physical-ai-robot-training-data-india-law): Franck V.
- `industrial-robot-arms.webp` (robotics-law-india-robot-makers): Simon Kadula
- `hand-weaving.webp` (textile-law-changes-2026-tsrs-returns): Esha Verma

## Law by Industry

One page for each industry, written for founders in that industry: where they get stuck, the law behind each problem, what must be in place, what other countries are doing, what founders are worried about now, what the industry is asking for, and where the law could do more. One industry is added on each run, in the order of the list below. When every industry on the list has a page, each run instead brings the oldest page up to date.

To add an industry:

1. Create `content/law-by-industry/<industry-slug>.md`. First line `# <title>`, the same words as `title` in `pages.json`: the phrase people type into Google for that industry (for example `BIS Certification for Toys in India: Law, Imports and GST`), then `## Law by Industry, <Industry>, updated <D Month YYYY>`, an opening paragraph that stays visible, a line starting `**In short:**`, then these sections in this order:
   - `### Where founders get stuck`
   - `### The law behind each problem`
   - `### What a business in this industry must have in place`
   - `### What other countries are doing`
   - `### What founders are worried about now`
   - `### What the industry is asking for`
   - `### Where the law could do more`
   - `### Sources`

   End with a link line back to `/law-by-industry`.
2. Add `"law-by-industry/<industry-slug>"` to `pages.json` with `title` (60 characters or fewer), `description` (one sentence), `"type": "article"`, `"date": "<YYYY-MM-DD>"`, an `image` and `image_alt` only if a picture already in `docs/assets/img/` fits, and `related` (two to four existing guides on the same subject, plus three industry pages from the same sector).
3. In `content/law-by-industry.md`, add one line at the top of the sector heading it belongs to, in the same form as the Startup Insights list: `- **[<Industry>](/law-by-industry/<industry-slug>)** (updated <D Month YYYY>). <One sentence on the main problem and the main law.>`
4. If `content/law-by-industry.md` does not exist yet, create it (`# Law by Industry`, `## The law founders run into, one industry at a time`, two short paragraphs on what the pages cover and that they are general information, then the list) and add `"law-by-industry"` to `pages.json` (`title`, `description`, `"type": "article"`, `"nav": "Law by Industry"`). The menu link appears by itself once it is listed.

To bring a page up to date: change the sections that have moved, change the date in the sub-title, in `pages.json` and in the hub line, and keep the hub line under its sector heading. Do not change a page's title or headline when updating it.

Order of industries (take the first one that has no page; a newer instruction from Varun on which industry comes next wins over this order):

1. Textiles, apparel and fashion brands
2. Beauty and personal care (D2C cosmetics)
3. Packaged food, beverages and cloud kitchens
4. Nutraceuticals and health supplements
5. E-commerce sellers and marketplaces
6. Quick commerce and dark stores
7. Home services and gig-work platforms
8. Logistics, courier and last-mile delivery
9. Electric vehicles, batteries and EV fleets
10. Digital lending and NBFCs
11. Payments and fintech
12. SaaS and software exporters
13. Artificial intelligence products
14. Edtech and coaching
15. Healthtech and telemedicine
16. Online pharmacies
17. Medical devices and diagnostics
18. Medical tourism and hospitals serving foreign patients
19. Real estate developers, brokers and proptech
20. Co-working and flexible office operators
21. Online gaming
22. Creators, influencers and digital media
23. Agritech and food processing
24. Drones
25. Space technology
26. Solar and renewable energy
27. Auto components and contract manufacturing
28. Consumer electronics and hardware
29. Staffing, recruitment and HR technology
30. Global capability centres and IT services
31. Travel, hotels and homestays
32. Restaurants, QSR chains and franchising
33. Insurance distribution and insurtech
34. Wealth management and investment advice
35. Crypto and virtual digital assets
36. Ride-hailing and mobility aggregators
37. Jewellery
38. Alcoholic beverages
39. Merchandise exporters and importers
40. Pharmaceutical manufacturing
41. Recycling, waste management and EPR
42. Toys and children's products
43. Furniture and home decor
44. Fitness, wellness and salons
45. Pet care
46. Semiconductors and deep technology
47. Telecom, internet service and IoT devices
48. Private schools, colleges and skilling institutes

Robotics already has two guides (`robotics-law-india-robot-makers`, `physical-ai-robot-training-data-india-law`); link to them where relevant and do not write a third.

## Bar & Bench column picture

The picture beside the column on the home page and the articles page belongs to Bar & Bench. It is loaded from their server with credit and a link (`column_figure()` in `build.py`); do not copy the file into this repo. In a content file, `{{bar-and-bench-column-image}}` on its own line inserts it.

## Visit counting

Google Analytics (G-3J7MX1NHP5) runs under consent mode, so a visitor appears in reports only after allowing analytics cookies. `build.py` sends `contact_whatsapp`, `contact_call` and `contact_form` events, which are key events in Analytics. Opening the site once with `?mc-visits=off` stops counting that browser; `?mc-visits=on` starts it again.
