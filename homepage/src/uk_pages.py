# -*- coding: utf-8 -*-
"""UK pages (27 Nov 2026, Mac: "We need an UK Page ... Also add GDPR compliance stuff").
   /uk                 Prolifics in the United Kingdom: offices, UK group firms, what is delivered, public sector buying, UK clients
   /uk/privacy-notice  UK GDPR privacy notice (content in legal_content.py)
   /cookies            Cookie policy for the whole site, matching the consent banner in consent.js
Sources: offices from the reference locations page (../ref/about__locations.html); group firm facts, accreditations and
published work from GROUP_PAGES in pages_content.py (each with its source URL); case studies from cases.py.
Rules: no partner tiers, no certification counts, clients only from published case studies or client lists."""
import os, re
import build_pages as P
from build_pages import H, E, arrow, img, icon, crumbs, subnav, sec, related, contact, shell, logo
from pages_content import GROUP_PAGES

HERE = H.HERE
UK_PHONE = ("+44 (0) 207 100 8666", "tel:+4402071008666")

def offices(region=None):
    from bs4 import BeautifulSoup
    s = BeautifulSoup(open(os.path.join(os.path.dirname(HERE), "ref", "about__locations.html"), encoding="utf-8").read(), "html.parser")
    out = []
    for a in s.find_all("address"):
        g = lambda c: re.sub(r"\s+", " ", a.find(class_=c).get_text(" ", strip=True)) if a.find(class_=c) else ""
        tel = a.find("a", href=re.compile("^tel:")); mp = a.find("a", href=re.compile("maps"))
        out.append(dict(region=a.get("data-cat", ""), name=g("card__t"), addr=g("card__d"),
                        tel=(tel.get_text(strip=True), tel["href"]) if tel else None, map=mp["href"] if mp else ""))
    return [o for o in out if region is None or "(UK)" in o["name"]] if region == "UK" else out

UK_CLIENT_LOGOS = ["group/nhs.png", "insolvency-service.svg", "rac.svg", "gsk.svg", "motability-operations.svg", "cancer-research-uk.svg",
                   "group/aviva.png", "group/santander.png", "group/sky.png", "group/asos.png", "group/close-brothers.png", "group/public-health-england.png",
                   "group/royal-museums-greenwich.png", "group/wates.png", "group/bristol-city-council.png", "group/bmi-healthcare.png"]

def uk_page():
    pt, t2 = GROUP_PAGES["prolifics-testing"], GROUP_PAGES["tier-2-consulting"]
    offs = offices("UK")
    firm_of = {"Borehamwood": ("Prolifics Testing", "/group/prolifics-testing"), "Stevenage": ("Tier 2 Consulting", "/group/tier-2-consulting")}
    cards = []
    for o in offs:
        city = o["name"].split(",")[0]
        addr = o["addr"]
        f = firm_of.get(city)
        tag = '<span class="loc-r">%s</span>' % ('<a href="%s">%s</a>' % (f[1], E(f[0])) if f else "Prolifics")
        cards.append('<address class="loc" data-r>%s<b>%s</b><span class="loc-a">%s</span><span class="loc-f">%s%s</span></address>'
                     % (tag, E(o["name"]), E(addr), ('<a href="%s">%s</a>' % (o["tel"][1], E(o["tel"][0]))) if o["tel"] else "",
                        ('<a class="lnk" href="%s" rel="noopener">Directions %s</a>' % (o["map"], arrow())) if o["map"] else ""))
    office_sec = ('<section class="ps" id="offices"><div class="wrap"><header class="ps-h wide" data-r><p class="eyebrow">UK offices</p>'
                  '<h2>Three offices in London and Hertfordshire</h2><p class="ps-p">The London office at Giltspur Street, with Prolifics Testing in Borehamwood and Tier 2 Consulting in Stevenage. '
                  'Prolifics Deutschland in Hamburg is the nearest office in mainland Europe.</p></header><div class="locs">%s</div></div></section>' % "".join(cards))

    deliver = P.caps([
        ("Quality engineering and testing", "Load and performance, test automation, security, penetration and accessibility testing, and testing of generative AI, from Prolifics Testing in Borehamwood.", "/group/prolifics-testing"),
        ("Custom software and Red Hat", "Application modernisation, custom development, integration and cloud migration on open source and cloud native platforms, from Tier 2 Consulting in Stevenage.", "/group/tier-2-consulting"),
        ("Integration and cloud", "Integration estates modernized on Azure and governed integration layers that new channels and AI agents can use.", "/services/app-services"),
        ("AI and data", "Strategy, platforms and operations that turn data into production AI, with forward deployed pods working inside your teams.", "/services/ai-services"),
        ("Salesforce, ServiceNow and SAP", "Agentforce and the core clouds, governed AI agents and workflows on ServiceNow, and S/4HANA migration, delivered with the global practices.", "/services"),
        ("Managed services", "Run and improve what we build, with UK teams close to the business and global delivery behind them.", "/services/app-services"),
    ])

    firms = ('<div class="gcards">%s</div>' % "".join(
        '<a class="gcard" href="/group/%s" data-r><span class="gcard-l"><img src="assets/group/%s" alt="%s" loading="lazy"></span><span class="gcard-k">%s</span>'
        '<b>%s</b><span class="gcard-d">%s</span><span class="lnk">Explore %s %s</span></a>' % (k, g["logo"], E(g["name"]), E(g["kick"]), E(g["h1"]), E(g["lead"]), E(g["name"]), arrow())
        for k, g in (("prolifics-testing", pt), ("tier-2-consulting", t2))))

    creds = [(t + " (Prolifics Testing)", u) for t, u in pt["creds"] if not t.startswith("Technology partners")] + \
            [(t + " (Tier 2 Consulting)", u) for t, u in t2["creds"] if "Crown Commercial" in t]
    buy = ('<ul class="chk">%s</ul><p class="note">Held by the group firm named in brackets, as stated on its own site. Each line links to the source.</p>'
           % "".join('<li>%s<span>%s%s</span></li>' % (icon("check", 20), E(t), ' <a class="src" href="%s" rel="noopener">source</a>' % E(u)) for t, u in creds))

    work = [r for r in pt["work"] if r[0] in ("NHS", "University of Bristol", "Cancer Research UK")] + list(t2["work"])
    rows = "".join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in work)
    table = ('<div class="tbl" data-r><table><thead><tr><th>Client</th><th>Engagement</th><th>Result</th></tr></thead><tbody>%s</tbody></table></div>'
             '<p class="note">From the published case studies of Prolifics Testing <a class="src" href="%s" rel="noopener">source</a> and Tier 2 Consulting <a class="src" href="%s" rel="noopener">source</a>.</p>'
             % (rows, E(pt["work_src"]), E(t2["work_src"])))
    import build_site as S
    clients = (S.stack("clients", "UK clients", "Published work for UK organizations", "Case studies from Prolifics and its UK group firms.", S.case_grid(["insolvency", "rac"], 2) + table)
               + '<section class="lstrip" aria-label="UK clients"><div class="wrap ls-in"><p>Clients of Prolifics and its UK group firms, from published case studies and client lists</p><ul>%s</ul></div></section>'
               % "".join("<li>%s</li>" % logo(f) for f in UK_CLIENT_LOGOS))

    privacy = ('<div class="dp" data-r><div class="dp-c"><h3>UK GDPR and the Data Protection Act 2018</h3><p>We handle personal data from the UK under UK data protection law. '
               'The UK privacy notice explains what we collect, why, our lawful basis, how long we keep it, where it goes and how to use your rights, including complaining to the Information Commissioner\'s Office.</p>'
               '<a class="lnk" href="/uk/privacy-notice">Read the UK privacy notice %s</a></div>'
               '<div class="dp-c"><h3>Cookies on this site</h3><p>Only the cookies the site needs are set until you choose. Google Analytics cookies '
               'stay off unless you accept them, and Accept and Reject are equally easy. You can change your choice at any time.</p>'
               '<p class="dp-a"><button type="button" class="btn btn-p sm" data-cookie-settings>Cookie settings</button><a class="lnk" href="/cookies">Cookie policy %s</a></p></div></div>' % (arrow(), arrow()))

    # 28 Nov 2026, Mac: "UK one also keep 48 Years Experience and make add our services and keep good home page kind of stuff".
    # The UK page is built like the home page: the 48 year hero, client logos, stats, the practices, FDE pods and industries,
    # with the UK sections (offices, UK group firms, frameworks, UK clients, data protection, UK contact) in between.
    hero = H.hero(kick="Prolifics in the United Kingdom, 48 years of enterprise engineering",
                  h1='48 years of making enterprise technology work. <em>Now we put AI to work inside UK organizations.</em>',
                  lead="Offices in London, Borehamwood and Stevenage and two UK specialist firms in the Prolifics group bring AI, data, Salesforce, "
                       "ServiceNow, SAP, custom software and quality engineering to UK enterprises and public services.",
                  ctas=(("Talk to our UK team", "#talk"), ("Find a UK office", "#offices")), label="Prolifics in the United Kingdom")
    strip = ('<section class="lstrip uk-strip" aria-label="UK clients"><div class="wrap ls-in"><p>Trusted by UK organizations: clients of Prolifics and its UK group firms, '
             'from published case studies and client lists</p><ul>%s</ul></div></section>' % "".join("<li>%s</li>" % logo(f) for f in UK_CLIENT_LOGOS))
    sub = subnav([("services", "Services"), ("offices", "UK offices"), ("firms", "UK group firms"), ("buy", "Public sector"), ("clients", "UK clients"),
                  ("industries", "Industries"), ("data", "Data protection")], ("Talk to our UK team", "#talk"))
    main = (strip + H.stats() + sub + H.practices() + office_sec + H.fde()
            + S.stack("firms", "UK group firms", "Two UK firms inside the Prolifics practices",
                      "Prolifics Testing, established in 1999, and Tier 2 Consulting, founded in Stevenage in 2002, joined Prolifics in 2017 and 2022.", firms)
            + sec("buy", "Public sector and regulated buyers", "Frameworks, standards and security screening", buy,
                  "How UK public bodies and financial services firms can buy from and vet the Prolifics UK firms.", "alt")
            + clients + H.industries() + H.group()
            + sec("data", "Data protection", "How we handle your data in the UK", privacy, "", "alt")
            + contact("Talk to our UK team", "Tell us the platform, the process and the outcome you need. A Prolifics expert in the UK will get back to you. Or call the London office on %s." % UK_PHONE[0]))
    n = [0]
    def renum(m):
        n[0] += 1
        return m.group(1) + "%02d" % n[0] + m.group(2)
    main = re.sub(r'(<p class="lab(?: lab-l)?"><span>)\d\d(</span>)', renum, main)
    return H.page(P.FINAL, hero_html=hero, main=main, title="United Kingdom | Prolifics",
                  desc="Prolifics in the UK: 48 years of enterprise engineering, offices in London, Borehamwood and Stevenage, UK group firms Prolifics Testing and Tier 2 Consulting, UK frameworks and UK clients.",
                  extra_css=P.PCSS + UK_CSS, extra_js=P.PJS, toggle=True)

UK_CSS = ".uk-strip{border-top:0}"

def legal_page(path, kick, h1, lead, updated, sections, crumb, desc, draft_note=None):
    """A legal document in the guide layout: contents rail on the left, sections on the right.
    sections: list of (id, heading, html). draft_note shows for as long as a section still carries a todo item; build_site.py
    keeps such a page out of search engines and the sitemap (29 Nov 2026)."""
    toc = "".join('<li><a href="#%s">%s</a></li>' % (i, E(h)) for i, h, x in sections)
    note = ('<p class="upd"><span class="todo">%s</span></p>' % E(draft_note)) if (draft_note and any('class="todo"' in x for i, h, x in sections)) else ""
    content = note + "".join('<section class="dblk art legal" id="%s"><h2>%s</h2>%s</section>' % (i, E(h), x) for i, h, x in sections)
    body = ('<section class="ph slim"><div class="wrap ph-in"><div class="ph-t"><p class="kick">%s</p><h1>%s</h1><p class="ph-lead">%s</p><p class="upd">Last updated %s</p></div></div></section>'
            % (E(kick), E(h1), E(lead), E(updated))
            + '<div class="detail"><div class="wrap det-in"><aside class="side"><nav class="toc" aria-label="On this page"><p class="side-h">On this page</p><ul>%s</ul></nav>'
              '<button type="button" class="side-cta" data-cookie-settings><b>Your cookie choices</b><span>Cookie settings %s</span></button></aside><div class="det-c">%s</div></div></div>'
            % (toc, arrow(), content))
    return shell(h1, desc, body, crumb)

def privacy_notice():
    import legal_content as L
    return legal_page("/uk/privacy-notice", "United Kingdom", "UK privacy notice",
                      "How Prolifics handles personal data from the UK under the UK GDPR and the Data Protection Act 2018: what we collect, why, how long we keep it, and your rights.",
                      L.UPDATED, L.PRIVACY, [("Home", "/"), ("United Kingdom", "/uk"), ("UK privacy notice", None)],
                      "How Prolifics handles personal data from the UK under the UK GDPR and the Data Protection Act 2018.",
                      "Draft for review by Prolifics legal. Items marked in amber must be confirmed before launch.")

def cookie_policy():
    import legal_content as L
    return legal_page("/cookies", "Cookies", "Cookie policy",
                      "The cookies this website uses, what each one does and how long it lasts, and how to accept, reject or change your choice at any time.",
                      L.UPDATED, L.COOKIES, [("Home", "/"), ("Cookie policy", None)],
                      "The cookies the Prolifics website uses and how to change your choices.")
