# -*- coding: utf-8 -*-
"""/services/sap: SAP capabilities page (28 Nov 2026, Mac: "We need to have SAP capabilities page").
Same pattern as the approved Salesforce page: hero with fact cards, client logos, a sourced why-now band, what changes, a ten
service explorer, industries with proof, published SAP work, delivery path, the Castaliaz story, credentials and FAQ.
Sources (research notes: sap_content.md in the session scratchpad):
  [1] https://prolifics.ai/sap  (capabilities, RISE and GROW, assess to optimize path, SAP Center of Excellence)
  [2] https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/  (ECC end 2027, extended to 2030 at +2 points, S/4HANA to 2040)
  [3] SAP Q3 2026 statement, sec.gov (Cloud ERP Suite revenue EUR 5,924 million, up 29%; current cloud backlog EUR 24,144 million, up 28%)
  [4] https://www.castaliaz.co.in/  [5] PR Newswire, 23 Sep 2025, Castaliaz acquisition (140+ specialists, 30+ S/4HANA transformations,
      60+ maintenance engagements, 50+ clients)  [6] https://www.castaliaz.co.in/idea-behind-castaliaz/ (founded 2008)
  [8] https://www.castaliaz.co.in/sap-chemical-industry-solution-castachem/  ref.json /services/sap, sap-btp, sap-testing, sap-ai, s4hana
  Case studies from cases.py LIB (mckesson URL corrected and nutrien added 28 Nov 2026, both checked live).
Rules: no partner tiers or certification counts beyond standing.py; the prolifics.ai "400+ SAP professionals" figure is not used
because it does not reconcile with the 140+ in the acquisition release."""
import build_pages as P
from build_pages import H, E, arrow, img, icon, subnav, sec, steps, faq, engage, related, contact, shell, logo, band
from cases import LIB

SAP_NEWS = "https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/"
SAP_Q3 = "https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm"
PRN = "https://www.prnewswire.com/in/news-releases/prolifics-strengthens-global-sap-capabilities-with-castaliaz-acquisition-302564130.html"
PSAP = "https://prolifics.ai/sap"

WHY = [("2027", "End of mainstream maintenance for SAP Business Suite 7 (ECC), as SAP announced in 2020.", SAP_NEWS, "SAP News"),
       ("2030", "End of optional extended maintenance for ECC, at a premium of two percentage points.", SAP_NEWS, "SAP News"),
       ("2040", "SAP's maintenance commitment for S/4HANA, the destination for most ECC estates.", SAP_NEWS, "SAP News"),
       ("29%", "Growth in SAP Cloud ERP Suite revenue in Q3 2026, to EUR 5.9 billion, with cloud backlog up 28%.", SAP_Q3, "SAP Q3 2026 statement")]

CHANGES = [("code", "Custom code in the core", "Extensions built side by side on SAP BTP, so upgrades stay simple"),
           ("integration", "SAP PI/PO and point integrations", "APIs and events on SAP Integration Suite"),
           ("cloud", "On-premise ECC", "RISE with SAP private cloud or GROW with SAP public cloud"),
           ("testing", "Manual regression before every patch", "Automated regression with Tricentis Tosca and the Effecta validation engine"),
           ("data", "Reports pulled from BW", "SAP Analytics Cloud, Datasphere and Business Data Cloud as the data layer for AI")]

# (slug, name, nav line, icon, summary, scope, proof text or None, proof url)
SERVICES = [
    ("s4", "S/4HANA migration", "Greenfield, brownfield or selective", "migrate",
     "Greenfield, brownfield or selective transition, chosen against your landscape, not a template.",
     ["Readiness checks on custom code, data and process", "Conversion with SAP pre-checks and tools", "Data migration and reconciliation cycles", "Cutover rehearsal and hypercare"],
     "India's premier wine producer moved from ECC to S/4HANA Cloud Private Edition, with a 40% improvement in operational efficiency.", "wine"),
    ("rise", "RISE with SAP and GROW with SAP", "Private or public cloud ERP", "cloud",
     "The right cloud model for your business, regulatory and integration needs.",
     ["S/4HANA private cloud under RISE with SAP", "Public cloud ERP under GROW with SAP", "SAP on AWS, Azure and Google Cloud"],
     "An agro manufacturer moved to S/4HANA Cloud Public Edition with 50% faster approvals and reconciliations.", "agro"),
    ("ecc", "ECC services", "Stable ECC while you plan the move", "legacy",
     "Keep ECC stable and performing while the move to S/4HANA is planned.",
     ["ECC optimization and performance tuning", "Global rollouts and localization", "Readiness and migration planning", "Integration modernization"], None, None),
    ("btp", "SAP BTP, integration and clean core", "Keep the core clean", "integration",
     "Keep the core clean and innovate on the side.",
     ["Side-by-side extensions on SAP BTP", "Integration Suite APIs and events", "Migration from SAP PI/PO", "Workflow and process automation"],
     "A global CPG enterprise replaced legacy SAP and EDI integration with a composable, event-driven, API-first architecture on SAP BTP.", "cpg-btp"),
    ("ai", "Joule and SAP Business AI", "AI inside the processes people use", "agent",
     "AI inside the finance, supply chain, procurement and HR processes people already use.",
     ["A prioritized Business AI roadmap", "Joule configuration and custom agents in Joule Studio", "Business Data Cloud for trusted context", "Agents that connect SAP with Salesforce and ServiceNow"], None, None),
    ("data", "SAP data and analytics", "Real-time reporting and planning", "chart",
     "Real-time reporting and planning on governed SAP data.",
     ["SAP Analytics Cloud", "Datasphere and Business Data Cloud", "BW/4HANA and BW on HANA", "BPC, BI, BO and BODS"],
     "Real-time financial insight with SAP Analytics Cloud for India's premier wine producer.", "wine"),
    ("test", "SAP testing and Effecta", "Regression built into every release", "testing",
     "Regression and data validation built into every release and migration.",
     ["Tosca test automation", "Effecta, a Prolifics validation engine for SAP data, IDoc and file comparison", "Impact analysis before each release", "Migration data validation"],
     "Over 99% defect removal efficiency and over 60% savings in cost and effort on McKesson's S/4HANA migration.", "mckesson"),
    ("ams", "Application management", "SLA-driven support after go-live", "managed",
     "Support that keeps SAP stable after go-live, on agreed service levels.",
     ["Monitoring", "Incident, change and release management", "Performance tuning", "Enhancements and continuous improvement"],
     "Castaliaz ran 60+ SAP maintenance engagements when it joined Prolifics.", "PRN"),
    ("lob", "SuccessFactors, Ariba and Concur", "Line-of-business clouds", "people",
     "Line-of-business clouds connected to the core.",
     ["SuccessFactors core HR, payroll and talent", "Ariba procurement", "Concur travel and expense", "Integration to the systems around them"],
     "Prolifics Managed Services runs the integration behind SAP SuccessFactors for a global restaurant, bar and cafe operator in 38 countries.", "restaurants"),
    ("ind", "Industry solutions and India compliance", "Pre-built industry content", "factory",
     "Pre-built industry content and statutory compliance inside core SAP processes.",
     ["CastaLife for pharma and CastaChem for chemicals", "CastaIndus and CastaCPG", "SAP Digital Compliance for e-invoicing, e-Way Bill and GST", "Warehouse handheld, labeling and gate entry apps"],
     "Automated GST and TDS compliance and reporting for an agro manufacturer.", "agro"),
]

INDUSTRIES = [  # (name, line, image, icon, proof, case key)
    ("Healthcare and life sciences", "Validated SAP systems for distribution and pharma.", "i_hosp_arch_4", "health", "McKesson: over 99% defect removal efficiency on its S/4HANA migration", "mckesson"),
    ("Chemicals", "One S/4HANA core for regulated, multi-site operations.", "promo", "molecule", "10 plants, 6 warehouses and 3 R&D centers on S/4HANA Cloud Private Edition", "chemicals"),
    ("Agriculture and agro", "Traceability from the farm gate to finance.", "e2000", "factory", "Nutrien: 70% less test execution time with Tosca on its S/4HANA migration", "nutrien"),
    ("Food and beverage", "Distribution-scale ERP for brands and their partners.", "sp_build", "truck", "A wine producer: 40% improvement in operational efficiency", "wine"),
    ("Retail and consumer goods", "Vendor collaboration on modern integration.", "i_aerial_port_2", "retail", "A global CPG enterprise: API-first integration on SAP BTP", "cpg-btp"),
    ("Hospitality", "Workforce systems run as a managed service.", "globe", "people", "SuccessFactors integration supported in 38 countries", "restaurants"),
]

WORK = ["mckesson", "nutrien", "wine", "agro", "sap-lowcode", "chemicals"]

STEPS = [("Assess", "Landscape, custom code, interfaces, data quality and what must not be disrupted."),
         ("Design", "Choose the transition path and cloud model, then define the target architecture and the execution plan."),
         ("Build", "Configure, integrate and extend on BTP, with repeated migration and reconciliation cycles and automated regression."),
         ("Run", "Rehearse cutover, go live, stabilize and hand over to agreed support owners."),
         ("Optimize", "Continuous improvement through automation and analytics, then Joule where the data and process are ready.")]

CREDS = [("SAP Gold Partner, through Castaliaz", "https://www.castaliaz.co.in/idea-behind-castaliaz/"),
         ("SAP Center of Excellence", PSAP),
         ("RISE with SAP and GROW with SAP delivery", PSAP),
         ("CastaChem and CastaLife, industry solutions qualified by SAP", "https://www.castaliaz.co.in/sap-chemical-industry-solution-castachem/"),
         ("Authorized SAP license provider, through Castaliaz", "https://www.castaliaz.co.in/idea-behind-castaliaz/"),
         ("Tricentis technology partner, through Prolifics Testing", "https://www.prolifics-testing.com/about-us/partners")]

FAQ = [("When does ECC support end?", "SAP has said mainstream maintenance for Business Suite 7 ends at the end of 2027, with optional extended maintenance to the end of 2030 at a premium of two percentage points. Confirm the dates and entitlements for your contract directly with SAP."),
       ("Greenfield, brownfield or selective?", "It depends on your custom code, your data and how much process change you want. We compare the options in a readiness check before recommending one."),
       ("Do you support both RISE with SAP and GROW with SAP?", "Yes. We help you choose private or public cloud against your business, regulatory and integration needs, then deliver on it."),
       ("How do you reduce migration risk?", "Repeated migration cycles, data reconciliation, automated end-to-end regression and cutover rehearsal, with recovery decisions agreed before go-live."),
       ("Can you support SAP after go-live?", "Yes. Application management on agreed service levels covers monitoring, incident and change management, performance tuning and continuous improvement."),
       ("How does Castaliaz fit?", "Castaliaz is the Prolifics group's SAP firm. It has implemented SAP since 2008, joined Prolifics in September 2025 and delivers alongside Prolifics teams in North America, Europe, the Middle East and India.")]

def proof_link(key):
    return PRN if key == "PRN" else LIB[key]["url"]

def hero():
    return ('<section class="ph sfh"><div class="wrap ph-in"><div class="ph-t"><p class="kick">SAP and ERP</p><h1>A clear path off ECC, and an SAP core ready for AI</h1>'
            '<p class="ph-lead">Prolifics plans, migrates, extends and runs SAP: S/4HANA on RISE or GROW, clean-core extensions on SAP BTP, Joule in the processes that matter, '
            'and automated testing at every release. Delivered with Castaliaz, the SAP firm that joined Prolifics in September 2025.</p>%s'
            '<ul class="sfh-tags"><li>10 services</li><li>6 industries</li><li>S/4HANA, BTP, Joule, Tosca</li></ul></div>'
            '<figure class="ph-fig sfh-fig">%s<figcaption class="fl fl1"><b>2008</b><span>Castaliaz has implemented SAP since 2008</span></figcaption>'
            '<figcaption class="fl fl2"><b>30+</b><span>S/4HANA transformations at Castaliaz when it joined Prolifics</span></figcaption></figure></div></section>'
            % (P.ctas(("Book an S/4HANA readiness check", "/services/s4hana"), ("Explore SAP services", "#services")), img("p_sap", "", "", True)))

def clients():
    lg = ["mckesson.svg", "nutrien.svg"]   # intuitive-surgical.svg left out: logos.json flags it as the old mark
    return ('<section class="lstrip" id="clients" aria-label="SAP clients"><div class="wrap ls-in"><p>Selected SAP clients of the Prolifics group, from published case studies</p>'
            '<ul>%s</ul></div></section>' % "".join("<li>%s</li>" % logo(f) for f in lg))

def why_now():
    cells = "".join('<div class="wn-c" data-r><p class="wn-n">%s</p><p class="wn-t">%s</p><a class="wn-s" href="%s" rel="noopener">%s</a></div>'
                    % (n, E(t), E(u), E(s)) for n, t, u, s in WHY)
    return ('<section class="wn" id="why"><div class="wrap"><div class="wn-h" data-r><p class="eyebrow">Why now</p><h2>The ECC clock and the cloud ERP shift are running at the same time</h2></div>'
            '<div class="wn-g">%s</div><p class="wn-fn">Confirm dates and entitlements for your own contract with SAP.</p></div></section>' % cells)

def changes():
    rows = "".join('<li data-r><span class="eng-ic">%s</span><span class="chg-f"><small>From</small>%s</span><span class="chg-a" aria-hidden="true">%s</span>'
                   '<span class="chg-t"><small>To</small>%s</span></li>' % (icon(ic, 24), E(a), arrow(), E(b)) for ic, a, b in CHANGES)
    return ('<section class="ps alt" id="change"><div class="wrap"><header class="ps-h wide" data-r><p class="eyebrow">What changes</p>'
            '<h2>What moving to S/4HANA actually changes</h2><p class="ps-p">The move is a chance to take custom code out of the core, modernize integration '
            'and make SAP data usable for AI, not only to change the database.</p></header><ul class="chg">%s</ul></div></section>' % rows)

def explorer():
    tabs, panels = [], []
    for i, (slug, name, nav, ic, summ, scope, proof, key) in enumerate(SERVICES):
        sel = i == 0
        tabs.append('<button type="button" class="cx-t" role="tab" id="cxt-%s" aria-controls="cxp-%s" aria-selected="%s" tabindex="%d">'
                    '<span class="cx-n">%02d</span><span class="cx-l"><b>%s</b><small>%s</small></span></button>'
                    % (slug, slug, "true" if sel else "false", 0 if sel else -1, i + 1, E(name), E(nav)))
        sc = "".join("<li>%s%s</li>" % (icon("check", 18), E(x)) for x in scope)
        pr = ('<div class="cx-e"><p class="cx-ek">Proof</p><p class="cx-ed">%s <a class="src" href="%s" rel="noopener">source</a></p></div>' % (E(proof), proof_link(key))) if proof else ""
        panels.append('<div class="cx-p" role="tabpanel" id="cxp-%s" aria-labelledby="cxt-%s"%s><div class="cx-ph"><span class="cx-ic">%s</span><div><p class="cx-k">Service %02d of %d</p>'
                      '<h3>%s</h3></div></div><p class="cx-s">%s</p><p class="cx-h">What we do</p><ul class="cx-sc">%s</ul>%s'
                      '<a class="lnk" href="#talk">Talk to us about %s %s</a></div>'
                      % (slug, slug, "" if sel else " hidden", icon(ic, 30), i + 1, len(SERVICES), E(name), E(summ), sc, pr, E(name), arrow()))
    menu = "".join('<a href="%s">%s</a>' % (u, E(t)) for h, links in P.PR["sap"]["groups"] for t, u in links)
    return ('<section class="ps" id="services"><div class="wrap"><header class="ps-h wide" data-r><p class="eyebrow">Capabilities</p>'
            '<h2>Ten SAP services, from the first readiness check to the run</h2><p class="ps-p">Choose a service on the left. Each one shows what we do and, where a case '
            'study publishes one, the result.</p></header>'
            '<div class="cx" data-r><div class="cx-tl" role="tablist" aria-label="SAP services">%s</div><div class="cx-ps">%s</div></div>'
            '<div class="sfm"><p>Every SAP service page</p><div>%s</div></div></div></section>' % ("".join(tabs), "".join(panels), menu))

def industries():
    tiles = "".join('<li class="si" data-r>%s<span class="si-sh"></span><span class="si-b"><span class="si-ic">%s</span><b>%s</b><span class="si-d">%s</span>'
                    '<a class="si-p" href="%s" rel="noopener"><small>Proof</small>%s</a></span></li>'
                    % (img(im, ""), icon(ic, 22), E(n), E(d), LIB[k]["url"], E(p)) for n, d, im, ic, p, k in INDUSTRIES)
    return ('<section class="ps" id="industries"><div class="wrap"><header class="ps-h wide" data-r><p class="eyebrow">Industries we serve</p>'
            '<h2>Six industries, each with published SAP work behind it</h2><p class="ps-p">Where Prolifics, Castaliaz and Prolifics Testing bring SAP delivery history.</p></header>'
            '<ul class="sig">%s</ul></div></section>' % tiles)

def work():
    import build_site as S
    return S.stack("work", "Selected SAP work", "Published SAP stories across the group",
                   "Delivered by Prolifics, Castaliaz and Prolifics Testing. Metrics appear only where the case study states them.", S.case_grid(WORK, 6), "alt")

def castaliaz():
    facts = [("2008", "Founded in Mumbai, with an office in Bengaluru"), ("140+", "SAP specialists"), ("30+", "S/4HANA transformations"), ("50+", "clients")]
    f = "".join('<li><b>%s</b><span>%s</span></li>' % (E(a), E(b)) for a, b in facts)
    return ('<section class="ps" id="castaliaz"><div class="wrap ps-in"><header class="ps-h" data-r><p class="eyebrow">In the Prolifics group</p>'
            '<h2>SAP depth from Mumbai and Bengaluru, Prolifics scale everywhere else</h2></header><div class="ps-b" data-r>'
            '<div class="cz">%s<p>Castaliaz has implemented SAP for mid-market and large enterprises in pharma, chemicals, manufacturing, consumer goods and wine since 2008. '
            'It joined Prolifics on 23 September 2025, and its delivery centers now serve clients in North America, Europe and the Middle East alongside Prolifics AI, '
            'data engineering and quality engineering teams.</p><ul class="cz-f">%s</ul><p class="note">Figures at the time Castaliaz joined Prolifics. '
            '<a class="src" href="%s" rel="noopener">source</a></p><a class="lnk" href="/group/castaliaz">Meet Castaliaz %s</a></div></div></div></section>'
            % (H.group_logo("Castaliaz", "glogo"), f, PRN, arrow()))

def credentials():
    return ('<ul class="chk">%s</ul><p class="note">Each line links to its source. Partner programs belong to the group firm named.</p>'
            % "".join('<li>%s<span>%s <a class="src" href="%s" rel="noopener">source</a></span></li>' % (icon("check", 20), E(t), E(u)) for t, u in CREDS))

CSS = """
.wn-fn{margin-top:34px;font-size:13px;color:rgba(255,255,255,.6)}
.chg{display:grid;gap:12px}
.chg li{display:grid;grid-template-columns:48px 1fr 40px 1.2fr;align-items:center;gap:20px;background:#fff;border:1px solid var(--line);padding:20px 26px}
.chg .eng-ic{margin:0}
.chg small{display:block;font-size:11.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--mut2);margin-bottom:4px}
.chg-f{color:var(--mut);font-size:15.5px}.chg-t{color:var(--navy);font-weight:600;font-size:16px}.chg-t small{color:var(--cyd)}
.chg-a{color:var(--cyd)}.chg-a .ar{width:22px;height:22px}
a.si-p{color:#fff;text-decoration:none}a.si-p:hover{text-decoration:underline}
.cz .glogo{display:block;margin-bottom:18px}.cz .glogo img{height:44px;width:auto}
.cz>p{font-size:17px;color:#2E3647;line-height:1.7;max-width:720px}
.cz-f{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:28px 0 14px}
.cz-f li{border-top:2px solid var(--navy);padding-top:14px}.cz-f b{display:block;font-family:var(--disp);font-size:36px;font-weight:700;letter-spacing:-.04em;color:var(--navy);line-height:1}
.cz-f span{display:block;font-size:14px;color:var(--mut);margin-top:6px}
.cz .lnk{margin-top:16px}
@media (max-width:900px){.chg li{grid-template-columns:40px 1fr;gap:10px 16px}.chg-a{display:none}.chg-t{grid-column:2}.cz-f{grid-template-columns:repeat(2,1fr)}}
"""

def sap_page():
    P.FORM["key"] = "sap"
    body = (hero()
            + subnav([("clients", "Clients"), ("why", "Why now"), ("services", "Services"), ("industries", "Industries"), ("work", "Work"),
                      ("approach", "Approach"), ("castaliaz", "Castaliaz"), ("faq", "FAQ")], ("Book an S/4HANA readiness check", "/services/s4hana"))
            + clients() + why_now() + changes() + explorer() + industries() + work()
            + sec("approach", "How we deliver", "Assess, design, build, run, optimize", steps(STEPS),
                  "Delivery aligned with SAP Activate, with governance, testing and clean-core principles throughout.")
            + band("S/4HANA readiness", "Know your path before you commit to a date",
                   "A readiness check reviews custom code, interfaces, data quality and the processes that must not be disrupted, then recommends greenfield, brownfield or selective transition.",
                   ("Book an S/4HANA readiness check", "/services/s4hana"))
            + castaliaz()
            + sec("credentials", "Credentials", "SAP programs and partners across the group", credentials(), "", "alt")
            + sec("engage", "Ways to engage", "Advisory, co-delivery, build-operate-transfer or fully managed", engage()
                  + '<a class="pod" href="/services/fde-ai-engineering" data-r>%s<span><b>SAP and ERP Pod</b><span>A forward deployed pod embeds with your business owner and ships one SAP workflow at a time.</span></span>%s</a>' % (icon("pod", 28), arrow()))
            + sec("faq", "FAQ", "SAP: frequently asked questions", faq(FAQ), "", "alt")
            + contact("Bring us your SAP landscape",
                      "Share where you are on ECC, what has to keep running and what you want SAP to do next. We will agree the first scoped step with your team."))
    return shell("SAP Consulting, S/4HANA Migration and SAP Business AI",
                 "SAP services from Prolifics and Castaliaz: S/4HANA migration on RISE or GROW, SAP BTP and clean core, Joule and SAP Business AI, SAP testing with Tosca and Effecta, and application management.",
                 "<style>%s</style>" % CSS + body, [("Home", "/"), ("Services", "/services"), ("SAP and ERP", None)])
