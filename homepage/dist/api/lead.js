// Vercel serverless function: receives a lead form submission and sends it to HubSpot from the server.
// build_site.py copies this folder into dist/api, so it deploys with the site at /api/lead. No dependencies.
//
// The visitor's details go browser -> this function -> HubSpot Forms API (authenticated). No HubSpot script runs in
// the browser, so ad blockers cannot drop a lead, and only the fields listed in ALLOWED, plus the checked journey
// properties described below, ever leave this function.
//
// Environment variables (Vercel > Project > Settings > Environment Variables):
//   HUBSPOT_ACCESS_TOKEN  required. Service key or private app token with the "forms" scope. Never put it in the
//                       page or the repo. (HUBSPOT_TOKEN is accepted as an older name.)
//   HUBSPOT_FORM_ID     required. ID (GUID) of the HubSpot form that receives the submissions.
//   HUBSPOT_PORTAL_ID   Hub ID. Default 52356695 (Prolifics HubSpot Dev). Set the production ID at launch.
//   HUBSPOT_SUBSCRIPTION_ID   optional, numeric subscription type. When set and the visitor ticks the marketing box,
//                       the opt in is recorded against it.
//   HUBSPOT_INTEREST_PROPERTY optional. Internal name of the contact property for "Area of interest", for example
//                       area_of_interest. When not set, or when HubSpot does not accept the value for that
//                       property, the chosen area is written as the first line of the message instead.
//   HUBSPOT_DRY_RUN     "1" returns the payload without calling HubSpot (for local testing).
//
// Happenings registrations: when the form carries a "happening" field (the row's slug), the submission goes to that
// row's own HubSpot form. The form ID is looked up here from the HubDB table; one sent by the browser is never used.
//
// Journey before the form (29 Nov 2026): the browser may also send "journey" (pages viewed on this site, kept by
// consent.js only with analytics consent) and "first_touch" (landing page, referrer, UTM values). Both are checked
// and trimmed here, then written to these contact properties in the same submission:
//   pre_submission_journey (multi-line text, one "time | title | path" line per page), pages_viewed_before_form
//   (number), first_page_seen, last_resource_viewed (last path under /resources/ or /events/), first_referrer,
//   first_utm_source, first_utm_medium, first_utm_campaign (single-line text).
// They are sent only to the portals in JOURNEY_PORTALS (the sandbox, 52356695), because the properties must exist
// there first: add the production Hub ID once they are created in production. If HubSpot refuses them, the lead is
// sent again without them, so a missing property never loses a lead.
// context.hutk (the hubspotutk cookie) is passed on when the browser has one.
//
// The HubSpot form must have reCAPTCHA off: HubSpot rejects server submissions otherwise.
// Nothing a visitor typed is written to the logs: errors log the HubSpot status and error types only.
//
// Requests: JSON { fields: {...}, context: { pageUri, pageName } } from pages.js, answered with JSON; or a plain form
// post (visitor without JavaScript), answered with a redirect to /thank-you.

const hubdb = require("./_hubdb.js");
const GUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const ALLOWED = ["firstname", "lastname", "email", "phone", "company", "jobtitle", "country", "message"];   // default HubSpot contact properties
const MAX = { message: 5000 };
const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/;

function clean(v, max) { return v == null ? "" : String(v).trim().slice(0, max || 500); }

// Rate limit (30 Nov 2026): at most LIMIT submissions per address in WINDOW. The count lives in this function
// instance's memory, so it slows a burst from one address but is not a hard guarantee across instances: a store
// shared by all instances (Vercel KV or the firewall's rate limit rule) is the stronger version of this.
const LIMIT = 5, WINDOW = 10 * 60 * 1000, hits = new Map();
function limited(ip) {
  const now = Date.now(), list = (hits.get(ip) || []).filter((t) => now - t < WINDOW);
  if (hits.size > 5000) hits.clear();
  if (list.length >= LIMIT) { hits.set(ip, list); return true; }
  list.push(now); hits.set(ip, list); return false;
}

const JOURNEY_PORTALS = ["52356695"];   // Prolifics HubSpot Dev (sandbox) only, for now
const PATH = /^\/[A-Za-z0-9\-._~\/%]*$/, HUTK = /^[0-9a-f]{32}$/i;
// one line, and "|" stays the column separator: "Contact | Prolifics" is written "Contact - Prolifics"
const line = (s, max) => clean(s, max).replace(/\s*\|\s*/g, " - ").replace(/\s+/g, " ");
const stamp = (ms) => new Date(ms).toISOString().slice(0, 16).replace("T", " ") + " UTC";
const okTime = (t) => Number.isFinite(t) && t > 1.6e12 && t < Date.now() + 864e5;

// Contact properties for the journey, or {} when there is nothing valid to send.
function journeyFields(rawList, rawFirst) {
  const out = {};
  const list = (Array.isArray(rawList) ? rawList.slice(-30) : [])
    .filter((e) => e && typeof e === "object" && typeof e.path === "string" && e.path.length <= 200 && PATH.test(e.path) && okTime(Number(e.ts)))
    .map((e) => ({ path: e.path, title: line(e.title, 120), ts: Number(e.ts) }));
  if (list.length) {
    out.pre_submission_journey = list.map((e) => stamp(e.ts) + " | " + (e.title || "(no title)") + " | " + e.path).join("\n");
    out.pages_viewed_before_form = String(list.length);
    const res = list.filter((e) => /^\/(resources|events)\/./.test(e.path)).pop();
    if (res) out.last_resource_viewed = res.path;
  }
  const f = rawFirst && typeof rawFirst === "object" && !Array.isArray(rawFirst) ? rawFirst : {};
  const landing = typeof f.landing === "string" && f.landing.length <= 200 && PATH.test(f.landing) ? f.landing : (list[0] || {}).path;
  if (landing) out.first_page_seen = landing;
  const ref = line(f.referrer, 300);
  if (/^https?:\/\/[^\s?#]+$/i.test(ref)) out.first_referrer = ref;
  for (const k of ["utm_source", "utm_medium", "utm_campaign"]) { const x = line(f[k], 120); if (x) out["first_" + k] = x; }
  return out;
}

async function post(url, token, payload) {
  const r = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer " + token },
    body: JSON.stringify(payload),
  });
  const body = r.ok ? {} : await r.json().catch(() => ({}));
  return { ok: r.ok, status: r.status, types: (body.errors || []).map((e) => e.errorType) };
}

module.exports = async function handler(req, res) {
  const isForm = /application\/x-www-form-urlencoded/i.test(req.headers["content-type"] || "");
  const reply = (code, obj) => {
    res.setHeader("Cache-Control", "no-store");
    if (isForm) {   // no JavaScript in the browser: answer with a page, not JSON
      res.statusCode = 303; res.setHeader("Location", code === 200 ? "/thank-you" : "/contact"); return res.end();
    }
    res.statusCode = code; res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(obj));
  };

  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return reply(405, { ok: false, error: "Method not allowed" }); }

  // Only this site's own pages may post here.
  const origin = req.headers.origin, host = req.headers["x-forwarded-host"] || req.headers.host;
  if (origin && origin !== "https://" + host && origin !== "http://" + host) return reply(403, { ok: false, error: "Origin not allowed" });

  let body = req.body, input, ctx = {};
  if (typeof body === "string") {
    if (isForm) body = Object.fromEntries(new URLSearchParams(body));
    else { try { body = JSON.parse(body); } catch { body = null; } }
  }
  let extra = {};
  if (isForm) input = body;
  else { input = body && body.fields; ctx = (body && body.context) || {}; extra = journeyFields(body && body.journey, body && body.first_touch); }
  if (!input || typeof input !== "object" || Array.isArray(input)) return reply(400, { ok: false, error: "Expected form fields" });

  // Honeypot: bots fill the hidden field. Answer as if it worked, send nothing.
  if (input.website_url) return reply(200, { ok: true });
  if (process.env.HUBSPOT_DRY_RUN !== "1" && limited((req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "unknown"))
    return reply(429, { ok: false, error: "Too many requests. Please try again in a few minutes." });

  const v = {};
  for (const n of ALLOWED) { const x = clean(input[n], MAX[n]); if (x) v[n] = x; }
  if (!v.firstname || !v.lastname) return reply(400, { ok: false, error: "First and last name are required" });
  if (!EMAIL.test(v.email || "")) return reply(400, { ok: false, error: "A valid email is required" });

  const portal = process.env.HUBSPOT_PORTAL_ID || "52356695";
  if (!JOURNEY_PORTALS.includes(portal)) extra = {};
  const interest = clean(input.interest, 80), prop = process.env.HUBSPOT_INTEREST_PROPERTY;
  const toFields = (asProperty, withJourney) => {
    const f = Object.assign({}, v, withJourney ? extra : {});
    if (interest && asProperty) f[prop] = interest;
    else if (interest) f.message = ("Area of interest: " + interest + (v.message ? "\n\n" + v.message : "")).slice(0, MAX.message);
    return Object.keys(f).map((name) => ({ objectTypeId: "0-1", name, value: f[name] }));
  };

  // HubSpot answers 200 but silently discards a submission whose page address is on a shared preview host
  // (*.vercel.app): tested 25 Nov 2026, localhost and prolifics.com addresses were kept. On those hosts the address
  // goes into the page name instead, so preview deployments can be tested. A real domain is sent normally.
  let pageUri = clean(ctx.pageUri || req.headers.referer, 2000), pageName = clean(ctx.pageName, 300);
  if (/^https?:\/\/[^\/]*\.vercel\.app(\/|$)/i.test(pageUri)) {
    pageName = ((pageName ? pageName + " " : "") + "(" + pageUri.replace(/^https?:\/\//i, "").split(/[?#]/)[0] + ")").slice(0, 300);
    pageUri = "";
  }

  const payload = {
    submittedAt: Date.now(),
    fields: toFields(Boolean(prop), true),
    context: {
      hutk: HUTK.test(ctx.hutk || "") ? ctx.hutk : undefined,
      pageUri: pageUri || undefined,
      pageName: pageName || undefined,
      ipAddress: (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || undefined,
    },
  };
  const sub = Number(process.env.HUBSPOT_SUBSCRIPTION_ID), optIn = ["true", "on"].includes(String(input.marketing_opt_in));
  const consent = {
    consentToProcess: true, text: "I agree that Prolifics may use these details to respond to my request.",
    communications: sub && optIn ? [{ value: true, subscriptionTypeId: sub, text: "Send me Prolifics insights and event invitations." }] : [],
  };
  if (sub && optIn) payload.legalConsentOptions = { consent };

  if (process.env.HUBSPOT_DRY_RUN === "1") return reply(200, { ok: true, dryRun: true, payload });

  const token = process.env.HUBSPOT_ACCESS_TOKEN || process.env.HUBSPOT_TOKEN;
  let formId = process.env.HUBSPOT_FORM_ID;
  if (!token || !formId) {
    console.error("Lead form is not configured: set HUBSPOT_ACCESS_TOKEN and HUBSPOT_FORM_ID.");
    return reply(500, { ok: false, error: "The form is not configured" });
  }
  const happening = clean(input.happening, 120);
  if (happening) {
    let row = null;
    try { row = await hubdb.find(happening); } catch (e) { console.error("Happenings lookup failed: " + e.message); }
    if (!row || !GUID.test(row.formId)) return reply(400, { ok: false, error: "Registration is not open for this event" });
    formId = row.formId;
  }
  const url = "https://api.hsforms.com/submissions/v3/integration/secure/submit/" + portal + "/" + formId;
  try {
    let r = await post(url, token, payload);
    if (!r.ok && r.types.some((t) => /^MISSING_PROCESSING_CONSENT/.test(t)) && !payload.legalConsentOptions) {
      // The HubSpot form has consent options turned on. The visitor accepted the notice under the button: say so.
      payload.legalConsentOptions = { consent };
      r = await post(url, token, payload);
    }
    let withJourney = Object.keys(extra).length > 0;
    if (!r.ok && withJourney && r.status === 400) {
      // HubSpot refused the submission with the journey properties (most likely one does not exist in this portal
      // yet): keep the lead and send it without them.
      console.warn("HubSpot did not accept the journey properties (" + r.types.join(", ") + "); sending the lead without them.");
      withJourney = false;
      payload.fields = toFields(Boolean(prop), false);
      r = await post(url, token, payload);
    }
    if (!r.ok && interest && prop && r.status === 400) {
      // HubSpot refused the area of interest as a property (unknown property or value): keep the lead, put it in the message.
      console.warn("HubSpot did not accept " + prop + " (" + r.types.join(", ") + "); sending the area of interest in the message.");
      payload.fields = toFields(false, withJourney);
      r = await post(url, token, payload);
    }
    if (r.ok) return reply(200, { ok: true });
    console.error("HubSpot rejected a submission: status " + r.status + ", " + (r.types.join(", ") || "no error type"));
    return reply(r.status === 429 ? 503 : 502, { ok: false, error: "HubSpot did not accept the submission" });
  } catch (e) {
    console.error("HubSpot request failed: " + (e && e.name));
    return reply(502, { ok: false, error: "Could not reach HubSpot" });
  }
};
