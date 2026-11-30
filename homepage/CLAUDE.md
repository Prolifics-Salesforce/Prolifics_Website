# Prolifics website: two home page builds and the website decisions deck

Handoff for any Claude session that picks this up. Read this file first, then README.md.
Last updated 22 November 2026 by the session that built it (Mac Gangumalla's Claude Code).

## What this is

Static HTML builds of a new home page for Prolifics (prolifics.ai today, founded 1978 as JYACC in New York).
Menu items and inner page paths are copied from the reference site https://prolifics-website.vercel.app.

| Build | Preview (noindex) | Builder | Output |
|---|---|---|---|
| Version 1: 48 year hero, editorial | https://prolifics-home-preview.vercel.app | `src/build_home.py` | `dist/` |
| Version 2: Kyndryl pattern, Satya Bolli hero | https://prolifics-home-v2.vercel.app | `src/build_k.py` | `dist-k/` |
| Website decisions deck (5 pages, PDF) | n/a | `deck/build_deck.py` | `deck/out/` |

Both previews redirect inner pages (/services/..., /solutions/..., /about, /contact) to the reference site through
`vercel.json`, so links work on the preview. On the real site the relative paths resolve to the real pages.

## People

- Mac Gangumalla builds this and works through Mani Kona (fractional practice leader). No Lemniscate branding.
- Satya Bolli: Chairman and Managing Director. Chetan: sales head (surname not confirmed, write "Chetan").

## Decisions Mac made (do not reopen)

1. Design: not "Claude default". No navy or blue tint on photos, no generic card grids. Full color photography.
   "Abstract" means realistic, metaphorical photos (pottery, chess, watchmaking, looms, balancing stones),
   never 3D renders or fantasy images.
2. Version 1 hero: the big photo-filled 48 stays, but do not over-emphasize years. No year counters, no giant years.
   The timeline labels are themes (Founded, Dev tools, Integration, Data, Quality, Salesforce, SAP, AI).
3. Client logos: two scrolling rows, evenly spaced and optically sized (`src/logoutil.py`). No "Source:" lines on stats.
4. Case studies on version 1: three featured image cards (Sarvam voice-agents pattern: hovered card widens),
   then six text cards (logo, stat, short detail, "Read the case study"). No images on the six.
5. Version 2: rolling banners (five), real partner logos, Satya's official portrait.
6. Both builds are responsive and checked at 375, 768, 1024, 1440, 1920, 2560 and 3840 px.
7. IBM and SAP credentials (21 Nov 2026, replacing the 20 Nov "stands apart" section): Mac asked not to highlight
   it much. Both home pages carry a quiet "Recognized by IBM and SAP" strip (version 1 after the stats band,
   version 2 after "Who we are"): certifications and accolades only, no big headline, photos, stats or approach
   steps. IBM: Platinum Business Partner, IBM Partner Plus, original watsonx beta partner, 2025 Sustainability
   Award, 2019 Beacon Award (version 1 only; version 2 leaves the awards to its Industry recognition section). SAP:
   Gold Partner through Castaliaz, Center of Excellence, RISE and GROW with SAP.
   Source of every claim: the docstring in `src/standing.py`.
8. Website direction (deck): move off WordPress to this static build; prolifics.com becomes the primary domain
   again (registered 1996), prolifics.ai stays as the AI brand with page-by-page 301s; prolifics.si is taken.
   GCC Conclave in the second or third week of December 2026, 10 to 15 GCC leaders, Satya speaking.
9. Version 1 is approved (22 Nov 2026). Mac felt the black hero took the charm out of it, so `src/palette.css`
   (loaded last) moves the hero to a light warm white ground with the full color 48, keeps the header white,
   and uses the Prolifics navy family (#00184A, #002463) for every dark surface instead of near black.
10. Inner pages for approval before the full revamp (22 Nov 2026), consulting style (KPMG, Bain, BCG): white
   ground, left-hand section titles, breadcrumbs and a sticky in-page nav on every page, navy feature bands.
   Built: /services, /services/salesforce (practice template), /services/agentforce (service detail template
   with sidebar), /industries, /industries/healthcare (industry template). Copy is the reference site's,
   enhanced only with sourced material from content.py (case studies, group firms, engagement models).
   Case study metrics too small to lead a card (WEAK in build_pages.py) show the story instead.
11. Mac's review of /services/salesforce (22 Nov 2026): it read blank and bland, needed clients, more capability depth,
   industries served, and the industry on every case study. Version 2 adds the client logo grid, a sourced "why now"
   band, "what agents change", a nine-service tab explorer, six industry tiles with proof, six named prolifics.ai
   Salesforce stories with industry tags, and a client quote. Data in `src/sf_data.json` (from the GTM microsite).
   Industry photos must be full color: the GTM brochure crops are navy-toned, do not use them.
13. Full site built (22 Nov 2026, Mac: "build the rest"): all 109 reference URLs plus the home page, 110 pages, in
   `src/build_site.py`. Copy comes from `src/ref.json` (`src/extract_ref.py` parses ../ref/*.html, downloaded from
   the reference sitemap). Templates: practice (7, Salesforce stays custom), service detail with sidebar (60+),
   solutions landing and 16 solutions, industries (7, Healthcare stays custom), about, leadership, careers,
   locations, social impact, ESG, partnerships, resources with a filterable case study library, 3 guides, contact.
   Proof comes from `src/cases.py` (published case studies only; metrics only where the case study states them;
   ServiceNow has none by rule). Thin reference pages get the standard approach, FAQ, engagement models and
   practice case studies added. The contact form validates but is not connected (HubSpot embed pending).
   The partnerships copy "Platinum-level partnerships" was replaced: never claim partner tiers beyond IBM's.
14. 23 Nov 2026, Mac: Solutions removed from the site immediately: no nav item, mega menu, home section, footer column,
   related-solution links or /solutions pages. dist/vercel.json redirects /solutions and /solutions/* to /services.
   The SOLUTIONS data stays in content.py, unused.
15. Group company pages (23 Nov 2026): /group plus /group/enable-consulting, /castaliaz, /prolifics-testing,
   /tier-2-consulting, built from each firm's live site (GROUP_PAGES in pages_content.py, sources per claim).
   Partner tiers and certification counts stay out even where a firm's own site states them. Group logos
   (src/brand/group) replace icons wherever the group is listed. Tier 2 Consulting added to GROUP.
16. Client wall by industry (23 Nov 2026): WALL in content.py, Featured plus five industries, up to 11 logos and a
   150+ tile, with a starred note that clientele spans Prolifics and its group companies. "group/..." logos are
   clients published on prolifics-testing.com (src/brand/clients/group/sources.json).
17. Source and builds go to Google Drive from 23 Nov 2026 (Drive replaces GitHub; the GitHub repo is an archive):
   My Drive/Client Decks 2026/Prolifics/Website 2026/Source code (current). Commit locally, do not push.
18. Native lead form (25 Nov 2026) replaces the HubSpot embed on every page: `hs_form()` in build_pages.py, styles in
   pages.css (`.lf`), behavior at the end of pages.js. Fields: first name, last name and work email required; phone,
   company, job title, country, area of interest and message optional. It posts to `/api/lead` (`src/api/lead.js`, a
   Vercel function that build_site.py copies into `dist/api`), which sends the submission to HubSpot from the server
   (authenticated Forms API). No HubSpot script runs in the browser: the tracking script method (non-HubSpot forms)
   was tried on 25 Nov 2026 and dropped because blockers lose leads and it records no consent. Privacy is the priority.
   Vercel needs `HUBSPOT_ACCESS_TOKEN` (service key, `forms` scope) and `HUBSPOT_FORM_ID`; to test locally run
   `node dev_server.js` with the same values in `.env.local` (git ignored); `HUBSPOT_PORTAL_ID` defaults to
   52356695 (Prolifics HubSpot Dev, set the production ID at launch). The other variables are listed at the top of
   lead.js. The function must never log what a visitor typed. Without JavaScript the form posts normally and lands
   on `/thank-you`. Tested in dry-run mode only (`HUBSPOT_DRY_RUN=1`); no live submission has been made.
19. Happenings (26 Nov 2026): menu item between Resources and About Us, `/happenings` and `/happenings/<slug>`.
   All content comes from the HubDB table "Happenings" in HubSpot (Dev portal 52356695, table ID 608654438): marketing
   edits and publishes rows there, the site never needs rebuilding for content. `src/api/_hubdb.js` reads the table
   with `HUBSPOT_ACCESS_TOKEN` (scopes `hubdb.rows.read`, `hubdb.tables.read`; public table access stays off),
   `src/api/happenings.js` serves it to the pages (cached about a minute, Body HTML cleaned on the server), and
   `src/happenings.js` and `src/happenings.css` render it in the browser. Both pages are shells built by
   build_site.py; `dist/vercel.json` rewrites `/happenings/<slug>` to `/happenings/detail`. Rows with status Hidden
   are not shown; Featured first, then by start date, Past last. Registration posts to `/api/lead` with the slug and
   the server looks up that row's form ID. The page heading, intro and layout are in code, not in HubSpot.
20. Resource library (27 Nov 2026, moved to HubSpot 28 Nov 2026): the "Library" section on `/resources` and the
   article page `/resources/article/<slug>` are managed in HubSpot, the same pattern as Events. Two sources become
   one list: the blog "Resources" (ID 228825805709; published posts, one of the tags Blog, News, Case Study or
   Planning Guide, matched by tag name) and the HubDB table `resource_items` (ID 608654483; types One Pager with a
   PDF link and Video with a YouTube link; status published). `src/api/_resources.js` reads both with
   `HUBSPOT_ACCESS_TOKEN` (now also has the `content` scope), caches for five minutes and serves the last good copy
   when HubSpot fails; `src/api/resources.js` filters, searches, pages and cleans the HTML; `src/resources.js` and
   `src/resources.css` render it. Optional overrides: `HUBSPOT_BLOG_ID`, `HUBDB_RESOURCES_TABLE`. The page builds
   and renders with zero items. `dist/vercel.json` rewrites `/resources/article/<slug>` to the one shell. Article
   text is shown as written in HubSpot, so the house rules below are not applied to it. The three planning guides
   and the curated case study cards on the page are still built in code; remove the coded guides once the same
   guides are published in HubSpot, or they will show twice. The first version read prolifics.ai's WordPress
   listing directly; that was replaced.
22. Google Tag Manager (28 Nov 2026): container GTM-P5ZMJ49Q on every page, `GTM_HEAD` and `GTM_BODY` in
   build_home.py (set `GTM_ID` in the environment at build time to change it), used by both page shells. GA4
   (G-4D8HT83ENT) is a tag inside the container: never add a separate gtag snippet. `pages.js` pushes
   `generate_lead` to the dataLayer after a successful form submission, with `form_name` `website_contact` or
   `event_registration` and nothing the visitor typed. Every navigation is a full page load, so no virtual page
   views. There is no cookie consent banner yet.
23. Everything under Resources and Events is HubSpot only, and nothing links off the site (28 Nov 2026).
   - `/resources` has no coded content: the 44 case study cards and the three coded planning guides and their
     pages are gone. Old guide addresses redirect to the same guides in HubSpot (`/resources/article/<slug>`).
   - Posts open at `/resources/article/<slug>`, table rows (one pagers, videos) at `/resources/item/<slug>`. A video
     plays in an embedded player and a file is a Download button; a visitor is never sent to the row's link.
   - `/api/resources` reads every page of published posts, takes the type from the tag, accepts underscores in
     slugs, and is cached about a minute in total (30 s in memory, 30 s at the edge).
   - `src/links.py`: both builders pass every page through `delink()`, which rewrites or removes links to
     prolifics.ai, casestudies.com, prolifics-testing.com and YouTube (rules at the top of that file), then
     `check()` stops the build if any link to prolifics.ai remains. It reads the published slugs from HubSpot once
     per build; without HubSpot the build still works.
   - `/legal-notice`, `/privacy-policy`, `/cookie-policy` are pages on this site, text in `src/legal.json`, copied
     from prolifics.ai on 28 Nov 2026. Legal has not reviewed them. There is no CCPA page (prolifics.ai has none).
   - Case study cards across the site (home, services, industries) are still written in code with their metrics;
     their links now go to the matching HubSpot article or to the case study library.
24. Search engines (28 Nov 2026): the site is open to them (Mouni's decision, for Google Search Console on the
   vercel.app address). Builders no longer add noindex; pass `--noindex` to both to block again. Only the bare page
   shells, `/thank-you` and `/api/*` send noindex (headers in `dist/vercel.json`). `/sitemap.xml` and `/robots.txt`
   come from `src/api/sitemap.js`: built pages (`_paths.json`, written by build_site.py) plus live HubSpot articles,
   items and events, on whatever host the request used. robots.txt must not disallow `/api`: Google needs it to
   render the article and event pages. Search Console is verified through the Tag Manager container.
21. Menu and naming (28 Nov 2026): Resources is a dropdown in the header (`RESOURCES_MENU` in content.py,
   `mega_resources()` in build_home.py) and Happenings sits inside it, renamed Events. Visitors see "Events" and the
   addresses are `/events` and `/events/<slug>`; `/happenings` addresses redirect there. Only the name changed: the
   files (`happenings.js`, `happenings.css`), `/api/happenings` and the HubDB table are still called happenings.
12. Client logos are a static even grid, not a marquee (Mac, 22 Nov 2026, harvey.ai customer wall as the reference):
   `logo_grid()` in build_home.py with `src/logogrid.css`, 6 columns, 4 at tablet, 3 on phones.

25. Merge of the 28 Nov 2026 build (29 Nov 2026, Mouni). A second copy of this project had been built from the 24 Nov code
   and did not have items 18 to 24. Its additions were merged into this one; nothing from items 18 to 24 was removed.
   The decisions behind those additions are items 26 to 30. Where the two copies disagreed, this site's rules won:
   the native lead form stays (the other copy still had the HubSpot embed), nothing links off the site (item 23, so
   the corrected McKesson link and the new Nutrien link land on the case study library like every other case link,
   and the CCPA footer link is gone), search engines stay open (item 24), and no HubSpot script runs in the browser.
26. Light and dark home page (Mac, 28 Nov 2026: "There is a dark 48 years - build one version of home page with dark",
   then "Let's make dark version the main version"; Mouni, 29 Nov 2026: keep the deployed light look and offer dark as
   well). One page, two looks, with a sun and moon switch in the header of the pages that carry the 48 hero (home and
   /uk). Light is the default. The light look is the block of palette.css between `/* @light-hero */` and
   `/* @end-light-hero */`; build_home.page() ships it as its own `<style id="lh">` and dark turns that element off,
   which leaves the original dark hero and header of home.css. The choice is kept in localStorage (`pl-theme`); the
   script in `THEME_INIT` applies it before first paint and the code at the end of home.js wires the buttons.
   `/dark` and `/light` redirect to `/?theme=dark` and `/?theme=light`. Inner pages are always light.
27. UK page and UK GDPR (27 and 28 Nov 2026, Mac: "We need an UK Page ... Also add GDPR compliance stuff"; "UK one
   also keep 48 Years Experience and make add our services"). `src/uk_pages.py` builds /uk in the home page style
   (48 hero with UK copy, UK client strip, stats, practices, offices, FDE, UK group firms, frameworks, UK clients,
   industries, group, data protection, UK form), /uk/privacy-notice and /cookies; the legal copy is in
   `src/legal_content.py` with sources in its docstring. H.hero() and H.page() take parameters for this. Facts: London
   is the UK establishment of Prolifics, Inc. (Companies House BR002404), not a UK company; Prolifics Testing UK
   Limited 03814910; Tier 2 Consulting Limited 04361268. The privacy notice is a DRAFT for Prolifics legal: amber
   "todo" items (ICO registration number, transfer safeguard, retention periods). While any remain, build_site.py
   publishes the page with a draft note, adds noindex (meta tag and header) and leaves it out of the sitemap; the
   28 Nov build refused to build instead. `/cookies` is the cookie policy that matches the banner and is the one the
   footer links to; `/cookie-policy` (item 23, copied from prolifics.ai) is still built but no longer linked.
28. Cookie consent (27 Nov 2026, adapted 29 Nov 2026): `src/consent.js` and `src/consent.css`, on every page through
   build_home's CSS and JS. Accept all and Reject all are equal, the switch defaults off, the choice is kept 180 days in
   the `prolifics_consent` cookie, "Cookie settings" in every footer reopens it, and withdrawing deletes the analytics
   cookies and reloads. This replaces "there is no cookie consent banner yet" in item 22. The 28 Nov version gated the
   HubSpot tracking and chat script; this site runs no HubSpot script, so the one optional category is analytics:
   Google Tag Manager (which carries GA4) is loaded by consent.js only after Accept. GTM_HEAD and GTM_BODY in
   build_home.py are therefore empty and `%GTM_ID%` in consent.js is filled in at build time. Analytics counts only
   visitors who accept. To go back to tracking everyone, restore the two snippets and drop the analytics category.
29. Self-hosted fonts (27 Nov 2026): Inter and Inter Tight in `src/fonts` (Latin and Latin Extended), served from
   /assets/fonts and declared in `src/fonts/fonts.css`, so no page asks Google Fonts for anything.
30. /ai and the SAP page (28 Nov 2026). /ai (`src/ai_page.py`, `src/ai.css`), modeled on persistent.com/ai: "Ground.
   Connect. Prove.", reality check, pillars, layered architecture, trust cards, outcome tabs, an eleven service "What
   we do" section, case studies, why Prolifics, AI partner grid, AI form. Mac: "the ai page seems too agentic", so
   the copy covers the whole AI and data practice. The MIT NANDA 95% figure is cited to Fortune. "AI" is the first
   item in the main menu and the drawer. /services/sap is a custom page (`src/sap_page.py`) in the Salesforce v2
   pattern (Mac: "We need to have SAP capabilities page"): ECC dates from SAP News, SAP Q3 2026 figures from sec.gov,
   a ten service explorer with proof, six industries, published SAP work, delivery path, the Castaliaz story (PR
   Newswire figures), credentials and FAQ. The prolifics.ai "400+ SAP professionals" figure is not used because it
   does not reconcile with Castaliaz's 140+. Also: the McKesson case study is the S/4HANA validation one (99%+ DRE,
   60%+ savings), Nutrien (70% less test execution time) was added to cases.py, "United Kingdom" is in the footer and
   the Locations page has a UK band. `build_site.py --only ai,uk` rebuilds named pages without touching the sitemap
   list or vercel.json.

31. Journey before a form (29 Nov 2026, Mouni), first party, so it works when HubSpot or Tag Manager scripts are
   blocked. With analytics consent only, `journey()` in consent.js adds { path, title, ts } per page view to
   localStorage `plx_journey` (last 30, a repeat of the page just before is skipped) and on the first visit stores
   `plx_first` (landing path, referrer without its query string, utm_source, utm_medium, utm_campaign, time). Paths
   never include the query string. Rejecting or withdrawing consent deletes both keys. pages.js sends both with the
   contact form and every event form (and `context.hutk` when a hubspotutk cookie exists); the list is not cleared on
   submit. `journeyFields()` in api/lead.js checks and trims them and writes the contact properties
   pre_submission_journey ("time | title | path" per line), pages_viewed_before_form, first_page_seen,
   last_resource_viewed (last path under /resources/ or /events/), first_referrer, first_utm_source,
   first_utm_medium and first_utm_campaign. Sandbox only: they are sent only to the portals in `JOURNEY_PORTALS`
   (52356695); add the production Hub ID after creating the properties there. If HubSpot refuses them the lead is
   sent again without them. The eight properties must exist in the portal: the site's token cannot read or create
   properties (no schema scope), so that was not checked from here. The cookie policy and UK privacy notice describe
   the list. The consent rule is for the owner to confirm with legal.

32. Audit follow-up (30 Nov 2026). An outside audit of this build was checked; what it got right and wrong is in the
   corrected copy of that report. Fixed here:
   - Canonical link and Open Graph and Twitter tags on every page: `seo()` and `SITE_URL` in build_home.py. Set
     `SITE_URL` in the environment when the production domain is attached, and rebuild.
   - Security headers on every response: `SECURE` in build_site.py, written to `dist/vercel.json`.
   - Article, item and event pages are rendered on the server: `src/api/page.js`. `/resources/article/<slug>`,
     `/resources/item/<slug>` and `/events/<slug>` are rewritten to it. It fills the page shell (`_shells.json`,
     written by build_site.py) with the title, description, canonical, social tags, Article, VideoObject or Event
     structured data and the full text, and answers 404 for an unknown slug. The page scripts see `data-ssr` and
     leave the content alone. If HubSpot cannot be read the plain shell is served and the script fills it as before.
   - Hero paint: only the first era's photo is in the HTML; the other seven are attached by home.js after load.
     Each hero photo has a phone version ("-s", 1100 px, made by optimize.py) chosen by the CSS at the end of
     palette.css, and the preload is split by screen width. On a phone the first photo is about 180 KB, not 600 KB.
   - /api/lead refuses more than 5 submissions in 10 minutes from one address (in memory per function instance,
     so a brake on bursts, not a guarantee; a shared store or a Vercel firewall rule is the stronger version).
   Still open from that audit: shared CSS and JS are repeated in every page (a trade for no blocking requests); the
   accessibility items Lighthouse flagged (heading order, contrast, list markup) were not re-measured; the same
   posts are public on the HubSpot-hosted blog address; test posts in HubSpot appear in the sitemap; no redirect
   map from the old site; the production domain.

## House rules for everything written

American English. No em or en dashes (builders print a count, it must be 0). No exclamation marks. No pricing.
Every number needs a source (company figures from prolifics.ai; case study metrics from the linked case studies;
deck figures from `deck/research.md`). Real logo files only. Prolifics brand: navy #001F5B, cyan #00AEEF,
Inter Tight and Inter on the web, Arial in decks. Never claim partner tiers, certification counts or a ServiceNow
case study. Satya's quote is from prolifics.ai/leadership; do not invent quotes for other leaders.

## Layout

| Path | What |
|---|---|
| `src/content.py` | All copy and data: menu, practices, solutions, industries, stats, eras, case studies (CASES), partners |
| `src/build_home.py` | Version 1 page builder; also exports header, drawer and footer used by version 2 |
| `src/build_k.py` | Version 2 page builder (hero banners, recognition, stories, people, partners, FAQ) |
| `src/home.css`, `src/home-v4.css` | Version 1 styles (v4 file holds logos, sprint ruler, case studies, responsive pass) |
| `src/k.css`, `src/k-hero.css` | Version 2 styles (k-hero holds the rolling banner, partner logos, responsive pass) |
| `src/home.js`, `src/k.js` | Behavior: mega menus, 48 hero, practice rows, case study cards, banners, counters |
| `src/standing.py`, `src/standing.css` | IBM and SAP credentials strip, shared by both versions |
| `src/palette.css` | Light hero and navy dark surfaces for version 1 and the inner pages (22 Nov 2026); the light and dark switch |
| `src/ai_page.py`, `src/ai.css`, `src/sap_page.py` | The /ai page and the SAP capabilities page (item 30) |
| `src/uk_pages.py`, `src/legal_content.py` | /uk, the UK privacy notice and the cookie policy (item 27) |
| `src/consent.js`, `src/consent.css` | Cookie banner and settings dialog; loads Tag Manager after consent (item 28) |
| `src/fonts/` | Self-hosted Inter and Inter Tight (item 29) |
| `src/build_pages.py`, `src/pages_content.py` | Inner pages: builder and copy (sources in the docstring) |
| `src/pages.css`, `src/pages.js` | Inner page styles; scroll spy for the sub navigation and sidebar |
| `src/optimize.py` | Ships only the photos a page uses, as WebP sized per use |
| `src/logoutil.py` | Trims PNG logo margins, recolors white-only SVGs, optically balanced logo sizes |
| `src/icons.py` | Prolifics line icon set |
| `src/img2/` | Photography (Unsplash, free license). Source page for every file: `src/img2-sources.json` |
| `src/people/` | Official leadership photos from prolifics.ai/leadership (two files are unnamed: do not label them) |
| `src/partners/` | Partner logos; `sources.json` lists where each came from; `raw/` holds the originals |
| `src/brand/` | Prolifics logos, favicon, client logos (`clients/logos.json` lists sources) |
| `deck/` | Decisions deck builder, research with sources, screenshots, PDF |

## Build

Requirements: Python 3.9+, Pillow, beautifulsoup4 (the UK page reads the reference locations page), Google Chrome
(only for the deck PDF), Vercel CLI for deploys.

```
python3 src/build_home.py      # version 1 into dist/   (add --final to drop the noindex meta tag)
python3 src/build_k.py         # version 2 into dist-k/ (add --final to drop noindex)
python3 deck/build_deck.py     # deck PDF into deck/out/
python3 src/build_site.py      # all inner pages into dist/ (run after build_home.py, which wipes dist/)
python3 src/extract_ref.py     # only when the reference site changes: re-download ../ref/*.html first
```
Each builder prints byte size and the dash and exclamation counts. Both must be 0.

## Deploy and share

```
cd dist && vercel deploy --prod --yes --name prolifics-home-preview
cd dist-k && vercel deploy --prod --yes --name prolifics-home-v2
```
Both carry X-Robots-Tag noindex. Source code lives on GitHub (from 20 Nov 2026): private repo
git@github.com:lemniscate-growth-hq/prolifics-website.git, remote `origin`, push over SSH. Commit and push after
changes. Drive gets packages and decks only (My Drive/Client Decks 2026/Prolifics), not the source.
Do not email Mac about builds.

## Gotchas

- The class name `dt` is used by the mobile drawer. Version 2 banner dots are `kdot`. Do not reuse `dt`.
- Hero portrait and circle on version 2 live in one `.sat-wrap` anchored to the content column. Do not position
  them against the viewport, it breaks on wide screens.
- Headless Chrome screenshots freeze CSS transitions and counters mid-way; check numbers in a real browser.
- Lazy-loaded images do not load in headless iframe captures; blank tiles there are not bugs.

## Open items

- More photos of Satya Bolli (stage, events) would strengthen version 2; prolifics.ai has only one portrait.
- Every page is built; `dist/vercel.json` has no redirects any more, only the noindex header.
- HubSpot forms (22 Nov 2026): 10 forms in the Prolifics portal 8077126 named "Website 2026: <practice>" (AI and Data,
  FDE AI Engineering, Salesforce, ServiceNow, SAP and ERP, Application and Cloud, Business Transformation, Quality
  Engineering, Solutions, General Contact), cloned from "Prolifics new contact form" and restyled for white pages.
  IDs live in FORMS in build_pages.py; build_site.py picks the form per page path. The original form's settings were
  kept: no reCAPTCHA, and "Create new contacts for email addresses" is off (flagged to Mac).
  The Claude HubSpot connector is the Aavenir portal and cannot write forms: edit Prolifics forms in the Chrome
  profile signed in to Prolifics Global (Browser 2).
- HubSpot form embed codes and GA4 for the launch.
- Mobile PageSpeed scores (the public API was rate limited on 19 Nov 2026).
- Conclave date, city and venue. Satya's speaker slot and the run of show are proposals.
- Intealth logo file is the "ECFMG, a Division of Intealth" version.
