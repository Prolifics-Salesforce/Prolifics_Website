// Vercel serverless function: article, item and event pages, rendered on the server (30 Nov 2026).
//   /resources/article/<slug>, /resources/item/<slug> and /events/<slug> are rewritten here (dist/vercel.json):
//   GET /api/page?kind=article|item|event&slug=<slug>
// Before this, those addresses served an empty page shell that a script filled in, so a crawler that does not run
// JavaScript (most AI crawlers, link previews) saw the generic title and no text. This function takes the same shell
// (built by build_site.py into _shells.json), reads the item from HubSpot through the functions the site already
// uses, and writes the title, description, canonical and social tags, structured data and the full text into the
// HTML. The page script sees data-ssr on the container and leaves the content alone; it still adds the related list.
// An unknown slug answers 404 with the "not available" page. Cached at the edge for a minute, like the JSON.
const SHELLS = require("./_shells.json");
const resources = require("./resources.js"), happenings = require("./happenings.js");

const SLUG = /^[a-z0-9][a-z0-9_-]{0,199}$/i;
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const text = (html) => String(html || "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/\s+/g, " ").trim();
const short = (s, n) => { const t = String(s || "").replace(/\s+/g, " ").trim(); return t.length <= n ? t : t.slice(0, n).replace(/\s+\S*$/, "") + "..."; };
const isoDay = (s) => (/^(\d{4})-(\d{2})-(\d{2})/.exec(s || "") || [])[0] || "";
function longDay(s) { const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(s || ""); return m ? MONTHS[+m[2] - 1] + " " + +m[3] + ", " + m[1] : ""; }
function longMs(ms) { const d = new Date(ms); return MONTHS[d.getUTCMonth()] + " " + d.getUTCDate() + ", " + d.getUTCFullYear(); }
function when(x) {
  if (x.startDate == null) return "";
  return x.endDate == null || x.endDate <= x.startDate ? longMs(x.startDate) : longMs(x.startDate) + " to " + longMs(x.endDate);
}

// Replace exactly one occurrence, or leave the page as it was if the shell changed shape.
function put(html, from, to) { const i = html.indexOf(from); return i < 0 ? html : html.slice(0, i) + to + html.slice(i + from.length); }

function head(html, o) {
  html = html.replace(/<title>[\s\S]*?<\/title>/, "<title>" + esc(o.title) + " | Prolifics</title>");
  html = html.replace(/(<meta name="description" content=")[^"]*(">)/, "$1" + esc(o.desc) + "$2");
  html = html.replace(/(<meta property="og:title" content=")[^"]*(">)/, "$1" + esc(o.title) + " | Prolifics$2");
  html = html.replace(/(<meta name="twitter:title" content=")[^"]*(">)/, "$1" + esc(o.title) + " | Prolifics$2");
  html = html.replace(/(<meta property="og:description" content=")[^"]*(">)/, "$1" + esc(o.desc) + "$2");
  html = html.replace(/(<meta name="twitter:description" content=")[^"]*(">)/, "$1" + esc(o.desc) + "$2");
  html = html.replace(/(<meta property="og:type" content=")[^"]*(">)/, "$1" + o.ogType + "$2");
  if (o.image) {
    html = html.replace(/(<meta property="og:image" content=")[^"]*(">)/, "$1" + esc(o.image) + "$2").replace(/(<meta name="twitter:image" content=")[^"]*(">)/, "$1" + esc(o.image) + "$2");
    html = html.replace(/<meta property="og:image:(width|height)" content="[^"]*">/g, "");
  }
  const extra = '<link rel="canonical" href="' + esc(o.url) + '"><meta property="og:url" content="' + esc(o.url) + '">'
    + '<script type="application/ld+json">' + JSON.stringify(o.ld).replace(/</g, "\\u003c") + "</script>";
  html = put(html, "</head>", extra + "</head>");
  html = html.replace(/(<[^>]*aria-current="page"[^>]*>)[^<]*(<)/, "$1" + esc(o.title) + "$2");   // the last crumb
  return html.replace(/<noscript><p class="(?:rs|hp)-note">[\s\S]*?<\/noscript>/g, "");
}

function article(html, x, base, kind) {
  const url = base + "/resources/" + (kind === "item" ? "item" : "article") + "/" + x.slug, day = isoDay(x.date);
  const desc = short(x.summary || x.excerpt || text(x.body), 190) || "From the Prolifics resource center.";
  const ld = x.video
    ? { "@context": "https://schema.org", "@type": "VideoObject", name: x.title, description: desc, embedUrl: "https://www.youtube-nocookie.com/embed/" + x.video,
        thumbnailUrl: (x.image && (x.image.thumb || x.image.url)) || "https://i.ytimg.com/vi/" + x.video + "/hqdefault.jpg", uploadDate: day || undefined }
    : { "@context": "https://schema.org", "@type": "Article", headline: x.title, description: desc, datePublished: day || undefined, image: x.image ? x.image.url : undefined,
        mainEntityOfPage: url, author: { "@type": "Organization", name: "Prolifics" }, publisher: { "@type": "Organization", name: "Prolifics" } };
  html = head(html, { title: x.title, desc, url, image: x.image && x.image.url, ogType: "article", ld });
  let fig = "";
  if (x.video) fig = '<figure class="rs-fig vid" id="rs-fig"><iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(x.video) + '" title="' + esc(x.title)
    + '" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></figure>';
  else if (x.image) fig = '<figure class="rs-fig" id="rs-fig"><img src="' + esc(x.image.url) + '" alt="' + esc(x.image.alt || "") + '"></figure>';
  const file = x.file && /^https:\/\//i.test(x.file) ? '<a class="btn btn-p rs-open" href="' + esc(x.file) + '" download rel="noopener">Download</a>' : "";
  html = put(html, '<p class="rs-note" id="rs-wait">Loading</p>', '<p class="rs-note" id="rs-wait" hidden>Loading</p>');
  html = put(html, '<article class="rs-art" id="rs-article" hidden>', '<article class="rs-art" id="rs-article" data-ssr="1" data-type="' + esc(x.type ? x.type.slug : "") + '">');
  html = put(html, '<p class="kick" id="rs-type"></p>', '<p class="kick" id="rs-type">' + esc(x.type ? x.type.label : "Resource") + "</p>");
  html = put(html, '<h1 id="rs-title"></h1>', '<h1 id="rs-title">' + esc(x.title) + "</h1>");
  html = put(html, '<p class="rs-date" id="rs-date"></p>', longDay(x.date) ? '<p class="rs-date" id="rs-date">' + longDay(x.date) + "</p>" : '<p class="rs-date" id="rs-date" hidden></p>');
  if (x.summary) html = put(html, '<p class="ph-lead rs-sum" id="rs-sum" hidden></p>', '<p class="ph-lead rs-sum" id="rs-sum">' + esc(x.summary) + "</p>");
  if (fig) html = put(html, '<figure class="rs-fig" id="rs-fig" hidden></figure>', fig);
  return put(html, '<div class="rs-body" id="rs-body"></div>', '<div class="rs-body" id="rs-body">' + (x.body || "") + "</div>" + file);
}

function event(html, x, base) {
  const url = base + "/events/" + x.slug, s = String(x.status || "").toLowerCase(), past = s === "past", open = x.canRegister && !past;
  const desc = short(x.summary || text(x.body), 190) || "An event from Prolifics.";
  const online = /webinar|online|virtual/i.test((x.type || "") + " " + (x.location || ""));
  const ld = { "@context": "https://schema.org", "@type": "Event", name: x.name, description: desc, url,
    startDate: x.startDate != null ? new Date(x.startDate).toISOString() : undefined, endDate: x.endDate != null ? new Date(x.endDate).toISOString() : undefined,
    eventAttendanceMode: "https://schema.org/" + (online ? "OnlineEventAttendanceMode" : "OfflineEventAttendanceMode"),
    location: online ? { "@type": "VirtualLocation", url } : x.location ? { "@type": "Place", name: x.location, address: x.location } : undefined,
    image: x.image ? x.image.url : undefined, organizer: { "@type": "Organization", name: "Prolifics" } };
  html = head(html, { title: x.name, desc, url, image: x.image && x.image.url, ogType: "website", ld });
  const meta = [["When", when(x)], ["Where", x.location], ["Status", s === "live" ? "Live now" : past ? "Past" : ""]].filter((p) => p[1])
    .map((p) => "<div><dt>" + p[0] + "</dt><dd>" + esc(p[1]) + "</dd></div>").join("");
  const label = esc(x.buttonText || "Register");
  html = put(html, '<p class="hp-note" id="hp-wait">Loading</p>', '<p class="hp-note" id="hp-wait" hidden>Loading</p>');
  html = put(html, '<div class="hp-dg" id="hp-detail" hidden>', '<div class="hp-dg' + (open ? "" : " solo") + '" id="hp-detail" data-ssr="1">');
  html = put(html, '<p class="kick" id="hp-type"></p>', '<p class="kick" id="hp-type">' + esc(x.type || "Event") + "</p>");
  html = put(html, '<h1 id="hp-name"></h1>', '<h1 id="hp-name">' + esc(x.name) + "</h1>");
  html = put(html, '<dl class="hp-meta" id="hp-meta"></dl>', '<dl class="hp-meta" id="hp-meta"' + (meta ? "" : " hidden") + ">" + meta + "</dl>");
  if (x.image) html = put(html, '<figure class="hp-fig" id="hp-fig" hidden></figure>', '<figure class="hp-fig" id="hp-fig"><img src="' + esc(x.image.url) + '" alt="' + esc(x.image.alt || "") + '"></figure>');
  html = put(html, '<p class="ph-lead" id="hp-sum"></p>', x.summary ? '<p class="ph-lead" id="hp-sum">' + esc(x.summary) + "</p>" : '<p class="ph-lead" id="hp-sum" hidden></p>');
  html = put(html, '<div class="hp-body" id="hp-body"></div>', '<div class="hp-body" id="hp-body">' + (x.body || "") + "</div>");
  if (open) {
    const a = html.indexOf('<aside class="hp-reg" id="hp-reg" hidden>'), b = html.indexOf("</aside>", a);
    if (a > -1 && b > -1) {
      let reg = html.slice(a, b).replace('<aside class="hp-reg" id="hp-reg" hidden>', '<aside class="hp-reg" id="hp-reg">')
        .replace('<h2 id="hp-reg-h">Register</h2>', '<h2 id="hp-reg-h">' + label + "</h2>")
        .replace('name="happening" value=""', 'name="happening" value="' + esc(x.slug) + '"')
        .replace(/(<button class="btn btn-p" type="submit">)[^<]*(<\/button>)/, "$1" + label + "$2");
      html = html.slice(0, a) + reg + html.slice(b);
    }
  }
  return html;
}

function missing(html, kind) {
  const ev = kind === "event";
  html = html.replace(/<noscript><p class="(?:rs|hp)-note">[\s\S]*?<\/noscript>/g, "");
  html = put(html, "</head>", '<meta name="robots" content="noindex"></head>');
  return ev
    ? put(html, '<p class="hp-note" id="hp-wait">Loading</p>', '<p class="hp-note" id="hp-wait" data-ssr="1">This event is not available. <a href="/events">See all events</a></p>')
    : put(html, '<p class="rs-note" id="rs-wait">Loading</p>', '<p class="rs-note" id="rs-wait" data-ssr="1">This resource is not available. <a href="/resources#library">See all resources</a></p>');
}

module.exports = async function handler(req, res) {
  const send = (code, html, cache) => {
    res.statusCode = code;
    res.setHeader("Content-Type", "text/html; charset=utf-8");
    res.setHeader("Cache-Control", cache ? "public, s-maxage=60, stale-while-revalidate=300" : "no-store");
    res.end(req.method === "HEAD" ? "" : html);
  };
  if (req.method !== "GET" && req.method !== "HEAD") { res.setHeader("Allow", "GET"); return send(405, "Method not allowed"); }
  const q = new URL(req.url, "http://localhost").searchParams, kind = q.get("kind"), slug = q.get("slug") || "";
  const shell = SHELLS[kind === "event" ? "event" : kind === "item" ? "item" : kind === "article" ? "article" : ""];
  if (!shell) return send(404, "Not found");
  const host = String(req.headers["x-forwarded-host"] || req.headers.host || "").replace(/[^a-z0-9.:-]/gi, "");
  const base = (/^(localhost|127\.0\.0\.1)(:|$)/.test(host) ? "http://" : "https://") + host;
  try {
    const x = SLUG.test(slug) ? await (kind === "event" ? happenings.one(slug) : resources.one(slug)) : null;
    if (!x) return send(404, missing(shell, kind), true);
    return send(200, kind === "event" ? event(shell, x, base) : article(shell, x, base, kind), true);
  } catch (e) {
    // HubSpot could not be read: serve the plain shell, whose script will try again in the browser.
    console.error("Page could not be rendered on the server: " + e.message);
    return send(200, shell, false);
  }
};
