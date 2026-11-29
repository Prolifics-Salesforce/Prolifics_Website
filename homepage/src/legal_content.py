# -*- coding: utf-8 -*-
"""UK privacy notice and cookie policy (27 Nov 2026). DRAFT for review by Prolifics legal before launch.
Facts and where they come from:
- Prolifics, Inc. is incorporated in New York; its UK establishment "PROLIFICS" is BR002404 at 1 Giltspur Street, London EC1A 9DD
  (Companies House BR002404 and FC017916). There is no UK limited company for the London office.
- Prolifics Testing UK Limited, 03814910, 3 Penta Court, Station Road, Borehamwood, Hertfordshire WD6 1SL (Companies House).
- Tier 2 Consulting Limited, 04361268, Suite S14 The Business and Technology Centre, Bessemer Drive, Stevenage SG1 2DX (Companies House).
- Privacy contact us-privacy@prolifics.com and a Data Protection Officer: the current prolifics.ai privacy policy (effective 28 Nov 2025).
- HubSpot cookie names, categories and durations: HubSpot knowledge base, updated 9 Sep 2026.
- Consent rules: ICO storage and access guidance (finalised 29 Apr 2026). Complaints process: DUAA 2025, in force 19 Jun 2026 (ICO news).
- Rights list: ICO individual rights guidance. One month to respond, extendable by two months: UK GDPR Article 12(3).
TODO markers (class "todo"): while any remain, build_site.py publishes the page with a draft note and keeps it out of search engines.
29 Nov 2026, merged into the deployed site: the cookie and analytics wording now matches that site. Forms post to this site and are
sent on to HubSpot from the server, no HubSpot script or chat runs in the browser, and the one optional tag is Google Analytics 4
through Google Tag Manager (cookie names and lifetimes: Google's "GA4 cookie usage" documentation). Still a draft for legal."""

TODO = lambda t: '<span class="todo">%s</span>' % t
UPDATED = "29 November 2026"
EMAIL = "us-privacy@prolifics.com"
ICO_COMPLAIN = "https://ico.org.uk/make-a-complaint/"
ICO_RIGHTS = "https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/"
HS_COOKIES = "https://knowledge.hubspot.com/privacy-and-consent/what-cookies-does-hubspot-set-in-a-visitor-s-browser"

def tbl(head, rows):
    return ('<div class="tbl"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % ("".join("<th>%s</th>" % h for h in head), "".join("<tr>%s</tr>" % "".join(("<th scope=\"row\">%s</th>" if i == 0 else "<td>%s</td>") % c for i, c in enumerate(r)) for r in rows)))
dots = lambda items: '<ul class="dots">%s</ul>' % "".join("<li>%s</li>" % i for i in items)

PRIVACY = [
 ("who", "Who we are", """<p>This notice explains how Prolifics handles personal data about people in the United Kingdom who use this website, contact us, come to our events, or work with us as clients, partners and suppliers. It applies UK data protection law: the UK GDPR and the Data Protection Act 2018. It adds to the global <a href="https://prolifics.ai/privacy-policy" rel="noopener">Prolifics privacy policy</a>.</p>
<p>The controller is <b>Prolifics, Inc.</b>, a company incorporated in New York, USA, which works in the UK through its UK establishment, registered at Companies House as Prolifics (BR002404), at 1 Giltspur Street, London EC1A 9DD. ICO registration number: """ + TODO("to add from the ICO register") + """.</p>
<p>Two UK companies in the Prolifics group run their own services and are controllers for their own clients and enquiries: <b>Prolifics Testing UK Limited</b> (company 03814910), 3 Penta Court, Station Road, Borehamwood WD6 1SL, and <b>Tier 2 Consulting Limited</b> (company 04361268), Suite S14, The Business and Technology Centre, Bessemer Drive, Stevenage SG1 2DX. If we pass your enquiry to one of them, they will handle it as a controller too.</p>"""),
 ("contact", "How to contact us", """<p>For anything about your personal data, including using your rights, email <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a> or write to the Data Protection Officer, Prolifics, 1 Giltspur Street, London EC1A 9DD. Our Data Protection Officer can be reached the same way.</p>"""),
 ("collect", "What we collect and where it comes from", tbl(["What", "Examples", "Where it comes from"], [
    ("Enquiries", "Name, work email, phone, company, job title, country, your message and the page you used", "You, through our forms, email or phone"),
    ("Website use", "Pages viewed, time of visit, device and browser, approximate location from your IP address", "Google Analytics cookies, only if you accept them. Our hosting provider keeps short server logs for security"),
    ("Pages viewed before an enquiry", "The pages you viewed on this site, your first page, the site that referred you and campaign tags", "A list kept in your own browser, only if you accept analytics cookies. It reaches us only if you then send a form, and is stored with your enquiry"),
    ("Business contacts", "Name, job title, employer, work email and phone", "You, your organization, events, and public professional sources such as company websites, professional networks and business data providers"),
    ("Events", "Registration details, attendance and dietary needs", "You, when you accept an invitation"),
    ("Clients, partners and suppliers", "Contact details of your staff, project communications, contract and invoice details", "You and your organization"),
    ("Job applicants", "CV, work history, qualifications, right to work and interview notes", "You, through our recruitment system, and referees you name"),
 ]) + "<p>Dietary needs can reveal health or religious beliefs. We ask for them only to cater for you at an event, with your explicit consent, and delete them after the event.</p>"),
 ("why", "Why we use it and our lawful basis", tbl(["Purpose", "Lawful basis under UK GDPR"], [
    ("Answer your enquiry and arrange meetings", "Legitimate interests in responding to people who contact us, or steps you ask for before a contract"),
    ("Deliver work for clients and manage suppliers and partners", "Contract with your organization, and our legitimate interests in running those relationships"),
    ("Send business news, insights and event invitations to work email addresses", "Legitimate interests, with an opt out in every message. Where the law requires consent, for example for sole traders, we ask first"),
    ("Invite people to events and run them", "Legitimate interests. Dietary needs: explicit consent"),
    ("Understand how the site is used", "Consent, given through the cookie settings and withdrawn at any time"),
    ("Keep the site and our systems secure", "Legitimate interests in protecting our services and the people who use them"),
    ("Recruit", "Steps you ask for before an employment contract, and legitimate interests in hiring well"),
    ("Meet legal, tax and accounting duties, and defend legal claims", "Legal obligation, and legitimate interests in defending claims"),
 ]) + "<p>Where we rely on legitimate interests, we have weighed them against your rights. You can ask us for that assessment and object at any time.</p>"),
 ("marketing", "Marketing", """<p>We send business to business messages about our services, insights and events to people at organizations we work with or think may benefit. Every email has an unsubscribe link, and you can also email us to stop. When you opt out we keep your email address on a suppression list only so that we do not contact you again. We do not sell personal data.</p>"""),
 ("share", "Who we share it with", dots([
    "Prolifics group companies, including Prolifics, Inc. in the US, our delivery teams in India, Prolifics Testing UK Limited and Tier 2 Consulting Limited, when they help answer your enquiry or deliver work",
    "Service providers who act on our instructions: HubSpot (CRM and email, which receives the enquiries you send through our forms), Google (website analytics, only if you accept analytics cookies), our website hosting provider, our recruitment system provider, and IT and security providers",
    "Event venues, only the names and dietary needs they need to host you",
    "Professional advisers such as lawyers, auditors and insurers",
    "Regulators, courts and law enforcement, when the law requires it",
    "A buyer or investor, under confidentiality, if all or part of our business is sold or reorganized",
 ])),
 ("transfers", "Transfers outside the UK", """<p>Prolifics is headquartered in the US and has delivery teams in India, and HubSpot and Google store data in the US. When personal data leaves the UK we protect it in one of the ways UK law allows: a country covered by UK adequacy regulations, including the UK extension to the EU-US Data Privacy Framework for certified US organizations, or the ICO's International Data Transfer Agreement or the UK Addendum to the EU standard contractual clauses. """ + TODO("Confirm with Prolifics legal which safeguard covers transfers to Prolifics, Inc. and to India") + """ You can ask us for a copy of the safeguards we use.</p>"""),
 ("keep", "How long we keep it", tbl(["Data", "How long"], [
    ("Enquiries that do not lead to work", "2 years from our last contact"),
    ("Business contacts for marketing", "Until you opt out, or 3 years after you last engaged with us"),
    ("Opt out suppression list", "For as long as we send marketing, so we can honor your choice"),
    ("Client, partner and supplier records", "The length of the relationship plus 6 years, the limitation period for contract claims"),
    ("Event records", "12 months after the event. Dietary needs are deleted after the event"),
    ("Job applications", "12 months after the role is filled, unless you agree to a longer period"),
    ("Cookie data", "As listed in the cookie policy"),
 ]) + "<p>" + TODO("Proposed periods: confirm with Prolifics legal") + "</p>"),
 ("rights", "Your rights", """<p>Under UK data protection law you have the right to be informed, to access your data, to have it corrected, erased or restricted, to data portability, to object, including an absolute right to object to direct marketing, and rights about automated decision making. Where we rely on consent you can withdraw it at any time. The <a href=\"""" + ICO_RIGHTS + """\" rel="noopener">ICO explains each right</a>.</p>
<p>To use a right, email <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>. It is free in most cases. We may ask you to confirm your identity. We reply within one month, or tell you within that month if a complex request needs up to two more.</p>"""),
 ("complain", "Complaints", """<p>If you are unhappy with how we have handled your data, please tell us first at <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>. We acknowledge complaints within 30 days and tell you what we are doing about them.</p>
<p>You can also complain to the Information Commissioner's Office, the UK regulator, at <a href=\"""" + ICO_COMPLAIN + """\" rel="noopener">ico.org.uk/make-a-complaint</a>.</p>"""),
 ("auto", "Automated decisions", "<p>We do not make decisions about you that have legal or similarly significant effects using only automated means.</p>"),
 ("security", "Security", "<p>We protect personal data with access controls, encryption in transit, staff confidentiality duties and contracts that bind our service providers to the same standards. Prolifics Testing UK Limited is certified to ISO 27001.</p>"),
 ("children", "Children", "<p>Our services are for businesses and public bodies. We do not knowingly collect personal data from children.</p>"),
 ("changes", "Changes to this notice", "<p>We update this notice when our practices or the law change, and show the date at the top. If a change matters to you, we will tell you directly where we can.</p>"),
]

COOKIES_TABLE = [
    ("prolifics_consent", "Prolifics", "Strictly necessary", "Remembers your cookie choices so we do not ask on every page", "180 days", "When you make a choice"),
    ("pl-theme (browser storage, not a cookie)", "Prolifics", "Strictly necessary", "Remembers whether you chose the light or the dark version of the page", "Until you clear it", "When you use the light and dark switch"),
    ("plx_journey, plx_first (browser storage, not cookies)", "Prolifics", "Analytics", "Keep a list of the pages you viewed on this site (up to 30) and how you first arrived: first page, the site that referred you and campaign tags. Kept in your browser only, and sent to us with a form if you submit one", "Until you withdraw consent or clear it", "Only if you accept analytics"),
    ("_ga", "Google Analytics", "Analytics", "Tells one visitor from another, to count visitors and visits", "2 years", "Only if you accept analytics"),
    ("_ga_&lt;ID&gt;", "Google Analytics", "Analytics", "Keeps the state of the current visit", "2 years", "Only if you accept analytics"),
]

COOKIES = [
 ("about", "About cookies", """<p>Cookies are small files a website stores in your browser. Similar technologies, such as local storage and tracking scripts, are covered by this policy too. UK law, the Privacy and Electronic Communications Regulations, lets us set cookies the site needs without asking, and requires your consent for the rest.</p>
<p>This policy covers every page of this website. It is published by Prolifics, Inc., London establishment, 1 Giltspur Street, London EC1A 9DD.</p>"""),
 ("choices", "Your choices", """<p>When you first visit, a banner asks you to accept or reject optional cookies. Accept all and Reject all are equally easy, and nothing optional is set until you choose. Manage choices lets you turn analytics on or off. The switch is off until you turn it on.</p>
<p>You can change your mind at any time with <button type="button" class="lnk" data-cookie-settings>Cookie settings</button>, also at the foot of every page. If you withdraw consent, we delete the cookies of that category from this site and stop loading the scripts that set them. Your browser settings can also block or delete cookies.</p>"""),
 ("list", "The cookies we use", tbl(["Cookie", "Set by", "Category", "Purpose", "Lasts", "When"], COOKIES_TABLE)
    + """<p>Google Analytics is loaded through Google Tag Manager, and neither loads unless you accept analytics. Fonts are served from this website, so loading a page sends nothing to a font provider. We do not use advertising or social media cookies.</p>"""),
 ("forms", "Contact forms", """<p>Our contact forms are part of this website and set no cookies. What you type is sent to our server and passed on to HubSpot, our CRM, to reach our team, as described in the <a href="/uk/privacy-notice">UK privacy notice</a>. No HubSpot script runs in your browser. If you have accepted analytics, the list of pages you viewed on this site and how you first arrived is sent with the form, so our team can see what you read before contacting us. If you have not, a submission is not linked to your browsing.</p>"""),
 ("changes", "Changes and contact", """<p>We update this policy when the cookies we use change, and show the date at the top. Questions: <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>.</p>"""),
]
