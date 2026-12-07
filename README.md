# Proofr — thoughtful outreach, made personal

A small, local-first cold-emailing workflow for people exploring Indian tech startups. Proofr turns a candidate profile into explainable company matches, gives each founder a sourced profile, and prepares an editable first note. It never sends an email.

## Run it

No package installation, API key, account or build step is needed. From this folder, start a local static server:

```powershell
python -m http.server 4173
```

Then open [http://localhost:4173](http://localhost:4173). Python 3 is the only prerequisite. The page uses Google Fonts when online and falls back to system fonts offline.

## Try the full workflow

1. Select **Add your profile** and enter your own role, skills, interests and one project. The initial Aarav Mehta profile is fictional demo data; it is not the submitter's profile.
2. Search or filter the eight curated company records. Match scores and explanations are computed in the browser from profile/company text overlap and preferred location; they are deliberately transparent heuristics, not an AI prediction.
3. Open a team profile and follow the source link to the company's public information.
4. Choose **Write a thoughtful note**, edit the subject and message, and save the draft.
5. In **Outreach**, reopen drafts, mark a note sent after sending it yourself outside Proofr, record a reply, or export a CSV.

All profile and outreach data is stored in this browser's `localStorage`. Use the same browser and origin to retain it. Clear site data to reset the prototype. Do not enter sensitive information.

## What's included

- `index.html`, `styles.css`, `app.js`: zero-build responsive single-page product.
- `methodology.md`: the separate methodology document in Google Docs-ready form. Copy it into a Google Doc and set access to “Anyone with the link” before submitting.
- `submission-note.md`: short database and email-finding summary ready to paste into the submission form.
- Eight manually curated startup records and 16 public founder profiles are embedded in `app.js`; `startup-database.csv` is the companion source register. Each company profile has a public source link. The seed does not contain email addresses or claim current hiring status. Funding-stage labels are indicative and may be stale.

## Scope and safety

Drafts are generated from the candidate's own profile and the selected company's public description. No LLM or external API is called. There is no email account connection, email lookup, verification, send, open tracking, or background network request. The “Mark sent” control only updates the local log after the user sends through their own email client. The assignment's prohibition on emailing real founders during the exercise is respected.

This is a product prototype, not a production contact database. The data is small, manually maintained and intended to demonstrate the workflow. See `methodology.md` for sourcing, email research, architecture, costs and limitations.

## Submission packaging

The source and Google Docs-ready methodology are complete in this folder. To submit the separate links requested in the brief, publish this folder to a GitHub repository and paste `methodology.md` into a link-accessible Google Doc. A hosted product link requires static hosting; the app is compatible with GitHub Pages, Netlify Drop, Cloudflare Pages or another static host. Add the resulting URLs to the assignment form.
