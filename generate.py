#!/usr/bin/env python3
"""Generate 6 local-service lead-gen sites. Usage: python3 generate.py [urls.json]"""
import json, os, sys, shutil, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "sites"
urls = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else {}
e = html.escape

def slug(s):
    import re
    return re.sub(r"-+", "-", "".join(c if c.isalnum() else "-" for c in s.lower())).strip("-")

SITES = [
 dict(key="greeley-well-drilling", name="Greeley Well Drilling", city="Greeley", state="CO", region="Weld County",
  trade="Water Well Drilling", c1="#0b4f6c", c2="#01baef", c3="#e8f6fb", accent="#f4a300",
  towns=["Greeley","Windsor","Evans","Eaton","Severance","Johnstown","Milliken","Fort Lupton","LaSalle","Kersey","Ault"],
  services=[("Residential Water Well Drilling","Private drinking-water wells drilled, cased and developed for rural homes and acreages around Greeley."),
            ("Agricultural & Livestock Wells","High-capacity irrigation and stock wells sized for Weld County farms, dairies and feed operations."),
            ("Well Pump Installation & Repair","Submersible pump replacement, pressure tank service, and no-water troubleshooting."),
            ("Well Rehabilitation & Deepening","Restoring yield on aging or sand-producing wells, including redevelopment and deepening."),
            ("Water Quality Testing","Testing for bacteria, nitrates, hardness and other common Front Range groundwater concerns."),
            ("Permitting & DWR Well Logs","Help navigating Colorado Division of Water Resources well permits and completion reports.")],
  hero="Private water well drilling for homes, farms and ranches across Greeley and Weld County.",
  est=dict(label="Estimated well project cost", unit="depth", umin=100, umax=900, udef=350, ulabel="Estimated well depth (feet)",
           types=[("New residential well",55,95,2500),("Agricultural / livestock well",70,120,6000),("Pump replacement / repair",0,0,1800),("Well rehabilitation / deepening",35,70,2000)],
           tlabel="Project type", note="Typical northern Colorado ranges per drilled foot plus pump, casing and permit costs. Actual depth depends on the aquifer under your property."),
  faq=[("Do I need a permit to drill a water well in Weld County?","Yes. In Colorado, new wells generally require a well permit from the Colorado Division of Water Resources (DWR) before drilling, and the driller files a completion report afterward. Permit type depends on lot size and intended use."),
       ("How deep are water wells around Greeley?","Depths vary widely across Weld County depending on whether the well taps shallow alluvial groundwater or deeper bedrock aquifers such as the Denver Basin. A local driller can review nearby well logs to estimate depth."),
       ("Why does my well water smell or taste different?","Common causes include iron, manganese, sulfur, hardness or bacteria. Water testing identifies the issue so treatment can be matched to it."),
       ("How long does drilling take?","Many residential wells are drilled in a few days, but scheduling, permitting, pump installation and water testing add time. Ask for a timeline with your estimate.")]),
 dict(key="abilene-septic", name="Abilene Septic Installation", city="Abilene", state="TX", region="Taylor & Jones County",
  trade="Septic System Installation", c1="#3e5c2b", c2="#8fbf5a", c3="#f1f6ea", accent="#c9772b",
  towns=["Abilene","Merkel","Clyde","Baird","Tuscola","Buffalo Gap","Hawley","Anson","Tye","Potosi","Impact"],
  services=[("Aerobic Septic Systems","Aerobic treatment units (ATUs) with spray distribution, commonly used where West Texas soils drain poorly."),
            ("Conventional Septic Installation","Traditional tank and drain field systems designed for suitable soils and lot sizes."),
            ("Soil Perc Testing & Site Evaluation","Soil and site evaluations that determine which system type your property can support."),
            ("Drain Field Replacement","Repair or replacement of failed leach fields and spray areas."),
            ("Septic Tank Pumping & Inspection","Routine pumping and inspections for home sales, maintenance and troubleshooting."),
            ("TCEQ Permitting & Design","Design and permit paperwork through the local permitting authority under TCEQ rules.")],
  hero="Septic system installation, repair and permitting for homes and acreage around Abilene, Texas.",
  est=dict(label="Estimated septic project cost", unit="bedrooms", umin=1, umax=6, udef=3, ulabel="Number of bedrooms",
           types=[("Aerobic septic system (new)",900,1500,7500),("Conventional septic system (new)",600,1100,5000),("Drain field replacement",500,900,3500),("Tank pumping & inspection",0,0,350)],
           tlabel="Project type", note="Typical West Texas installed ranges. Soil conditions, system type and permit requirements can move the price."),
  faq=[("Do I need a permit for a septic system in Taylor County?","Yes. On-site sewage facilities in Texas are regulated under TCEQ rules and permitted by the local authorized agent, often the county. A site and soil evaluation is typically required before installation."),
       ("Aerobic or conventional septic system?","It depends on your soil and lot. Much of the Abilene area has tight clay soils that drain slowly, which is one reason aerobic systems with surface spray are common. A site evaluation determines what is allowed."),
       ("How often should a septic tank be pumped?","Many households pump every 3 to 5 years, depending on tank size and usage. Aerobic systems also need periodic maintenance checks."),
       ("What are signs of septic failure?","Slow drains, sewage odors, soggy or unusually green areas over the drain field, and surfacing wastewater are common warning signs.")]),
 dict(key="pueblo-pole-barns", name="Pueblo Pole Barns", city="Pueblo", state="CO", region="Pueblo County",
  trade="Pole Barns", c1="#7a2e1d", c2="#d98b4a", c3="#fbf1e8", accent="#2f4858",
  towns=["Pueblo","Pueblo West","Rye","Colorado City","Beulah","Avondale","Boone","Fowler","Canon City","Florence","Walsenburg"],
  services=[("Custom Post-Frame Pole Barns","Post-frame buildings designed around your use, size and site on the southern Colorado plains."),
            ("Barndominium Shells","Post-frame shells ready for finishing as a home, shop or mixed-use space."),
            ("Horse Barns & Riding Arenas","Stalls, tack rooms and covered arenas built for horses and livestock."),
            ("Farm & Equipment Storage Buildings","Wide-span storage for tractors, hay, trailers and equipment."),
            ("Detached Shops & Garages","Workshops and garages with tall doors, insulation and electrical options."),
            ("Snow-Load & Wind-Rated Engineering","Engineered designs that account for local snow and wind loads.")],
  hero="Custom post-frame pole barns, shops and barndominium shells across Pueblo and southern Colorado.",
  est=dict(label="Estimated pole barn cost", unit="sqft", umin=400, umax=8000, udef=1800, ulabel="Building size (square feet)",
           types=[("Basic pole barn / storage",18,32,0),("Detached shop or garage",28,48,0),("Horse barn / riding arena",25,50,0),("Barndominium shell",35,60,0)],
           tlabel="Building type", note="Typical southern Colorado post-frame ranges per square foot for the shell. Concrete, insulation, doors and utilities change the total."),
  faq=[("Do I need a building permit for a pole barn in Pueblo County?","Most permanent structures require a building permit from the local building department, and rural parcels may have zoning or setback rules. Requirements vary between Pueblo County, Pueblo West and nearby towns."),
       ("How are pole barns engineered for snow and wind?","Post-frame buildings are designed for the ground snow load and wind speed of the site. Higher elevations like Rye and Beulah can see heavier snow loads than the plains around Pueblo."),
       ("Do I need a concrete slab?","Not always. Many storage barns use a gravel floor, while shops, garages and barndominiums often use concrete."),
       ("How long does a pole barn take to build?","Once permits and materials are ready, many post-frame buildings are erected in days to a few weeks depending on size and finishes.")]),
 dict(key="twin-falls-trees", name="Twin Falls Tree Removal", city="Twin Falls", state="ID", region="Magic Valley",
  trade="Tree Removal", c1="#1f4d2e", c2="#6aa84f", c3="#eef6ec", accent="#b5651d",
  towns=["Twin Falls","Kimberly","Filer","Buhl","Jerome","Burley","Rupert","Wendell","Gooding","Hansen","Shoshone"],
  services=[("Hazardous & Emergency Tree Removal","Removal of leaning, dead or storm-damaged trees threatening homes, power lines or roads."),
            ("Large Tree Felling & Rigging","Sectional removal and rigging for large trees in tight spaces near structures."),
            ("Stump Grinding & Removal","Grinding stumps below grade so you can replant, sod or build."),
            ("Crown Thinning & Pruning","Structural pruning and thinning to improve tree health and reduce wind damage."),
            ("Storm Damage Cleanup","Clearing fallen limbs and trees after Magic Valley wind and snow storms."),
            ("Lot & Brush Clearing","Clearing trees, brush and debris for building sites, fence lines and acreage.")],
  hero="Safe tree removal, stump grinding and storm cleanup across Twin Falls and the Magic Valley.",
  est=dict(label="Estimated tree service cost", unit="trees", umin=1, umax=10, udef=1, ulabel="Number of trees",
           types=[("Small tree removal (under 30 ft)",250,500,0),("Medium tree removal (30-60 ft)",500,1100,0),("Large tree removal (over 60 ft)",1100,2500,0),("Stump grinding",100,300,0)],
           tlabel="Service type", note="Typical Magic Valley ranges per tree. Height, access, proximity to structures or power lines, and debris haul-off affect the price."),
  faq=[("When is the best time to remove or prune trees in Twin Falls?","Dormant-season work in late fall and winter is common for many deciduous trees, but hazardous trees should be addressed promptly regardless of season."),
       ("Do I need a permit to remove a tree?","Rules vary. Trees on private property are often the owner's decision, but trees in the city right-of-way or near utilities may require permission. Check with the city and call 811 before any digging or stump grinding."),
       ("What should I do if a tree falls on a power line?","Stay away and contact the utility company or 911. Tree crews should not work near energized lines."),
       ("Should I grind the stump after removal?","Grinding removes the visible stump and reduces tripping hazards, pests and new sprouting.")]),
 dict(key="cheyenne-retaining-walls", name="Cheyenne Retaining Walls", city="Cheyenne", state="WY", region="Laramie County",
  trade="Retaining Walls", c1="#4a3b32", c2="#b08d6a", c3="#f6f1ec", accent="#3d6b8c",
  towns=["Cheyenne","Ranchettes","South Greeley","Fox Farm-College","Burns","Pine Bluffs","Albin","Carpenter","Hillsdale","Laramie","Granite"],
  services=[("Segmental Concrete Block Walls","Interlocking block walls for yards, driveways and raised beds."),
            ("Natural Stone & Boulder Walls","Boulder and natural stone walls that fit Wyoming landscapes."),
            ("Timber & Railroad Tie Walls","Timber walls for garden terraces and lower-height grade changes."),
            ("Drainage & French Drain Systems","Drainage behind and around walls to relieve water pressure and prevent failure."),
            ("Slope Stabilization & Terracing","Terracing slopes to control erosion and create usable yard space."),
            ("Engineered Walls Over 4 Feet","Taller walls designed with engineering for soil and surcharge loads.")],
  hero="Retaining walls, drainage and slope stabilization for properties across Cheyenne and Laramie County.",
  est=dict(label="Estimated retaining wall cost", unit="sqft", umin=40, umax=2000, udef=250, ulabel="Wall face area (square feet)",
           types=[("Segmental concrete block wall",25,50,0),("Natural stone / boulder wall",35,75,0),("Timber / railroad tie wall",18,35,0),("Engineered wall over 4 ft",45,90,0)],
           tlabel="Wall type", note="Typical southeast Wyoming ranges per square foot of wall face. Height, drainage, access and engineering affect cost."),
  faq=[("Why do retaining walls fail in Cheyenne?","Poor drainage is a leading cause. Water trapped behind a wall adds pressure, and freeze-thaw cycles common on the high plains can worsen movement."),
       ("Do taller retaining walls need engineering?","Many jurisdictions require engineering for walls over about 4 feet, or for walls supporting driveways or structures. Check local requirements before building."),
       ("Which wall material lasts longest?","Concrete block and natural stone generally last longer than untreated timber, though proper base preparation and drainage matter for every material."),
       ("Can a retaining wall fix erosion on my slope?","Terracing and walls can stabilize slopes, often combined with drainage and vegetation.")]),
 dict(key="longview-concrete", name="Longview Concrete Driveways", city="Longview", state="TX", region="Gregg & Harrison County",
  trade="Concrete Driveways", c1="#2f3e46", c2="#84a59d", c3="#f0f4f3", accent="#e07a2f",
  towns=["Longview","Kilgore","White Oak","Hallsville","Gladewater","Marshall","Gilmer","Henderson","Lakeport","Diana","Liberty City"],
  services=[("New Concrete Driveways","New poured driveways graded and reinforced for East Texas soils."),
            ("Driveway Replacement & Tear-Out","Removing cracked or sunken concrete and pouring a new driveway."),
            ("Stamped & Decorative Concrete","Stamped, stained and decorative finishes for driveways, patios and walkways."),
            ("Concrete Patios & Walkways","Patios, sidewalks and walkways that extend your outdoor living space."),
            ("RV Pads & Shop Slabs","Thickened slabs for RVs, trailers, shops and equipment."),
            ("Concrete Resurfacing & Crack Repair","Resurfacing and crack repair to extend the life of existing concrete.")],
  hero="New, replacement and decorative concrete driveways across Longview and East Texas.",
  est=dict(label="Estimated concrete project cost", unit="sqft", umin=150, umax=5000, udef=700, ulabel="Project size (square feet)",
           types=[("New concrete driveway",7,12,0),("Driveway replacement (incl. tear-out)",9,15,0),("Stamped / decorative concrete",12,22,0),("Patio, walkway or RV pad",7,14,0)],
           tlabel="Project type", note="Typical East Texas ranges per square foot. Thickness, reinforcement, base work, access and finish affect the price."),
  faq=[("Why does concrete crack in East Texas?","Expansive clay soils, moisture changes, tree roots and poor base preparation can all contribute to cracking and settling. Control joints and a well-compacted base help."),
       ("How thick should a concrete driveway be?","Many residential driveways are about 4 inches thick, with thicker concrete or added reinforcement for heavier vehicles like RVs."),
       ("How long before I can drive on new concrete?","Many contractors recommend waiting about a week before driving passenger vehicles on new concrete; heavy vehicles may need longer."),
       ("Do I need a permit for a driveway in Longview?","Driveway approaches connecting to a public street may require a permit or approval. Check with the city or county for your location.")]),
]

TIMELINES = ["Emergency / ASAP", "Within 1-2 weeks", "Within 1-3 months", "Planning / researching"]

CSS = """*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1d2327;line-height:1.55;background:#fff}
a{color:var(--c1)}.wrap{max-width:1100px;margin:0 auto;padding:0 18px}
header.top{background:#fff;border-bottom:1px solid #e5e7eb;position:sticky;top:0;z-index:5}header.top .wrap{display:flex;justify-content:space-between;align-items:center;height:60px}
.brand{font-weight:800;color:var(--c1);text-decoration:none;font-size:1.1rem}.btn{display:inline-block;background:var(--accent);color:#fff;padding:11px 18px;border-radius:8px;text-decoration:none;font-weight:700;border:0;cursor:pointer;font-size:1rem}
.hero{background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;padding:42px 0}.hero .grid{display:grid;gap:28px;grid-template-columns:1fr}.hero h1{font-size:2rem;line-height:1.15;margin:0 0 12px}.hero p{font-size:1.1rem;opacity:.95}
.card{background:#fff;color:#1d2327;border-radius:12px;padding:20px;box-shadow:0 8px 24px rgba(0,0,0,.15)}
form label{display:block;font-weight:600;font-size:.9rem;margin:10px 0 4px}input,select,textarea{width:100%;padding:10px;border:1px solid #cbd5e1;border-radius:7px;font-size:1rem;font-family:inherit}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}.hp{position:absolute;left:-9999px;opacity:0;height:0;overflow:hidden}
.msg{margin-top:10px;font-weight:600}.msg.ok{color:#166534}.msg.err{color:#b91c1c}
section{padding:44px 0}section.alt{background:var(--c3)}h2{color:var(--c1);font-size:1.6rem;margin:0 0 18px}
.cards{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}.svc{display:block;background:#fff;border:1px solid #e5e7eb;border-top:4px solid var(--c2);border-radius:10px;padding:18px;text-decoration:none;color:inherit}.svc h3{margin:0 0 8px;color:var(--c1);font-size:1.1rem}.svc p{margin:0;color:#475569;font-size:.95rem}
.towns{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0}.towns a{display:inline-block;background:#fff;border:1px solid #d1d5db;border-radius:999px;padding:7px 14px;text-decoration:none;font-weight:600}
.est{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:22px;max-width:680px}.est .out{margin-top:16px;font-size:1.6rem;font-weight:800;color:var(--c1)}.small{font-size:.85rem;color:#64748b}
details{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:12px 16px;margin-bottom:10px}summary{font-weight:700;cursor:pointer;color:var(--c1)}
footer{background:var(--c1);color:#fff;padding:28px 0;font-size:.9rem}footer a{color:#fff}.crumbs{font-size:.9rem;margin-bottom:10px}.crumbs a{color:#fff}
.prose{max-width:760px}
@media(min-width:860px){.hero .grid{grid-template-columns:1.1fr .9fr;align-items:center}.hero h1{font-size:2.6rem}}
@media(max-width:520px){.row2{grid-template-columns:1fr}}
"""

JS = r"""(function(){
document.querySelectorAll('form.lead').forEach(function(f){
  f.addEventListener('submit', async function(ev){
    ev.preventDefault();
    var msg=f.querySelector('.msg'); var btn=f.querySelector('button[type=submit]');
    var data={}; new FormData(f).forEach(function(v,k){data[k]=v});
    data.site=f.dataset.site;
    if(data.estimate){data.details=(data.details||'')+'\n[Estimator: '+data.estimate+']';}
    msg.className='msg'; msg.textContent='Sending...'; btn.disabled=true;
    try{
      var r=await fetch('/api/lead',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(data)});
      var j=await r.json().catch(function(){return {}});
      if(r.ok&&j.ok){msg.className='msg ok';msg.textContent=j.message||'Thanks! Your request was received.';f.reset();}
      else{msg.className='msg err';msg.textContent=j.message||'Something went wrong. Please try again.';}
    }catch(e){msg.className='msg err';msg.textContent='Network error. Please try again.';}
    btn.disabled=false;
  });
});
var est=document.getElementById('estimator');
if(est){
  var cfg=JSON.parse(est.dataset.cfg);
  var t=est.querySelector('[name=etype]'), q=est.querySelector('[name=eqty]'), out=est.querySelector('.out'), qv=est.querySelector('.qv');
  var use=document.getElementById('use-estimate');
  function calc(){
    var o=cfg.types[+t.value]; var n=+q.value; if(qv)qv.textContent=n.toLocaleString();
    var lo,hi;
    if(cfg.unit==='bedrooms'){lo=o[3]+o[1]*(n-1);hi=o[3]+o[2]*(n-1);}
    else if(o[1]===0&&o[2]===0){lo=o[3]*n*0.8;hi=o[3]*n*1.4;}
    else {lo=o[1]*n+o[3];hi=o[2]*n+o[3];}
    var f=function(x){return (Math.round(x/50)*50).toLocaleString('en-US')};
    var s='$'+f(lo)+' - $'+f(hi);
    out.textContent=s;
    est.dataset.result=o[0]+', '+n+' '+cfg.unit+': '+s;
    var lf=document.querySelectorAll('form.lead [name=estimate]'); lf.forEach(function(i){i.value=est.dataset.result});
  }
  t.addEventListener('change',calc); q.addEventListener('input',calc); calc();
  if(use){use.addEventListener('click',function(){var sel=document.querySelector('form.lead [name=project_type]'); if(sel){var want=cfg.types[+t.value][0];} document.getElementById('quote').scrollIntoView();});}
}
})();
"""

def form(s, heading="Get a Free Local Estimate", fid="quote"):
    opts = "".join(f'<option>{e(x[0])}</option>' for x in s["services"])
    tl = "".join(f'<option>{e(x)}</option>' for x in TIMELINES)
    return f"""<div class="card" id="{fid}"><h2 style="margin-top:0;font-size:1.3rem">{heading}</h2>
<form class="lead" data-site="{s['key']}" novalidate>
<input type="hidden" name="estimate" value="">
<div class="row2"><div><label>Name *</label><input name="name" required autocomplete="name"></div><div><label>Phone *</label><input name="phone" type="tel" required autocomplete="tel"></div></div>
<div class="row2"><div><label>Email</label><input name="email" type="email" autocomplete="email"></div><div><label>City / ZIP *</label><input name="city_zip" required placeholder="{e(s['city'])}, {s['state']}"></div></div>
<div class="row2"><div><label>Project Type</label><select name="project_type"><option value="">Select...</option>{opts}</select></div><div><label>Timeline / Urgency</label><select name="timeline"><option value="">Select...</option>{tl}</select></div></div>
<label>Project Details *</label><textarea name="details" rows="3" required placeholder="Tell us about your project, property and any concerns."></textarea>
<div class="hp" aria-hidden="true"><label>Company website<input name="company_website" tabindex="-1" autocomplete="off"></label></div>
<button class="btn" type="submit" style="margin-top:14px;width:100%">Request My Free Estimate</button>
<div class="msg" role="status"></div><p class="small" style="margin-bottom:0">Free, no-obligation request. We share your details only with a local {e(s['trade'].lower())} pro serving your area.</p>
</form></div>"""

def page(s, base, title, desc, path, body, ld=None):
    canon = base + path
    lds = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="{e(s['name'])}">
<meta name="theme-color" content="{s['c1']}"><link rel="stylesheet" href="/styles.css">
<style>:root{{--c1:{s['c1']};--c2:{s['c2']};--c3:{s['c3']};--accent:{s['accent']}}}</style>{lds}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">{e(s['name'])}</a><a class="btn" href="/#quote">Free Estimate</a></div></header>
{body}
<footer><div class="wrap"><strong>{e(s['name'])}</strong> &middot; Serving {e(s['city'])}, {s['state']} and {e(s['region'])}<br>
<a href="/#services">Services</a> &middot; <a href="/#areas">Service Areas</a> &middot; <a href="/#estimator-section">Cost Estimator</a> &middot; <a href="/#faq">FAQ</a> &middot; <a href="/#quote">Free Estimate</a>
<p class="small" style="color:#e5e7eb">This site is a free referral service that connects {e(s['city'])}-area property owners with local {e(s['trade'].lower())} professionals. Cost estimates are rough guides only, not quotes.</p></div></footer>
<script src="/app.js" defer></script></body></html>"""

def build(s):
    base = urls.get(s["key"], f"https://{s['key']}.netlify.app").rstrip("/")
    d = OUT / s["key"]; pub = d / "public"
    if d.exists(): shutil.rmtree(d)
    (pub / "services").mkdir(parents=True); (pub / "areas").mkdir(parents=True)
    (d / "netlify" / "functions").mkdir(parents=True)
    shutil.copy(ROOT / "lead.mjs", d / "netlify" / "functions" / "lead.mjs")
    (d / "netlify.toml").write_text('[build]\n  publish = "public"\n  functions = "netlify/functions"\n\n[[redirects]]\n  from = "/api/lead"\n  to = "/.netlify/functions/lead"\n  status = 200\n')
    (pub / "styles.css").write_text(CSS); (pub / "app.js").write_text(JS)
    urls_list = ["/"]
    svc_cards = "".join(f'<a class="svc" href="/services/{slug(n)}.html"><h3>{e(n)}</h3><p>{e(dsc)}</p></a>' for n, dsc in s["services"])
    town_links = "".join(f'<li><a href="/areas/{slug(t)}.html">{e(t)}, {s["state"]}</a></li>' for t in s["towns"])
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in s["faq"])
    est = s["est"]
    etypes = "".join(f'<option value="{i}">{e(t[0])}</option>' for i, t in enumerate(est["types"]))
    cfg = e(json.dumps({"unit": est["unit"], "types": est["types"]}))
    ld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": s["name"], "url": base + "/",
          "description": f"{s['trade']} estimates for {s['city']}, {s['state']} and {s['region']}.",
          "areaServed": [{"@type": "City", "name": f"{t}, {s['state']}"} for t in s["towns"]],
          "knowsAbout": [n for n, _ in s["services"]]}
    body = f"""<section class="hero"><div class="wrap grid"><div><h1>{e(s['city'])} {e(s['trade'])} &mdash; Free Local Estimates</h1><p>{e(s['hero'])}</p><p>Tell us about your project and get connected with a local {e(s['trade'].lower())} professional serving {e(s['region'])}.</p><a class="btn" href="#estimator-section">Try the Cost Estimator</a></div>
{form(s)}</div></section>
<section id="estimator-section"><div class="wrap"><h2>{e(s['trade'])} Cost Estimator for {e(s['city'])}, {s['state']}</h2>
<div class="est" id="estimator" data-cfg="{cfg}"><label>{e(est['tlabel'])}</label><select name="etype">{etypes}</select>
<label>{e(est['ulabel'])}</label><input type="range" name="eqty" min="{est['umin']}" max="{est['umax']}" value="{est['udef']}"><div><strong class="qv"></strong> <span class="small">{e(est['unit'])}</span></div>
<div class="small">{e(est['label'])} (rough range):</div><div class="out"></div><p class="small">{e(est['note'])} This is an estimate only, not a quote.</p>
<a class="btn" id="use-estimate" href="#quote">Get an Exact Local Estimate</a></div></div></section>
<section class="alt" id="services"><div class="wrap"><h2>{e(s['trade'])} Services in {e(s['city'])}</h2><div class="cards">{svc_cards}</div></div></section>
<section id="areas"><div class="wrap"><h2>Service Areas Around {e(s['city'])}</h2><ul class="towns">{town_links}</ul></div></section>
<section class="alt" id="faq"><div class="wrap"><h2>{e(s['city'])} {e(s['trade'])} Guide &amp; FAQ</h2><div class="prose">{faq}</div></div></section>"""
    title = f"{s['city']} {s['trade']} | Free Local Estimates in {s['region']}, {s['state']}"
    desc = f"Get a free {s['trade'].lower()} estimate in {s['city']}, {s['state']}. Serving {', '.join(s['towns'][1:5])} and nearby {s['region']} communities. Try the instant cost estimator."
    (pub / "index.html").write_text(page(s, base, title, desc, "/", body, ld))

    others = lambda cur: "".join(f'<a class="svc" href="/services/{slug(n)}.html"><h3>{e(n)}</h3><p>{e(dsc)}</p></a>' for n, dsc in s["services"] if n != cur)
    for n, dsc in s["services"]:
        p = f"/services/{slug(n)}.html"; urls_list.append(p)
        b = f"""<section class="hero"><div class="wrap grid"><div><p class="crumbs"><a href="/">Home</a> / Services</p><h1>{e(n)} in {e(s['city'])}, {s['state']}</h1><p>{e(dsc)}</p><p>Serving {e(', '.join(s['towns'][:6]))} and the rest of {e(s['region'])}.</p></div>{form(s, f"Free Estimate: {e(n)}")}</div></section>
<section><div class="wrap prose"><h2>About {e(n)}</h2><p>{e(dsc)} Every property is different, so the best way to know cost and timeline is a local estimate based on your site, access and project goals.</p>
<h2>What to include in your request</h2><ul><li>Your city or ZIP code</li><li>Approximate size, depth, or number of items involved</li><li>Access to the work area and any obstacles</li><li>Your ideal timeline</li></ul><p>Use the <a href="/#estimator-section">cost estimator</a> for a rough range before requesting quotes.</p></div></section>
<section class="alt"><div class="wrap"><h2>Other {e(s['trade'])} Services</h2><div class="cards">{others(n)}</div></div></section>"""
        (pub / p.lstrip("/")).write_text(page(s, base, f"{n} in {s['city']}, {s['state']} | {s['name']}", f"{n} in {s['city']}, {s['state']} and {s['region']}. {dsc} Request a free local estimate.", p, b))

    for t in s["towns"]:
        p = f"/areas/{slug(t)}.html"; urls_list.append(p)
        near = ", ".join(x for x in s["towns"] if x != t)
        b = f"""<section class="hero"><div class="wrap grid"><div><p class="crumbs"><a href="/">Home</a> / Service Areas</p><h1>{e(s['trade'])} in {e(t)}, {s['state']}</h1><p>Free local {e(s['trade'].lower())} estimates for property owners in {e(t)} and nearby {e(s['region'])} communities.</p></div>{form(s, f"Free Estimate in {e(t)}")}</div></section>
<section><div class="wrap"><h2>Services Available in {e(t)}</h2><div class="cards">{svc_cards}</div></div></section>
<section class="alt"><div class="wrap prose"><h2>Local {e(s['trade'])} Guide for {e(t)}</h2>{faq}<p>Also serving: {e(near)}.</p></div></section>"""
        (pub / p.lstrip("/")).write_text(page(s, base, f"{s['trade']} in {t}, {s['state']} | {s['name']}", f"{s['trade']} estimates in {t}, {s['state']}. Compare rough costs with our estimator and request a free local estimate.", p, b))

    (pub / "404.html").write_text(page(s, base, f"Page Not Found | {s['name']}", "Page not found.", "/404.html", '<section><div class="wrap"><h2>Page not found</h2><p><a href="/">Go to the homepage</a></p></div></section>'))
    (pub / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n")
    sm = "".join(f"  <url><loc>{base}{u}</loc></url>\n" for u in urls_list)
    (pub / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    return s["key"]

for s in SITES:
    print(build(s))
