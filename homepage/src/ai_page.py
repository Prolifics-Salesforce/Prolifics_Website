# -*- coding: utf-8 -*-
"""/ai: the Prolifics AI page (28 Nov 2026, Mac: "We need to have a /ai page ... Look as this https://www.persistent.com/ai/").
Structure follows persistent.com/ai (dark framework hero, reality check with without/with cards, architecture pillars, layered
stack, trust cards, outcome tabs, priorities, case studies, why us, partner grid). Words and claims are Prolifics' own.
Framework: Ground. Connect. Prove. Copy research with sources: ai_content.md in the session scratchpad, summarized here:
  S2  ../../gtm/sites/content/forward-deployed-engineering.json (FDE microsite: guardrails, pods, FAQ, CTA)
  S3  ref.json /services/fde-ai-engineering      S4  ref.json /resources/ai-data-readiness
  S5  ref.json /resources/enterprise-ai-evaluation  S6 ref.json /services/testing-for-ai   S7 ref.json /services/data-ai
  S8  content.py PRACTICES, TECH, GROUP, PARTNERS  S11 ref.json /services/mlops
  S10 MIT NANDA via Fortune, 18 Aug 2025 (95% of generative AI pilots, about 67% success when bought from specialized vendors)
  S12 content.py STATS (prolifics.ai/about-us, /locations)  S13 content.py SPRINT and ENGAGE
  S15 ref.json /services/sf-aiforce, /services/sn-ai-control-tower, /services/sap-ai
  S17 standing.py and prolifics.ai/partnerships/ibm (original watsonx beta partner, IBM Platinum Business Partner)
Case studies from cases.py LIB, checked live on 28 Nov 2026: rca-pharma states 60 to 80% less investigation effort; rag-bank
publishes no outcome metric (scope only); the abs page states operations in 70 countries."""
import build_pages as P
from build_pages import H, E, arrow, img, icon, subnav, contact
from cases import LIB

MIT = "https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/"

PILLARS = [
    ("ground", "01", "Data", "Ground", "data", "Can the AI answer from information you trust?",
     ["Answers drawn from outdated or conflicting documents", "Users see records they are not permitted to see", "Nobody can trace an answer back to a source"],
     ["Task-specific readiness checks for quality, freshness and ownership", "Retrieval that preserves user permissions", "Every answer linked to the source behind it"],
     "We start from the workflow and work back to the data it needs. Pods assess quality, freshness and permitted use for that task, build governed data "
     "products with lineage and access policies, and prepare documents for retrieval with traceability. Readiness is judged per use case, not declared for the whole estate.",
     ("AI data readiness checklist", "/resources/ai-data-readiness")),
    ("connect", "02", "Integration", "Connect", "integration", "Does the AI reach the people and systems that do the work?",
     ["Insights in a separate tool nobody opens", "Models with no route into the systems of record", "Outputs that change records with no approval step"],
     ["Predictions, answers and dashboards delivered inside the tools people already use", "Integration through APIs and workflow services into systems of record", "Human approval wherever an output changes a record"],
     "Value sits where the work happens: Salesforce, ServiceNow, SAP, data platforms and custom applications. We put forecasts, analytics, models and assistants "
     "inside those systems through APIs and workflow services, with human approval where an output changes a record. Integration has been Prolifics' core work since 1978.",
     ("Forward deployed AI engineering", "/services/fde-ai-engineering")),
    ("prove", "03", "Evidence", "Prove", "testing", "Can you show it is safe before it goes live?",
     ["Sign-off by demo", "No test for restricted data or embedded instructions", "No owner once it is in production"],
     ["Test sets built from real cases, with pass thresholds", "Red teaming for prompt injection and out-of-scope actions", "Monitoring, a run owner and a tested pause or rollback path"],
     "An engineer from Prolifics Testing sits in every pod and owns the test suite and red team from week one. Release decisions rest on representative test sets, "
     "measured task success and operating cost, then continue in production through monitoring and versioned change.",
     ("Enterprise AI evaluation guide", "/resources/enterprise-ai-evaluation")),
]

STACK = [  # top to bottom; pillar tag
    ("Business workflow", "One owned process with a signed success measure and baseline.", "Start"),
    ("Systems of record", "Salesforce, ServiceNow, SAP and custom applications, where the results are used.", "Connect"),
    ("Integration and APIs", "MuleSoft, Boomi and IBM integration, with transaction boundaries and recovery paths.", "Connect"),
    ("Governed data and retrieval", "Databricks, Snowflake and cloud data platforms, with lineage, permissions and source attribution.", "Ground"),
    ("Analytics and models", "Dashboards, machine learning, generative AI and, where they fit, agents, on IBM watsonx, Azure OpenAI, Amazon Bedrock or Google Vertex AI.", "Ground"),
    ("Evaluation and guardrails", "Test sets, red teaming, human approvals and audit logs.", "Prove"),
    ("Operations", "MLOps and LLMOps pipelines, drift and cost monitoring, a model inventory and a tested rollback path.", "Prove"),
]

TRUST = [
    ("managed", "Every model has an owner and an off switch", "An inventory records each model's purpose, owner, data and access. Every production model can be paused or rolled back, and that path is tested before go-live."),
    ("document", "Every answer points to its source", "Retrieval keeps the identifiers that connect an answer to the record behind it, and we test whether the citation actually supports the claim."),
    ("lock", "Every action respects the permissions you already enforce", "AI works under your identity, security and residency controls. Access and transaction rules live in the connected systems, not only in prompt instructions."),
    ("testing", "Every release clears a test set first", "Each model or AI application has a test set, a failure taxonomy and a pass threshold before stakeholders see it, and is re-evaluated when models, prompts, tools or permissions change."),
]

OUTCOMES = [
    ("sprint", "One workflow in production",
     ["The Production Sprint takes one workflow, often a stalled pilot, from a signed baseline to production in six weeks, in your own environment.",
      "Week 0 sets the use case, data access and success measure. Weeks 1 to 4 bring weekly demos on your platforms. Week 5 is evaluation and red teaming. "
      "Week 6 is go-live against the baseline, then handover or run."],
     ("Explore forward deployed AI engineering", "/services/fde-ai-engineering")),
    ("data", "Data ready for the task",
     ["Most AI failures trace back to data that was fine for reporting but wrong for the decision. We follow one use case to its sources, fix ownership and access, "
      "and build pipelines with automated tests and reconciliation.",
      "The output is a task-specific readiness assessment and a prioritized remediation plan."],
     ("Read the AI data readiness checklist", "/resources/ai-data-readiness")),
    ("models", "Machine learning and generative AI",
     ["Machine learning for prediction, classification, recommendation and anomaly detection. Generative AI for knowledge assistants and grounded retrieval on "
      "governed enterprise knowledge, with private deployments, masking and access controls.",
      "Analytics that leaders use: KPI frameworks, dashboards, forecasts and natural-language questions over trusted data. AI inside Salesforce, ServiceNow and "
      "SAP is delivered with the group's platform practices."],
     ("Explore AI services", "/services/ai-services")),
    ("run", "Run, govern and improve",
     ["Choose advisory, co-delivery, build-operate-transfer or fully managed. Under the managed model we own monitoring, evaluation, cost and change on agreed service levels.",
      "Code, prompts, test sets and runbooks live in your repositories from day one, so handover is always an option."],
     ("Explore MLOps and LLMOps", "/services/mlops")),
]

ACTION = [  # (tag, headline, text, case key)
    ("Supply chain", "Load planning without the bottleneck", "AI-powered automation replaced a manual, expert-dependent truck load planning process across a complex supply chain for a global sustainable packaging leader.", "truck-load"),
    ("Financial risk", "Fraud networks, not just suspicious rows", "For an investment bank, graph analytics separate meaningful risk signals from normal-looking transactions at scale.", "fraud-graph"),
    ("Data foundation", "One platform under the AI roadmap", "A leading automotive manufacturer moved a fragmented estate across POS, supply chain and legacy repositories onto one scalable platform on Azure and Databricks.", "auto-data"),
    ("Legacy modernization", "AI that reads the old code first", "A wine and spirits distributor modernized critical RPG applications with AI assistance, without disrupting day-to-day operations.", "rpg"),
]

cases_m = lambda k: LIB[k]["m"] or ""
cases_ml = lambda k: LIB[k]["ml"] or ""
FEATURED = [  # (case key, metric, metric label, pillars); metrics only where the live case study states them
    ("rca-pharma", "60 to 80%", "less investigation effort", "Ground and Prove"),
    ("rag-bank", "1.5M+", "calls a month in scope", "Ground and Connect"),
    ("abs", cases_m("abs"), cases_ml("abs"), "Ground"),
]

WHY = [
    ("calendar", "48 years of enterprise delivery", "Founded in New York in 1978 as JYACC, building the tools other developers used to build enterprise applications."),
    ("integration", "Integration is our home ground", "AI is only as useful as the data and systems it can reach. Connecting IBM, SAP, Microsoft, Salesforce, ServiceNow and data platform estates is what we have done for decades."),
    ("testing", "Evaluation in every pod", "An engineer from Prolifics Testing owns the test suite and red team from week one, so release decisions rest on evidence."),
    ("layers", "Platform depth in one group", "Enable Consulting for Salesforce, Castaliaz for SAP, Prolifics Testing for quality and Tier 2 Consulting in the UK, under one account team."),
    ("spark", "Early on IBM watsonx", "Prolifics was an original IBM watsonx beta partner and is an IBM Platinum Business Partner."),
    ("globe", "Onshore leads, global build squads", "FDE leads in the US and UK sit with your business, with build squads in Hyderabad and Pune, backed by 2,000+ experts in 13 offices across 6 countries."),
]

PARTNERS_AI = [("IBM", "ibm.svg", "watsonx"), ("Microsoft", "microsoft.svg", "Azure OpenAI, Copilot"), ("AWS", "aws.svg", "Amazon Bedrock"),
               ("Google Cloud", "google-cloud.png", "Vertex AI"), ("Salesforce", "salesforce.svg", "Agentforce, Data 360"), ("ServiceNow", "servicenow.svg", "Now Assist"),
               ("SAP", "sap.svg", "Joule, SAP Business AI"), ("Databricks", "databricks.png", "Data and AI platform"), ("Snowflake", "snowflake.png", "Data platform"),
               ("MuleSoft", "mulesoft.svg", "Integration"), ("Boomi", "boomi.svg", "Integration"), ("Red Hat", "red-hat.svg", "OpenShift for AI workloads")]

_MK = [0]
def mark(cls="aim"):
    """Ground, Connect, Prove: three interlocking rings with a cyan spark where they meet."""
    _MK[0] += 1
    gid = "mk%d" % _MK[0]
    return ('<svg class="%s" viewBox="0 0 420 300" aria-hidden="true"><defs><linearGradient id="%s-g" x1="0" x2="1"><stop offset="0" stop-color="#5FD0FA"/>'
            '<stop offset="1" stop-color="#8E7CFF"/></linearGradient></defs>'
            '<g fill="none" stroke="url(#%s-g)" stroke-width="2"><circle class="r1" cx="150" cy="150" r="96"/><circle class="r2" cx="210" cy="150" r="96"/><circle class="r3" cx="270" cy="150" r="96"/>'
            '<circle class="r1" cx="150" cy="150" r="72" opacity=".45"/><circle class="r2" cx="210" cy="150" r="72" opacity=".45"/><circle class="r3" cx="270" cy="150" r="72" opacity=".45"/></g>'
            '<path class="spk" d="M210 112 L218 142 L248 150 L218 158 L210 188 L202 158 L172 150 L202 142 Z" fill="#00AEEF"/>'
            '<g class="mk-l" font-family="Inter Tight,Inter,Arial,sans-serif" font-size="13" font-weight="600" letter-spacing="2" fill="#fff" opacity=".75">'
            '<text x="92" y="280">GROUND</text><text x="174" y="280">CONNECT</text><text x="276" y="280">PROVE</text></g></svg>' % (cls, gid, gid))

def hero():
    facts = [("6 weeks", "from a signed baseline to one workflow in production"), ("48 years", "of enterprise engineering, founded in New York in 1978"),
             ("2,000+", "experts in 13 offices across 6 countries")]
    f = "".join('<li><b>%s</b><span>%s</span></li>' % (E(a), E(b)) for a, b in facts)
    return ('<section class="aih" aria-label="AI at Prolifics"><div class="aih-glow" aria-hidden="true"><i></i><i></i><i></i></div>'
            '<div class="wrap aih-in"><div class="aih-t"><p class="aih-k">AI at Prolifics</p>'
            '<h1><span>Ground.</span> <span>Connect.</span> <span>Prove.</span> <em>Enterprise AI built to hold up in production.</em></h1>'
            '<p class="aih-p">Data platforms, analytics, machine learning and generative AI, grounded in governed data, connected to the systems that run your business and proven before release.</p>'
            '<div class="ctas"><a class="btn btn-c" href="#talk">Talk to Our AI Experts</a><a class="btn btn-gl" href="#framework">See the framework %s</a></div></div>'
            '<div class="aih-v">%s</div></div><div class="wrap"><ul class="aih-f">%s</ul></div></section>' % (arrow(), mark(), f))

def head(eyebrow, h2, intro="", center=False):
    return ('<header class="aisec-h%s" data-r><p class="eyebrow">%s</p><h2>%s</h2>%s</header>'
            % (" c" if center else "", E(eyebrow), E(h2), ('<p>%s</p>' % E(intro)) if intro else ""))

def reality():
    cards = "".join(
        '<article class="rc" data-r><p class="rc-n">%s<span>%s</span></p><h3>%s</h3><p class="rc-q">%s</p>'
        '<p class="rc-h">Without it</p><ul class="rc-no">%s</ul><p class="rc-h ok">With it</p><ul class="rc-ok">%s</ul></article>'
        % (n, E(name), E(name), E(q), "".join('<li>%s</li>' % E(x) for x in no), "".join('<li>%s%s</li>' % (icon("check", 16), E(x)) for x in yes))
        for k, n, ek, name, ic, q, no, yes, para, ln in PILLARS)
    return ('<section class="aisec" id="reality"><div class="wrap">%s<div class="call" data-r><p class="call-h">The same pattern, in every industry</p>'
            '<p>An MIT NANDA study found that 95%% of enterprise generative AI pilots showed no measurable profit and loss impact, while tools bought from specialized vendors '
            'and built through partnerships succeeded about 67%% of the time. <a class="src" href="%s" rel="noopener">source</a> The model is rarely the cause. The gap is data that is '
            'not fit for the task, results that never reach the systems where decisions are made, and no evidence a risk owner can sign.</p></div><div class="rcs">%s</div></div></section>'
            % (head("The reality check", "Pilots are easy to start. Production is where they stall.",
                    "Three questions decide whether AI reaches production. Most stalled pilots cannot answer at least one of them."), MIT, cards))

def dark_band(line, cta, sub=""):
    return ('<section class="aib"><div class="aib-glow" aria-hidden="true"></div>%s<div class="wrap aib-in" data-r><h2>%s</h2>%s'
            '<a class="btn btn-c" href="%s">%s %s</a></div></section>' % (mark("aim aim-bg"), E(line), ('<p>%s</p>' % E(sub)) if sub else "", cta[1], E(cta[0]), arrow()))

def framework():
    cards = "".join('<article class="pl" data-r><span class="pl-i">%s</span><p class="pl-k">Pillar %s, %s</p><h3>%s</h3><p>%s</p><a class="lnk" href="%s">%s %s</a></article>'
                    % (icon(ic, 30), n, E(ek.lower()), E(name), E(para), ln[1], E(ln[0]), arrow()) for k, n, ek, name, ic, q, no, yes, para, ln in PILLARS)
    return ('<section class="aisec alt" id="framework"><div class="wrap">%s<div class="pls">%s</div></div></section>'
            % (head("The framework", "Three pillars, one delivery team",
                    "Each pillar depends on the others. Ground gives the AI something true to work from, Connect puts it inside the work, and Prove shows it is safe to release and keep running."), cards))

SERVICES = [  # one-liners from the reference site service pages (ref.json /services/...)
    ("AI services", [("AI Maturity and Readiness", "Strategy, data, platforms, skills and governance assessed, then a prioritized AI roadmap.", "/services/ai-maturity"),
                     ("Generative AI", "Knowledge assistants and grounded retrieval on governed enterprise knowledge.", "/services/generative-ai"),
                     ("Custom AI Development", "Machine learning models and AI applications built around your processes, data and regulatory context.", "/services/custom-ai"),
                     ("AI as a Service", "AI solutions delivered, hosted and operated for you on a subscription model.", "/services/aiaas")]),
    ("Data", [("Data Assessment", "Sources, quality, ownership and access reviewed for a specific analytics or AI workload.", "/services/data-assessment"),
              ("Data Engineering", "Lakehouse and warehouse platforms, ETL and ELT pipelines and feature engineering.", "/services/data-engineering"),
              ("Data Management", "Data quality, master data, metadata and lifecycle management.", "/services/data-management"),
              ("Analytics", "KPI frameworks, dashboards and AI-assisted analytics with predictive insight.", "/services/analytics")]),
    ("Operate and govern", [("MLOps", "Pipelines, monitoring and controls to deploy, observe and improve ML and LLM solutions.", "/services/mlops"),
                            ("Data and AI Governance", "Ownership, privacy by design, ethical AI controls and automated compliance.", "/services/data-governance"),
                            ("Data and AI Managed Services", "Monitoring, DataOps and AIOps, cost optimization and continuous modernization.", "/services/data-managed")]),
]

def services():
    cols = "".join('<div class="svc-c" data-r><p class="svc-h">%s</p><ul>%s</ul></div>' % (E(h), "".join(
        '<li><a href="%s"><b>%s</b><span>%s</span><i>%s</i></a></li>' % (u, E(t), E(d), arrow()) for t, d, u in items)) for h, items in SERVICES)
    return ('<section class="aisec" id="services"><div class="wrap">%s<div class="svc">%s</div></div></section>'
            % (head("What we do", "Eleven AI and data services, from the first assessment to the run",
                    "Most AI value still comes from good data, sound analytics and well-run models. Generative AI and agents are part of the practice, not all of it."), cols))

def architecture():
    tone = {"Start": "st", "Ground": "gr", "Connect": "co", "Prove": "pr"}
    rows = "".join('<li class="ly ly-%s" data-r style="transition-delay:%.2fs"><span class="ly-t">%s</span><span class="ly-d">%s</span><span class="ly-p">%s</span></li>'
                   % (tone[p], i * 0.05, E(t), E(d), E(p if p != "Start" else "Outcome")) for i, (t, d, p) in enumerate(STACK))
    return ('<section class="aisec" id="architecture"><div class="wrap">%s<div class="stk"><ol>%s</ol></div></div></section>'
            % (head("The architecture in practice", "From one business workflow down to the controls that keep it running",
                    "The layers a pod works through for every workflow, and the pillar that owns each one.", True), rows))

def trust():
    cards = "".join('<article class="tc" data-r><span class="tc-i">%s</span><div><h3>%s</h3><p>%s</p></div></article>' % (icon(ic, 28), E(t), E(d)) for ic, t, d in TRUST)
    return ('<section class="aisec alt" id="trust"><div class="wrap">%s<div class="tcs">%s</div></div></section>'
            % (head("Trustworthy results", "Controls designed in from the first sprint",
                    "Trust in enterprise AI comes from the system around the model: owners, sources, permissions and tests, built in before anyone sees a demo."), cards))

def outcomes():
    tabs = "".join('<button type="button" class="ot%s" role="tab" id="ot-%s" aria-controls="op-%s" aria-selected="%s" tabindex="%d">%s</button>'
                   % (" on" if i == 0 else "", k, k, "true" if i == 0 else "false", 0 if i == 0 else -1, E(t)) for i, (k, t, ps, ln) in enumerate(OUTCOMES))
    panels = "".join('<div class="op" role="tabpanel" id="op-%s" aria-labelledby="ot-%s"%s><h3>%s</h3>%s<a class="lnk lnk-l" href="%s">%s %s</a></div>'
                     % (k, k, "" if i == 0 else " hidden", E(t), "".join('<p>%s</p>' % E(p) for p in ps), ln[1], E(ln[0]), arrow()) for i, (k, t, ps, ln) in enumerate(OUTCOMES))
    return ('<section class="aisec" id="outcomes"><div class="wrap">%s<div class="ots" role="tablist" aria-label="Business outcomes">%s</div>%s</div></section>'
            % (head("Business outcomes", "Where AI earns its place", "Four ways clients start, depending on where they are today."), tabs, panels))

def action():
    cards = "".join('<a class="ac" href="%s" rel="noopener" data-r><span class="ac-tag">%s</span><h3>%s</h3><p>%s</p><span class="ac-x">Read the case study %s</span></a>'
                    % (LIB[k]["url"], E(tag), E(h), E(t), arrow()) for tag, h, t, k in ACTION)
    return ('<section class="aisec alt" id="action"><div class="wrap">%s<div class="acs">%s</div></div></section>'
            % (head("The framework in action", "Ground, Connect and Prove across your priorities",
                    "Published work from Prolifics, each grounded in the data, systems and evidence the business already trusts."), cards))

def featured():
    cards = []
    for k, m, ml, pil in FEATURED:
        c = LIB[k]
        lg = P.logo(c["logo"], "cc-lg") if c["logo"] else '<span class="cc-cl">%s</span>' % E(c["client"])
        met = '<span class="cc-m"><b>%s</b><span>%s</span></span>' % (E(m), E(ml)) if m else ""
        cards.append('<a class="cc sw" href="%s" rel="noopener" data-r><span class="cc-im">%s<span class="chip-i">%s</span></span><span class="cc-b">%s%s'
                     '<span class="cc-t">%s</span><span class="cc-d">%s</span><span class="cc-f"><span>Pillars: %s</span></span><span class="cc-x">Read the case study %s</span></span></a>'
                     % (c["url"], img(c["im"], ""), E(c["sector"]), lg, met, E(c["title"]), E(c["brief"]), E(pil), arrow()))
    return ('<section class="aisec" id="cases"><div class="wrap">%s<div class="ccs">%s</div>'
            '<p class="ai-more"><a class="lnk" href="/resources">Explore the case study library %s</a></p></div></section>'
            % (head("Case studies", "AI in production for enterprises that cannot afford to guess"), "".join(cards), arrow()))

def why():
    cards = "".join('<article class="wy" data-r><span class="wy-i">%s</span><h3>%s</h3><p>%s</p></article>' % (icon(ic, 30), E(t), E(d)) for ic, t, d in WHY)
    return ('<section class="aisec why" id="why"><div class="wrap">%s<div class="wys">%s</div></div></section>'
            % (head("Why Prolifics", "The engineering, the integration and the evidence",
                    "The framework needs a partner with data heritage, platform depth and the people to run what they build."), cards))

def partners():
    tiles = "".join('<li data-r><img src="assets/partners/%s" alt="%s" loading="lazy"><span>%s</span></li>' % (f, E(n), E(d)) for n, f, d in PARTNERS_AI)
    return ('<section class="aip-p" id="partners"><div class="wrap"><header class="aisec-h" data-r><p class="eyebrow">Partner ecosystem</p><h2>Built on the platforms you already run</h2>'
            '<p>We choose models and platforms per workflow, and keep them swappable.</p></header><ul class="pg">%s</ul>'
            '<p class="ai-more"><a class="lnk lnk-l" href="/partnerships">All partnerships %s</a></p></div></section>' % (tiles, arrow()))

JS = """(function(){var t=[].slice.call(document.querySelectorAll('.ot'));if(!t.length)return;
function sel(b,f){t.forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;
document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});if(f)b.focus();}
t.forEach(function(b,i){b.addEventListener('click',function(){sel(b)});b.addEventListener('keydown',function(e){var j=e.key==='ArrowRight'?(i+1)%t.length:e.key==='ArrowLeft'?(i-1+t.length)%t.length:-1;
if(j>-1){e.preventDefault();sel(t[j],1);}});});})();"""

def ai_page():
    P.FORM["key"] = "ai"
    css = open(H.os.path.join(H.HERE, "ai.css"), encoding="utf-8").read()
    sub = subnav([("reality", "Reality check"), ("framework", "Framework"), ("services", "Services"), ("architecture", "Architecture"), ("trust", "Trust"), ("outcomes", "Outcomes"),
                  ("action", "In action"), ("cases", "Case studies"), ("why", "Why Prolifics"), ("partners", "Partners")], ("Talk to Our AI Experts", "#talk"))
    main = (sub + reality() + dark_band("A demo shows AI could work. Production shows it does.", ("See how a pod works", "/services/fde-ai-engineering"))
            + framework() + services() + architecture() + trust() + outcomes() + action() + featured() + why()
            + dark_band("Bring us the AI workflow that matters most, or the pilot that stalled.", ("Talk to Our AI Experts", "#talk"),
                        "In a 60 minute working session, a senior FDE lead will look at your workflow, systems and metric and tell you plainly whether it can reach production.")
            + partners()
            + contact("Talk to our AI experts", "Tell us the workflow, the systems it touches and the result you need. A senior FDE lead will come back with a scoped first step."))
    return H.page(P.FINAL, hero_html=hero(), main=main, title="AI | Prolifics",
                  desc="Prolifics AI and data: Ground, Connect, Prove. Data platforms, analytics, machine learning and generative AI, grounded in governed data, connected to your systems and proven before release.",
                  extra_css=P.PCSS + css, extra_js=P.PJS + JS)
