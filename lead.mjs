// Shared lead intake function for all six local-service sites.
const MARKETS = {
  "greeley-well-drilling": { market: "Greeley, CO Water Well Drilling", towns: ["greeley","windsor","evans","eaton","severance","johnstown","milliken","fort lupton","lasalle","la salle","kersey","ault","weld"], zips: ["80631","80632","80633","80634","80550","80551","80615","80620","80621","80623","80624","80642","80643","80644","80645","80646","80648","80649","80651","80612","80534","80516","80513","80530","80514"] },
  "abilene-septic": { market: "Abilene, TX Septic System Installation", towns: ["abilene","merkel","clyde","baird","tuscola","buffalo gap","hawley","anson","tye","potosi","impact","taylor county","jones county"], zips: ["79601","79602","79603","79604","79605","79606","79607","79608","79697","79698","79699","79536","79510","79504","79562","79525","79508","79501","79563"] },
  "pueblo-pole-barns": { market: "Pueblo, CO Pole Barns", towns: ["pueblo","pueblo west","rye","colorado city","beulah","avondale","boone","fowler","canon city","cañon city","florence","walsenburg"], zips: ["81001","81002","81003","81004","81005","81006","81007","81008","81009","81010","81011","81012","81019","81022","81023","81025","81069","81062","81212","81215","81226","81089"] },
  "twin-falls-trees": { market: "Twin Falls, ID Tree Removal", towns: ["twin falls","kimberly","filer","buhl","jerome","burley","rupert","wendell","gooding","hansen","shoshone","magic valley"], zips: ["83301","83303","83316","83328","83318","83338","83341","83343","83350","83330","83334","83352","83324"] },
  "cheyenne-retaining-walls": { market: "Cheyenne, WY Retaining Walls", towns: ["cheyenne","ranchettes","south greeley","fox farm","fox farm-college","burns","pine bluffs","albin","carpenter","hillsdale","laramie","granite","laramie county"], zips: ["82001","82002","82003","82005","82006","82007","82008","82009","82010","82059","82053","82050","82054","82055","82070","82072","82073"] },
  "longview-concrete": { market: "Longview, TX Concrete Driveways", towns: ["longview","kilgore","white oak","hallsville","gladewater","marshall","gilmer","henderson","lakeport","diana","liberty city","gregg","harrison"], zips: ["75601","75602","75603","75604","75605","75606","75607","75608","75615","75662","75663","75693","75650","75647","75670","75671","75672","75644","75656","75657","75652"] },
};

const SPAM_WORDS = ["seo","backlink","guest post","crypto","bitcoin","casino","viagra","cialis","loan","forex","porn","xxx","onlyfans","telegram","whatsapp me","rank your website","web design services","marketing agency","link building","escort","click here","buy now","make money"];

function json(status, body) {
  return new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });
}

function detectSite(req, body) {
  if (body.site && MARKETS[body.site]) return body.site;
  let host = (req.headers.get("x-forwarded-host") || req.headers.get("host") || "").toLowerCase();
  try { host += " " + new URL(req.url).hostname.toLowerCase(); } catch {}
  if (process.env.SITE_KEY && MARKETS[process.env.SITE_KEY]) return process.env.SITE_KEY;
  for (const k of Object.keys(MARKETS)) if (host.startsWith(k)) return k;
  return Object.keys(MARKETS).find((k) => host.includes(k)) || "unknown";
}

function scoreLead(d, siteKey) {
  const m = MARKETS[siteKey];
  let score = 0;
  const reasons = [];
  const loc = String(d.city_zip || "").toLowerCase();
  const zip = (loc.match(/\b\d{5}\b/) || [])[0];
  if (m && ((zip && m.zips.includes(zip)) || m.towns.some((t) => loc.includes(t)))) { score += 30; reasons.push("local"); }
  else if (m && zip && m.zips.some((z) => z.slice(0, 3) === zip.slice(0, 3))) { score += 15; reasons.push("nearby"); }
  else if (loc.trim()) { score += 5; }

  const tl = String(d.timeline || "").toLowerCase();
  if (/emerg|asap|urgent|immediate|today|this week|24|48/.test(tl)) { score += 25; reasons.push("urgent"); }
  else if (/1|2|4|month|soon|within/.test(tl)) { score += 18; reasons.push("soon"); }
  else if (/plan|research|quote|flex|3|6|later|not sure/.test(tl)) { score += 8; }
  else if (tl) { score += 5; }

  const digits = String(d.phone || "").replace(/\D/g, "");
  const n = digits.length === 11 && digits.startsWith("1") ? digits.slice(1) : digits;
  const phoneOk = n.length === 10 && !/^(\d)\1{9}$/.test(n) && !/^[01]/.test(n) && !/^[01]/.test(n.slice(3)) && n !== "1234567890";
  if (phoneOk) { score += 20; reasons.push("valid phone"); }

  const email = String(d.email || "").trim();
  if (/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email)) { score += 5; }

  const details = String(d.details || "").trim();
  if (details.length >= 120) score += 15;
  else if (details.length >= 40) score += 10;
  else if (details.length >= 10) score += 5;

  if (String(d.project_type || "").trim()) score += 5;

  const blob = [d.name, d.email, d.details, d.project_type, d.city_zip].map((x) => String(x || "").toLowerCase()).join(" ");
  const hits = SPAM_WORDS.filter((w) => blob.includes(w)).length;
  const urls = (blob.match(/https?:\/\/|www\./g) || []).length;
  if (hits) { score -= 30 * hits; reasons.push("spam keywords"); }
  if (urls >= 2) { score -= 30; reasons.push("multiple links"); }
  if (/[\u0400-\u04FF\u4E00-\u9FFF]/.test(blob)) { score -= 20; }

  score = Math.max(0, Math.min(100, score));
  const tier = score >= 70 ? "hot" : score >= 45 ? "warm" : score >= 25 ? "low" : "spam";
  return { score, tier, reasons };
}

export default async (req) => {
  if (req.method !== "POST") return json(405, { ok: false, message: "Method not allowed" });
  let d = {};
  try {
    const ct = req.headers.get("content-type") || "";
    if (ct.includes("application/json")) d = await req.json();
    else d = Object.fromEntries((await req.formData()).entries());
  } catch { return json(400, { ok: false, message: "Invalid request body" }); }

  // Honeypot: pretend success, forward nothing.
  if (String(d.company_website || "").trim()) return json(200, { ok: true, tier: "received", message: "Thanks! Your request was received." });

  const name = String(d.name || "").trim();
  const phone = String(d.phone || "").trim();
  const details = String(d.details || "").trim();
  const missing = [];
  if (name.length < 2) missing.push("name");
  if (phone.replace(/\D/g, "").length < 7) missing.push("phone");
  if (details.length < 3) missing.push("project details");
  if (missing.length) return json(400, { ok: false, message: "Please provide your " + missing.join(", ") + "." });

  const siteKey = detectSite(req, d);
  const market = MARKETS[siteKey]?.market || siteKey;
  const { score, tier } = scoreLead(d, siteKey);

  const row = {
    site_key: siteKey,
    market,
    score,
    tier,
    name: name.slice(0, 120),
    phone: phone.slice(0, 40),
    email: String(d.email || "").trim().slice(0, 160) || null,
    city_zip: String(d.city_zip || "").trim().slice(0, 120) || null,
    project_type: String(d.project_type || "").trim().slice(0, 120) || null,
    timeline: String(d.timeline || "").trim().slice(0, 80) || null,
    details: details.slice(0, 3000),
    estimate: String(d.estimate || "").trim().slice(0, 500) || null,
  };

  // Persist every genuine submission (hot/warm/low/spam) to Supabase Postgres.
  let saved = false;
  const sbUrl = (process.env.SUPABASE_URL || "").replace(/\/+$/, "");
  const sbKey = process.env.SUPABASE_ANON_KEY || "";
  if (sbUrl && sbKey) {
    try {
      const r = await fetch(sbUrl + "/rest/v1/local_service_leads", {
        method: "POST",
        headers: { apikey: sbKey, authorization: "Bearer " + sbKey, "content-type": "application/json", prefer: "return=minimal" },
        body: JSON.stringify(row),
      });
      saved = r.status === 201 || r.status === 200;
      if (!saved) console.log("supabase insert failed", r.status, (await r.text().catch(() => "")).slice(0, 300));
    } catch (e) { console.log("supabase insert error", e?.message); }
  } else {
    console.log("supabase env not configured");
  }

  // Optional legacy webhook forwarding for hot/warm leads (only if configured).
  let forwarded = false;
  if (tier === "hot" || tier === "warm") {
    const url = process.env.LEAD_WEBHOOK_URL;
    const secret = process.env.LEAD_WEBHOOK_SECRET;
    if (url && secret) {
      try {
        const r = await fetch(url, { method: "POST", headers: { "content-type": "application/json", authorization: "Bearer " + secret }, body: JSON.stringify({ ...row, site: siteKey, submitted_at: new Date().toISOString() }) });
        forwarded = r.ok;
        if (!r.ok) console.log("webhook status", r.status);
      } catch (e) { console.log("webhook error", e?.message); }
    }
  }
  console.log(JSON.stringify({ site: siteKey, score, tier, saved, forwarded }));
  if (!saved) return json(502, { ok: false, tier, saved: false, message: "We couldn't save your request. Please try again." });
  return json(200, { ok: true, tier, saved: true, message: "Thanks! Your estimate request was received. A local pro will follow up soon." });
};

export const config = { path: "/api/lead" };
