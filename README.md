# millenniumchambers.in

Source for the Millennium Chambers website, served free by GitHub Pages from the `docs/` folder.

## Updating the site

1. Edit or add a page in `content/<url-slug>.md` (first line `# Page title`).
2. Add or update its entry in `pages.json` (SEO title, meta description, page type, optional image).
3. Run `python3 build.py` (needs `pip install markdown`). This regenerates `docs/`, including `sitemap.xml` and `llms.txt`.
4. Commit and push to `main`. GitHub Pages publishes in about a minute.

## Startup Insights

Each issue is its own page. To add one:

1. Create `content/startup-insights/<YYYY-MM-DD>.md`: first line `# Headline of the issue`, then `## Startup Insights, <date>`, a one-paragraph summary, and the `### Funding Roundup`, `### Regulatory Watch`, `### Founder Takeaway` and `### Sources` sections. End with a link line to all issues and the previous issue.
2. Add `"startup-insights/<YYYY-MM-DD>"` to `pages.json` with `title` (60 characters or fewer), `description`, `"type": "article"` and `"date": "<YYYY-MM-DD>"`.
3. Add one line for the issue at the top of the list in `content/startup-insights.md`. Do not paste the issue itself into that file.

## Law in the News

A daily page on the law behind a trending search, one for India and one for the United States. At most three pages for each country; a page is removed on the third day after its date.

To add a topic:

1. Create `content/law-in-the-news/<region>-<YYYY-MM-DD>-<short-slug>.md`, where `<region>` is `india` or `us`. First line `# Headline`, then `## Law in the News, India, <date>` (or `United States`), a short opening paragraph that stays visible, then `### What happened`, `### What the law says`, `### What it means for a business or founder`, `### Text of the law` and `### Sources`. End with a link line back to `/law-in-the-news`.
2. Add the slug to `pages.json` with `title` (60 characters or fewer), `description`, `"type": "article"` and `"date"`.
3. In `content/law-in-the-news.md`, add one line at the top of the list under `### India` or `### United States`, in the same form as the Startup Insights list, and delete the line `No topics at present.` in that section.
4. If `"law-in-the-news"` is not yet in `pages.json`, add it (`title`, `description`, `"type": "article"`, `"nav": "Law in the News"`). The menu link appears by itself once it is listed.

A third list, `### India, from the source`, holds pages that reproduce an official text which is free to republish (a judgment, Gazette notification, Act or Bill, committee report, or an official release whose terms allow it). File name `content/law-in-the-news/source-<YYYY-MM-DD>-<short-slug>.md`; sub-title `## Law in the News, From the source, <date>`; sections `### Why people are searching for it`, `### What the document says`, `### The text`, `### Permission to reproduce` and `### Sources`. Same three-page, three-day rule and the same steps as above.

To remove a topic: delete its content file, its `pages.json` entry and its line in `content/law-in-the-news.md`; search `content/` and `pages.json` (`related` lists) for its slug and remove any other link to it. If a country's list becomes empty, put back `No topics at present.`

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

## Bar & Bench column picture

The picture beside the column on the home page and the articles page belongs to Bar & Bench. It is loaded from their server with credit and a link (`column_figure()` in `build.py`); do not copy the file into this repo. In a content file, `{{bar-and-bench-column-image}}` on its own line inserts it.

## Visit counting

Google Analytics (G-3J7MX1NHP5) runs under consent mode, so a visitor appears in reports only after allowing analytics cookies. `build.py` sends `contact_whatsapp`, `contact_call` and `contact_form` events, which are key events in Analytics. Opening the site once with `?mc-visits=off` stops counting that browser; `?mc-visits=on` starts it again.
