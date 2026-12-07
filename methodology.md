# Proofr — methodology

**Assignment:** Proofr Tech Internship · Founding Full-Stack Track  
**Product:** Proofr, a local-first startup outreach workspace  
**Research snapshot:** 7 December 2026

## Approach

I read the brief as a small career-discovery problem with a trust problem inside it: a person needs to find a few genuinely relevant startup founders, understand why the connection is plausible, and write a concise introduction they would be comfortable sending themselves. The brief asked for a useful end-to-end sample, not a large scraped database or an unattended sending system.

Proofr moves through the requested workflow: add a candidate profile; find a ranked list of people at Indian tech companies; open a source-linked founder profile; draft and edit an email; save it; and track a draft, sent note, or reply. The initial “Aarav Mehta” record is fictional demo data, shown only to make the first screen explorable. Replace it with your own background before treating the matches or message as personal.

I kept the first version intentionally local-first. A single static page with browser storage has no account setup, API keys, backend bill, or hidden transmission of a CV. The ranking is deterministic and visible: shared profile skills, interests and preferred city contribute to a score, and the card explains the overlap. The copy generator is a small template populated only from the profile and the selected company's description. It is not an LLM, and the editable draft is a prompt for the candidate to review rather than a fact-checking substitute.

I used [Mapped's public workflow page](https://mpped.com/) as the reference point for the sequence of background → ranked people → person profile → reviewable email. I did not sign up for Mapped or pay for it. Proofr adapts that sequence to a small startup-company pool and keeps the candidate in control of every outbound action.

## Data sourcing

The working sample contains **8 Indian tech-company records and 16 public founder records**. I curated them manually for a software builder interested in AI, developer tools, fintech, space technology and consumer products. The selection favors teams with a visible product/engineering problem and a public company page that can ground a first note; it is a starting shortlist, not a claim that every company is early-stage, hiring, or a fit for every candidate.

The seed records cover Sarvam AI, Bolna AI, Skyroot Aerospace, Postman, BrowserStack, Razorpay, Zepto and Juspay. Their company descriptions and founder names are linked from each in-product profile to the company's own page, official profile, investor profile or Y Combinator profile. Sarvam's official page explicitly names its founders and describes its India-focused AI work. The product does not store founder emails. It also does not collect LinkedIn data, scrape websites, or infer that a founder is hiring. The companion `startup-database.csv` provides a compact source register of these same 8 companies and 16 people; stage labels are indicative and should be refreshed before operational use.

For a larger version I would create a reviewed import pipeline from public company directories such as the [Y Combinator India directory](https://www.ycombinator.com/companies/location/india), accelerator demo-day portfolios, official startup sites and company-authored announcements. Each field would carry a source URL, observed-at date, confidence and review state. I would keep an inclusion rubric (India operating presence, a live product, a credible public company source, and relevance to the candidate's stated direction), deduplicate by canonical domain, then refresh stale records and accept corrections. I would follow source terms and robots rules and prefer an approved export or partnership over scraping a site that disallows it.

## Email-finding method

There are **zero founder email addresses in the sample**. During this assignment I did not look up or contact real founders. For a real user, I would start with the company's own contact, team, press and careers pages, then use a professional email-finder against the company's domain only when the person and company are clearly identified. I would prefer a published work address over a guessed pattern. I would record the source, date, confidence and verification result; ambiguous, catch-all and role-based addresses would be flagged for human review, not silently treated as deliverable.

For a low-volume pilot, Hunter's public pricing page lists its Starter plan at **US$34/month with 2,000 credits/month**, and its Email Finder costs one credit per email found; Hunter says finder results are automatically verified. At that plan rate, 1,000 successful founder lookups use half the monthly quota, or about **US$17 of allocated plan capacity per 1,000 found addresses**. The minimum cash outlay to run the workflow for a month is **US$34**, even if fewer than 2,000 credits are used. If finding and verification are separate operations, Hunter lists verification at 0.5 credit, so a conservative manual find-plus-check budget is up to 1.5 credits per successful address (about US$25.50 allocated capacity for 1,000, subject to the plan's included features and actual yield). Unavailable addresses, a paid email-sending service, tax, exchange rate, and staff review are not included. Pricing was checked on 7 December 2026 and can change: [Hunter plans](https://hunter.io/pricing/), [credit rules](https://help.hunter.io/en/articles/11131690-pricing-plans-and-feature-faqs), [verification details](https://help.hunter.io/en/articles/15899247-email-verification-faqs).

“Verified” is a provider's deliverability signal, not a guarantee that a person still uses an address or wants unsolicited contact. I would use the smallest reasonable lookup volume, avoid personal addresses, show provenance and confidence, offer a clear opt-out, and honor a do-not-contact request. I would not automate bulk sending. The assignment itself says not to email real people, so Proofr only drafts and records status locally.

## Matching and personalisation

For this sample, the rank is a plain client-side heuristic: a base score plus points for shared skill tokens, interest tokens and preferred city. The result is capped and each match shows a short “why it might fit” explanation. Search, stage, location and focus-area filters operate on the curated sample. No hidden embedding or model score is involved; the trade-off is clarity and zero model cost over recall and semantic nuance.

Drafts combine a candidate-entered name, role, skills and project with the founder's public name and a sentence derived from the company's public description. They do not invent an email address, shared connection, job opening, product usage or personal anecdote. The draft is editable, saved in the user's browser and labeled as a starting point. Before sending, a person should remove any sentence that does not sound true, check the source again, and choose whether to contact the founder at all.

## Tools and AI used

- HTML, CSS and vanilla JavaScript for a no-build interface and deterministic matching.
- Browser `localStorage` for local profile and outreach persistence; Blob download for CSV export.
- Python's built-in static HTTP server to run the page locally; no npm dependencies.
- Browser and web research for the public reference workflow, company pages and email-provider pricing.
- No generative AI model, paid API, API key, email service or scraping framework is used by the product. The message text is generated by transparent templates.

## Tech stack and architecture

This is a static single-page application: `index.html` defines the views and dialogs; `styles.css` supplies the responsive visual system; `app.js` holds the curated records, matching and draft functions, event handling, and local persistence. Company data is currently a small JavaScript array so an evaluator can inspect every field and source without a database service. The profile is manually entered through a few fields; there is no resume parser. User data remains in the browser origin's local storage. The only routine external resource is Google Fonts, which has local system-font fallbacks.

For a production pilot I would move the company directory to a versioned database, add a source/review workflow, and keep candidate profiles in a secured account-backed store only with explicit consent and deletion/export controls. A small API would mediate public record updates and email-finder calls; secrets would stay server-side. I would add authentication, audit events and rate limits before storing resumes or connecting mailboxes. A send integration would require a separate explicit review/consent step, domain reputation controls and a suppression list.

## Costs

**This prototype costs US$0 to run** on a static host and requires no model or API. A developer can serve it locally with Python 3. Font requests are optional and fall back offline. Static hosting may have provider-specific limits, but there is no application server to maintain.

At small scale, a Hunter Starter subscription is the main researched variable cost: US$34 per month for 2,000 credits at the time checked. That equates to roughly US$17 of included quota per 1,000 successful one-credit Email Finder results, not a claim of a standalone 1,000-contact plan. For 1,000 attempts with a 70% result rate, approximately 700 finder credits would be consumed (about US$11.90 of quota), while the month's minimum subscription remains US$34. Domain research, data review, consent/support work, tax and outreach infrastructure are separate. At larger scale, re-check vendors and negotiate a volume plan; do not project today's unit price indefinitely.

## Limitations and trade-offs

- Eight hand-curated companies are enough to show an end-to-end sample, not to offer broad startup discovery. Some are mature scale-ups; the app does not claim they are hiring.
- Founder names and company descriptions are public-source summaries and can become stale. Each profile links to its source, but there is no refresh or correction queue yet.
- The demo profile is fictional and the scoring is lexical. A candidate must add their own details; scores are directional and not a suitability or hiring prediction.
- There is no CV parser, founder email lookup, verification integration, backend, sign-in, cloud sync, mailbox connection or real email send. Users can still satisfy the profile step by entering a role and a few answers, as the brief allows.
- Local storage is convenient for a prototype but is not encrypted, shared across devices or appropriate for sensitive resume data.
- No automated tests or browser compatibility matrix are included in this assignment prototype. Before production, add unit coverage for scoring and drafts, browser testing, accessibility review and privacy/security review.

I chose these limits to keep the sample inspectable, avoid paid services and protect real people from accidental outreach. The brief explicitly says not to email real founders during the assignment; the interface only supports a local “marked sent” status after the user has sent through an external client.

## Beyond the product (brownie points)

The next product improvement would be a small, high-quality “why this team, why now?” view: role/career page links, public hiring evidence with an observed date, founder background sources, and the candidate's own reason for caring. I would distinguish confirmed evidence from an inferred fit and let the user correct both. A connection map or warm-introduction path should appear only when the candidate supplies a legitimate source for that connection; the system should never fabricate common ground.

To scale the data, I would use source-aware ingestion, domain-level deduplication, freshness jobs, a human review queue and user-submitted corrections. Matching could evolve from transparent weighted features to evaluated semantic retrieval, but the UI should still expose the signals and allow a candidate to say “less like this.” I would measure useful outcomes (profile completion, draft edits, source clicks, user-rated relevance, opt-outs and replies where voluntarily logged), not email opens. I would keep sending user-controlled, low-volume and compliant, with no dark-pattern sequences.

As product owner, I would begin with 10–20 candidate interviews and a narrow segment (for example, early-career software builders seeking India-based AI/product teams), validate that the shortlists and drafts save real research time, then add data only where the observed workflow needs it. The product should help someone make a thoughtful introduction, not maximize message volume.
