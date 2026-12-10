"""Builds four complete minimalist website concepts for Wireless.

Run:  python3 concepts/build.py
Output: concepts/clean/, concepts/noir/, concepts/studio/, concepts/bento/  (4 pages + style.css each)
All three share the business content below, so a fact changes in one place.
"""
import os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = "../../assets/images/"

PHONE = "+233 20 003 9371"
TEL = "tel:+233200039371"
WA = "https://wa.me/233200039371"
EMAIL = "hello@wirelessgh.com"
IG = "https://www.instagram.com/wireless.ghana/"
ADDR1, ADDR2 = "17 Jungle Avenue, East Legon", "Accra, Ghana"
MAPS = "https://www.google.com/maps/search/?api=1&query=17+Jungle+Avenue+East+Legon+Accra"
HOURS = [("Mon – Fri", "9:00 – 19:00"), ("Saturday", "10:00 – 17:00"), ("Sunday", "Closed")]

SERVICES = [
    dict(name="iPhone", img="img(1).jpg", short="Screens, batteries, cameras", price="GH₵1,200 – 5,500", time="Same day",
         tags=["Screen", "Battery", "Camera", "Water damage"],
         desc="Screen replacement, battery service, camera repair and water damage recovery for every iPhone from the 12 to the latest."),
    dict(name="MacBook", img="img(6).jpg", short="Logic boards, keyboards, displays", price="GH₵2,500 – 14,000", time="2–3 days",
         tags=["Display", "Keyboard", "Logic board", "Battery"],
         desc="Display assemblies, keyboard replacement, logic board diagnostics, battery upgrades and liquid damage treatment."),
    dict(name="iPad", img="img(9).jpg", short="Glass, LCDs, charging", price="GH₵1,600 – 9,500", time="2–3 days",
         tags=["Screen", "Charging port", "Battery"],
         desc="Touchscreen replacement, charging port repair, battery service and software restoration for iPad, iPad Pro and iPad mini."),
    dict(name="iWatch", img="img(7).jpg", short="Glass, batteries, sensors", price="GH₵1,600 – 7,000", time="1–2 days",
         tags=["Screen", "Battery", "Sensors"],
         desc="Cracked screens, dead batteries and sensor faults on every Apple Watch Series and Ultra model."),
    dict(name="AirPods", img="img(8).jpg", short="Batteries, cases, speakers", price="GH₵800 – 2,000", time="Same day",
         tags=["Battery", "Case", "Speaker", "Cleaning"],
         desc="Battery fixes, charging case repair, speaker replacement, connection issues and deep cleaning."),
    dict(name="Samsung", img="img(5).jpg", short="Screens, charging ports", price="GH₵1,400 – 6,000", time="Same day",
         tags=["Screen", "Battery", "Camera"],
         desc="Galaxy screen replacement, battery swaps, camera module repair and water damage restoration for Samsung flagships."),
]
STEPS = [
    ("Book or walk in", "Book on WhatsApp in a minute, or just walk in. Most common repairs need no appointment."),
    ("GH₵200 diagnostic", "A technician checks the whole device and gives you a fixed quote before any work starts."),
    ("Repair & collect", "We send photo updates as we work. Most repairs are ready the same day."),
]
WHY = [
    ("ph-lightning", "Same-day service", "Most screen, battery and port repairs are done while you wait."),
    ("ph-seal-check", "Genuine-grade parts", "OEM-grade components from certified suppliers, tested before they go in."),
    ("ph-shield-check", "Lifetime warranty", "If our repair fails, we fix it again, parts and labour included."),
    ("ph-receipt", "Clear pricing", "A fixed quote before we start. No surprise fees, ever."),
]
FAQ = [
    ("How long does a repair take?", "Most screen replacements take 30–60 minutes and battery swaps under an hour. Logic board work and water damage usually take 1–3 business days."),
    ("Do I need an appointment?", "No. Walk-ins are welcome for most common repairs. Booking on WhatsApp just means we have the part ready when you arrive."),
    ("Do you use genuine parts?", "We use OEM-grade components from certified suppliers that meet or exceed the original specifications. Every part is tested before installation."),
    ("What does the lifetime warranty cover?", "Parts and labour on the repair we performed. If the same issue comes back because of our work, we fix it free."),
    ("Can I follow my repair?", "Yes. We send photo updates at each stage by WhatsApp, SMS or email, from intake to collection."),
]
REVIEWS = [
    ("Wireless had my shattered iPhone 15 Pro looking brand new in 45 minutes. The tech even showed me the original vs new component.", "James L.", "iPhone 15 Pro Max screen"),
    ("Three Apple stores quoted me $800+ for a liquid-damaged MacBook. Wireless fixed it properly and gave me a detailed report.", "Aisha T.", "MacBook Pro liquid damage"),
    ("Apple Watch screen done in two hours with photo updates throughout. The best wearable repair shop I've found.", "Kevin M.", "Apple Watch Series 9"),
]
STATS = [("12,500+", "Repairs completed"), ("4.9", "Average rating"), ("24", "Certified technicians"), ("8 yrs", "In business")]
TEAM = [("Marcus Chen", "Founder & lead technician"), ("Sofia Reyes", "Senior iOS specialist"),
        ("David Osei", "MacBook & laptop expert"), ("Priya Nair", "Wearables technician")]
STORY = [
    "In 2018, our founder cracked his iPhone screen and was quoted nearly the price of a new phone, with no explanation. He decided someone had to do repairs better.",
    "Eight years on, Wireless has completed more than 12,500 repairs with a 4.9-star average, and a team of 24 certified technicians who care about getting it right the first time.",
]
VALUES = [
    ("Radical transparency", "A GH₵200 diagnostic before any work starts. We explain what's broken and give you a fixed quote."),
    ("Lifetime warranty", "Every repair is covered on parts and labour. If the same issue returns because of our work, we fix it free."),
    ("Same-day service", "Most repairs leave the same day. We stock parts for current iPhone, Samsung and MacBook models."),
]
PAGES = [("index.html", "Home"), ("services.html", "Services"), ("about.html", "About"), ("contact.html", "Contact")]
e = html.escape

JS = r"""<script>{
const b=document.querySelector('.burger');
if(b)b.addEventListener('click',()=>{const o=document.body.classList.toggle('open');b.setAttribute('aria-expanded',o)});
const f=document.getElementById('book'),a=document.getElementById('wa');
if(f&&a){const u=()=>{const d=new FormData(f),v=k=>(d.get(k)||'').toString().trim();
const m=["Hi Wireless, I'd like to book a repair.","Name: "+v('name'),"Phone: "+v('phone'),"Device: "+v('device'),"Issue: "+v('issue'),"Preferred day: "+v('day')].join("\n");
a.href='https://wa.me/233200039371?text='+encodeURIComponent(m)};
f.addEventListener('input',u);f.addEventListener('change',u);f.addEventListener('submit',ev=>{ev.preventDefault();u();a.click()});u()}
}</script>"""


def head(title, desc, fonts, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="A page of a minimalist website concept for a phone and laptop repair shop, with a top navigation, photography of repair work, a price list for device repairs and a booking form that opens a WhatsApp message.">
<meta name="description" content="{e(desc)}">
<link rel="icon" href="{IMG}logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/fill/style.css">
<link rel="stylesheet" href="style.css">{extra}
</head>"""


def header(active, cls="hd"):
    links = "".join(f'<a href="{h}"{" class=on aria-current=page" if h == active else ""}>{n}</a>' for h, n in PAGES)
    return f"""<header class="{cls}"><div class="wrap hd-in">
<a class="logo" href="index.html" aria-label="Wireless home"><img src="{IMG}logo-mark.png" alt=""><span>wireless</span></a>
<nav class="nav" aria-label="Main">{links}<a class="btn btn-red nav-cta" href="contact.html#book">Book a repair</a></nav>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><i class="ph ph-list"></i></button>
</div></header>"""


def footer():
    pages = "".join(f'<a href="{h}">{n}</a>' for h, n in PAGES)
    svcs = "".join(f'<a href="services.html#{s["name"].lower()}">{s["name"]} repair</a>' for s in SERVICES)
    hours = "".join(f"<span>{d} · {t}</span>" for d, t in HOURS)
    return f"""<footer class="ft"><div class="wrap">
<div class="ft-grid">
<div class="ft-brand"><a class="logo" href="index.html"><img src="{IMG}logo-mark.png" alt=""><span>wireless</span></a>
<p>iPhone, MacBook and Samsung repair in East Legon, Accra. Same-day service, lifetime warranty.</p></div>
<div><h4>Pages</h4>{pages}</div>
<div><h4>Repairs</h4>{svcs}</div>
<div><h4>Visit</h4><a href="{MAPS}">{ADDR1}<br>{ADDR2}</a><a href="{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a>{hours}</div>
</div>
<div class="ft-bot"><span>© 2026 Wireless. All rights reserved.</span><span><a href="{IG}">Instagram</a> · <a href="{WA}">WhatsApp</a></span></div>
</div></footer>"""


def faq_html():
    return "".join(f"<details><summary>{q}<i class='ph ph-plus'></i></summary><p>{a}</p></details>" for q, a in FAQ)


def form_html():
    devs = "".join(f"<option>{s['name']}</option>" for s in SERVICES) + "<option>Other</option>"
    return f"""<form id="book" class="form" novalidate>
<div class="row2"><label>Your name<input name="name" autocomplete="name" placeholder="Ama Mensah"></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" placeholder="020 000 0000"></label></div>
<div class="row2"><label>Device<select name="device">{devs}</select></label>
<label>When can you come in?<select name="day"><option>Today</option><option>Tomorrow</option><option>Later this week</option></select></label></div>
<label>What's wrong?<textarea name="issue" rows="4" placeholder="e.g. iPhone 13 screen cracked, touch still works"></textarea></label>
<a id="wa" class="btn btn-red btn-lg" href="{WA}" target="_blank" rel="noopener"><i class="ph-fill ph-whatsapp-logo"></i> Send booking on WhatsApp</a>
<p class="form-note">This opens WhatsApp with your details filled in. Prefer to call? {PHONE}</p>
</form>"""


def write(concept, files):
    d = os.path.join(ROOT, concept)
    os.makedirs(d, exist_ok=True)
    for name, content in files.items():
        with open(os.path.join(d, name), "w") as fh:
            fh.write(content)


# =====================================================================
# A. CLEAN — light, product-led, generous white space (Apple Repair ref)
# =====================================================================
CLEAN_CSS = """/*
VOICE: calm, precise, trustworthy, like a premium service counter.
IDEA: a clean workbench under bright light: white, soft grey trays, one red tool.
PICTURE: real workshop photography in soft rounded frames.
COLOUR and TYPE: white + #f5f5f7 trays, near-black ink, Wireless red only for actions. Inter.
LAYOUT: split hero, tray grids, wide margins, 1200px max.
*/
:root{--bg:#fff;--soft:#f5f5f7;--ink:#111113;--mute:#6b6b72;--line:#e7e7ea;--red:oklch(.5 .2 24);--red2:oklch(.44 .19 24);color-scheme:light}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
h1,h2,h3{margin:0;letter-spacing:-.035em;text-wrap:balance;font-weight:700}
p{margin:0}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.sec{padding:clamp(64px,9vw,120px) 0}
.sec-soft{background:var(--soft)}
.h2{font-size:clamp(32px,4.2vw,48px);line-height:1.05}
.lead{color:var(--mute);font-size:clamp(17px,1.6vw,19px);max-width:36em;margin-top:16px}
.sec-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:48px}
.link{font-weight:600;color:var(--red);display:inline-flex;gap:6px;align-items:center;white-space:nowrap;flex:none}
.link:hover{gap:10px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:0 22px;border-radius:999px;font-weight:600;font-size:16px;transition:background .2s,transform .2s;border:1.5px solid transparent}
.btn-red{background:var(--red);color:#fff}.btn-red:hover{background:var(--red2)}
.btn-line{border-color:var(--line);background:#fff}.btn-line:hover{border-color:var(--ink)}
.btn-lg{min-height:54px;padding:0 28px;font-size:17px}
/* header */
.hd{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.86);backdrop-filter:saturate(180%) blur(14px);-webkit-backdrop-filter:saturate(180%) blur(14px);border-bottom:1px solid transparent}
.hd-in{height:72px;display:flex;align-items:center;justify-content:space-between}
.logo{display:flex;align-items:center;gap:9px}.logo img{height:26px}.logo span{font-weight:700;font-size:18px;letter-spacing:-.03em}
.nav{display:flex;align-items:center;gap:32px;font-size:15px;font-weight:500}
.nav a:not(.btn){color:var(--mute)}.nav a:not(.btn):hover,.nav a.on{color:var(--ink)}
.nav .btn{min-height:40px;padding:0 18px;font-size:15px}
.burger{display:none;width:44px;height:44px;border:0;background:none;font-size:26px;cursor:pointer;color:var(--ink)}
/* hero */
.hero{padding:clamp(40px,6vw,80px) 0 clamp(56px,8vw,104px)}
.hero-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(32px,5vw,72px);align-items:center}
.kicker{color:var(--mute);font-weight:500;font-size:15px;display:flex;align-items:center;gap:8px}
.kicker i{color:var(--red);font-size:18px}
.hero h1{font-size:clamp(48px,7vw,88px);line-height:.98;margin-top:20px;letter-spacing:-.05em}
.hero .lead{margin-top:24px}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:36px}
.hero-meta{display:flex;gap:28px;flex-wrap:wrap;margin-top:40px;padding-top:28px;border-top:1px solid var(--line);font-size:15px;color:var(--mute)}
.hero-meta b{display:block;color:var(--ink);font-weight:600}
.hero-img{border-radius:28px;overflow:hidden;aspect-ratio:5/4;background:var(--soft)}
.hero-img img{width:100%;height:100%;object-fit:cover}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.stat{background:var(--soft);border-radius:20px;padding:28px}
.stat b{display:block;font-size:clamp(30px,3.6vw,42px);letter-spacing:-.04em;line-height:1}
.stat span{color:var(--mute);font-size:15px;display:block;margin-top:8px}
/* device trays */
.devices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.dev{background:var(--soft);border-radius:24px;padding:12px;transition:transform .25s}
.dev:hover{transform:translateY(-4px)}
.dev-img{aspect-ratio:4/3;border-radius:16px;overflow:hidden}.dev-img img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.dev:hover .dev-img img{transform:scale(1.04)}
.dev-body{padding:18px 12px 10px;display:flex;justify-content:space-between;gap:12px;align-items:flex-end}
.dev h3{font-size:21px}.dev p{color:var(--mute);font-size:15px}
.dev .from{font-size:14px;color:var(--mute);text-align:right;white-space:nowrap}.dev .from b{display:block;color:var(--ink);font-size:15px}
/* steps */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.step{background:#fff;border-radius:24px;padding:32px}
.step-n{width:40px;height:40px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-weight:600;font-size:15px;margin-bottom:28px}
.step h3{font-size:21px}.step p{color:var(--mute);margin-top:8px;font-size:16px}
/* split */
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,6vw,88px);align-items:center}
.split-img{border-radius:28px;overflow:hidden;aspect-ratio:4/5}.split-img img{width:100%;height:100%;object-fit:cover}
.feats{margin-top:40px;display:grid;gap:28px}
.feat{display:grid;grid-template-columns:44px minmax(0,1fr);gap:16px}
.feat i{width:44px;height:44px;border-radius:12px;background:var(--soft);display:grid;place-items:center;font-size:22px;color:var(--red)}
.feat h3{font-size:18px;letter-spacing:-.02em}.feat p{color:var(--mute);font-size:16px;margin-top:4px}
/* reviews */
.reviews{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.rev{background:var(--soft);border-radius:24px;padding:32px;display:flex;flex-direction:column;gap:24px}
.sec-soft .rev{background:#fff}
.rev .stars{color:var(--ink);font-size:15px;letter-spacing:2px}
.rev blockquote{margin:0;font-size:18px;line-height:1.5;letter-spacing:-.01em;flex:1}
.rev footer b{display:block;font-size:15px}.rev footer span{color:var(--mute);font-size:14px}
/* cta */
.cta{background:var(--ink);color:#fff;border-radius:32px;padding:clamp(40px,6vw,80px);display:flex;justify-content:space-between;align-items:center;gap:32px;flex-wrap:wrap}
.cta h2{font-size:clamp(32px,4.4vw,52px);line-height:1.04}.cta p{color:#a1a1aa;margin-top:12px}
.cta .btn-line{background:transparent;color:#fff;border-color:#3f3f46}.cta .btn-line:hover{border-color:#fff}
.cta-act{display:flex;gap:12px;flex-wrap:wrap}
/* page head */
.pagehead{padding:clamp(56px,8vw,104px) 0 clamp(40px,5vw,64px)}
.pagehead h1{font-size:clamp(44px,6.4vw,80px);line-height:1;letter-spacing:-.05em;max-width:12em}
/* service rows */
.svc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center;padding:clamp(40px,5vw,64px) 0;border-top:1px solid var(--line)}
.svc:nth-child(even) .svc-img{order:2}
.svc-img{border-radius:24px;overflow:hidden;aspect-ratio:3/2}.svc-img img{width:100%;height:100%;object-fit:cover}
.svc h2{font-size:clamp(30px,3.6vw,42px)}.svc p{color:var(--mute);margin-top:12px;max-width:32em}
.tags{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px}.tags span{background:var(--soft);border-radius:999px;padding:6px 14px;font-size:14px;font-weight:500}
.svc-meta{display:flex;gap:32px;margin-top:28px;align-items:center;flex-wrap:wrap}
.svc-meta div{font-size:14px;color:var(--mute)}.svc-meta b{display:block;color:var(--ink);font-size:18px;white-space:nowrap}
/* faq */
.faq{max-width:820px}
details{border-bottom:1px solid var(--line)}
summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:24px;align-items:center;padding:24px 0;font-size:19px;font-weight:600;letter-spacing:-.02em}
summary::-webkit-details-marker{display:none}
summary i{transition:transform .25s;font-size:20px;flex:none}details[open] summary i{transform:rotate(45deg)}
details p{color:var(--mute);padding:0 0 24px;max-width:40em}
/* about */
.values{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.val{background:#fff;border-radius:24px;padding:32px}.val h3{font-size:21px}.val p{color:var(--mute);margin-top:10px;font-size:16px}
.team{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.member{border-top:1px solid var(--ink);padding-top:20px}.member b{display:block;font-size:19px;letter-spacing:-.02em}.member span{color:var(--mute);font-size:15px}
.story p+p{margin-top:16px}.story p{font-size:18px;color:#3a3a40}
/* contact */
.contact{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:24px;align-items:start}
.info{display:grid;gap:12px}
.card{background:var(--soft);border-radius:24px;padding:28px}
.card h3{font-size:15px;color:var(--mute);font-weight:500;letter-spacing:0;margin-bottom:8px}
.card .big{font-size:22px;font-weight:600;letter-spacing:-.02em;display:block}
.card .row{display:flex;justify-content:space-between;padding:6px 0;font-size:16px}.card .row span:last-child{color:var(--mute)}
.card .link{margin-top:12px}
.form-card{border:1px solid var(--line);border-radius:28px;padding:clamp(24px,4vw,44px)}
.form-card h2{font-size:30px}.form-card>p{color:var(--mute);margin:8px 0 28px}
.form{display:grid;gap:18px}.row2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.form label{display:grid;gap:8px;font-size:14px;font-weight:600}
.form input,.form select,.form textarea{font:inherit;font-size:16px;font-weight:400;color:var(--ink);background:var(--soft);border:1.5px solid transparent;border-radius:14px;padding:13px 16px;width:100%;outline:none;transition:border-color .2s,background .2s}
.form input:focus,.form select:focus,.form textarea:focus{border-color:var(--ink);background:#fff}
.form textarea{resize:vertical}.form-note{color:var(--mute);font-size:14px}
:focus-visible{outline:2px solid var(--red);outline-offset:3px}
/* footer */
.ft{border-top:1px solid var(--line);padding:72px 0 32px;font-size:15px}
.ft-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.3fr;gap:40px}
.ft-brand p{color:var(--mute);margin-top:16px;max-width:22em}
.ft h4{margin:0 0 14px;font-size:15px}.ft-grid a,.ft-grid span{display:block;color:var(--mute);padding:3px 0}.ft-grid a:hover{color:var(--ink)}
.ft-bot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:56px;padding-top:24px;border-top:1px solid var(--line);color:var(--mute);font-size:14px}
.rise{animation:rise .8s cubic-bezier(.2,.7,.2,1) both}.rise2{animation-delay:.12s}
@keyframes rise{from{opacity:0;transform:translateY(16px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media(max-width:960px){
 .hero-grid,.split,.svc,.contact{grid-template-columns:minmax(0,1fr)}
 .svc:nth-child(even) .svc-img{order:0}
 .devices,.reviews,.values{grid-template-columns:repeat(2,minmax(0,1fr))}
 .steps{grid-template-columns:minmax(0,1fr)}
 .stats,.team{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ft-grid{grid-template-columns:1fr 1fr}
 .split-img{aspect-ratio:4/3}
}
@media(max-width:760px){
 .burger{display:grid;place-items:center}
 .nav{display:none;position:absolute;top:72px;left:0;right:0;background:#fff;flex-direction:column;align-items:stretch;gap:0;padding:8px 24px 24px;border-bottom:1px solid var(--line)}
 .nav a:not(.btn){padding:14px 0;font-size:18px;color:var(--ink);border-bottom:1px solid var(--line)}
 .nav .btn{margin-top:16px;min-height:50px}
 body.open .nav{display:flex}
}
@media(max-width:600px){
 .devices,.reviews,.values,.row2{grid-template-columns:minmax(0,1fr)}
 .ft-grid{grid-template-columns:1fr}
 .hero-img{aspect-ratio:4/3}
 .cta{border-radius:24px}
}
"""


def clean_page(active, title, desc, body):
    return head(title, desc, "family=Inter:wght@400;500;600;700") + f'\n<body>\n{header(active)}\n<main>\n{body}\n</main>\n{footer()}\n{JS}\n</body>\n</html>\n'


def clean_cta():
    return f"""<section class="sec"><div class="wrap"><div class="cta">
<div><h2>Cracked screen?<br>Dead battery?</h2><p>Bring it in today. GH₵200 diagnostic, fixed quote, lifetime warranty.</p></div>
<div class="cta-act"><a class="btn btn-red btn-lg" href="contact.html#book"><i class="ph-fill ph-whatsapp-logo"></i> Book on WhatsApp</a><a class="btn btn-line btn-lg" href="{TEL}"><i class="ph ph-phone"></i> {PHONE}</a></div>
</div></div></section>"""


def clean_reviews(soft=False):
    cards = "".join(f'<figure class="rev"><span class="stars">★★★★★</span><blockquote>“{q}”</blockquote><footer><b>{n}</b><span>{d}</span></footer></figure>' for q, n, d in REVIEWS)
    return f"""<section class="sec{' sec-soft' if soft else ''}"><div class="wrap">
<div class="sec-head"><div><h2 class="h2">Rated 4.9 by our customers.</h2><p class="lead">From 4,900+ reviews. A few recent ones.</p></div></div>
<div class="reviews">{cards}</div></div></section>"""


def clean_steps():
    s = "".join(f'<div class="step"><div class="step-n">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS, 1))
    return f"""<section class="sec sec-soft"><div class="wrap">
<div class="sec-head"><div><h2 class="h2">How it works.</h2><p class="lead">Three steps from broken to fixed, with a price agreed before we start.</p></div></div>
<div class="steps">{s}</div></div></section>"""


def build_clean():
    devs = "".join(f"""<a class="dev" href="services.html#{s['name'].lower()}"><div class="dev-img"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy"></div>
<div class="dev-body"><div><h3>{s['name']}</h3><p>{s['short']}</p></div><div class="from">From<b>{s['price'].split(' –')[0]}</b></div></div></a>""" for s in SERVICES)
    stats = "".join(f'<div class="stat"><b>{n}</b><span>{l}</span></div>' for n, l in STATS)
    feats = "".join(f'<div class="feat"><i class="ph {ic}"></i><div><h3>{t}</h3><p>{d}</p></div></div>' for ic, t, d in WHY)
    home = f"""<section class="hero"><div class="wrap hero-grid">
<div class="rise"><span class="kicker"><i class="ph-fill ph-map-pin"></i>East Legon, Accra</span>
<h1>iPhone & MacBook repair, done right.</h1>
<p class="lead">Certified technicians and genuine-grade parts. Most repairs are finished the same day and every one has a lifetime warranty.</p>
<div class="hero-cta"><a class="btn btn-red btn-lg" href="contact.html#book">Book a repair</a><a class="btn btn-line btn-lg" href="services.html">See prices</a></div>
<div class="hero-meta"><div><b><a href="{TEL}">{PHONE}</a></b>Call or WhatsApp</div><div><b>Mon–Sat</b>Walk-ins welcome</div><div><b>GH₵200</b>Diagnostic</div></div></div>
<div class="hero-img rise rise2"><img src="{IMG}hero-bg.jpg" alt="Technician repairing a phone at a bright workbench" fetchpriority="high"></div>
</div></section>
<section><div class="wrap"><div class="stats">{stats}</div></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><h2 class="h2">What we repair.</h2><p class="lead">Every major Apple device, plus Samsung Galaxy. Prices include parts and labour.</p></div><a class="link" href="services.html">All services & prices <i class="ph ph-arrow-right"></i></a></div>
<div class="devices">{devs}</div></div></section>
{clean_steps()}
<section class="sec"><div class="wrap split">
<div class="split-img"><img src="{IMG}img(2).jpg" alt="Technician repairing a circuit board under a microscope" loading="lazy"></div>
<div><h2 class="h2">Repairs done right, the first time.</h2><p class="lead">Every device gets a full diagnostic, a clear quote and a technician who knows it inside out.</p><div class="feats">{feats}</div></div>
</div></section>
{clean_reviews(True)}
{clean_cta()}"""

    rows = "".join(f"""<article class="svc" id="{s['name'].lower()}"><div class="svc-img"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy"></div>
<div><h2>{s['name']} repair</h2><p>{s['desc']}</p><div class="tags">{''.join(f'<span>{t}</span>' for t in s['tags'])}</div>
<div class="svc-meta"><div>Price<b>{s['price']}</b></div><div>Turnaround<b>{s['time']}</b></div><a class="link" href="contact.html#book">Book <i class="ph ph-arrow-right"></i></a></div></div></article>""" for s in SERVICES)
    services = f"""<section class="pagehead"><div class="wrap rise"><h1>Services and prices.</h1>
<p class="lead">Prices include parts and labour. Your final quote is confirmed after the GH₵200 diagnostic, before any work starts.</p></div></section>
<section style="padding-bottom:clamp(48px,7vw,96px)"><div class="wrap">{rows}</div></section>
{clean_steps()}
<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">Common questions.</h2></div><div class="faq">{faq_html()}</div></div></section>
{clean_cta()}"""

    vals = "".join(f'<div class="val"><h3>{t}</h3><p>{d}</p></div>' for t, d in VALUES)
    team = "".join(f'<div class="member"><b>{n}</b><span>{r}</span></div>' for n, r in TEAM)
    about = f"""<section class="pagehead"><div class="wrap rise"><h1>Repair people can trust.</h1>
<p class="lead">We started Wireless because device repair deserved better: more honest, faster and built around the customer.</p></div></section>
<section><div class="wrap"><div class="stats">{stats}</div></div></section>
<section class="sec"><div class="wrap split">
<div class="split-img"><img src="{IMG}img(3).jpg" alt="Technician working on a MacBook" loading="lazy"></div>
<div class="story"><h2 class="h2" style="margin-bottom:24px">Built out of frustration. Grown on trust.</h2>{''.join(f'<p>{p}</p>' for p in STORY)}
<div class="hero-cta"><a class="btn btn-red" href="contact.html#book">Book a repair</a></div></div>
</div></section>
<section class="sec sec-soft"><div class="wrap"><div class="sec-head"><h2 class="h2">What makes us different.</h2></div><div class="values">{vals}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><div><h2 class="h2">The team.</h2><p class="lead">Certified, experienced and obsessed with getting it right.</p></div></div><div class="team">{team}</div></div></section>
{clean_reviews(True)}
{clean_cta()}"""

    hours = "".join(f'<div class="row"><span>{d}</span><span>{t}</span></div>' for d, t in HOURS)
    contact = f"""<section class="pagehead"><div class="wrap rise"><h1>Book a repair.</h1>
<p class="lead">Walk in, call, or send your details on WhatsApp and we'll have the part ready when you arrive.</p></div></section>
<section style="padding-bottom:clamp(64px,9vw,120px)"><div class="wrap contact">
<div class="info">
<div class="card"><h3>Call or WhatsApp</h3><a class="big" href="{TEL}">{PHONE}</a><a class="link" href="{WA}">Chat on WhatsApp <i class="ph ph-arrow-right"></i></a></div>
<div class="card"><h3>Visit the shop</h3><span class="big">{ADDR1}</span><span style="color:var(--mute)">{ADDR2}</span><br><a class="link" href="{MAPS}">Open in Google Maps <i class="ph ph-arrow-up-right"></i></a></div>
<div class="card"><h3>Opening hours</h3>{hours}</div>
<div class="card"><h3>Email</h3><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
<div class="form-card" id="book"><h2>Send your details</h2><p>We'll reply on WhatsApp with a time and an estimate.</p>{form_html()}</div>
</div></section>
<section class="sec sec-soft"><div class="wrap"><div class="sec-head"><h2 class="h2">Before you come in.</h2></div><div class="faq">{faq_html()}</div></div></section>"""

    write("clean", {
        "style.css": CLEAN_CSS,
        "index.html": clean_page("index.html", "Wireless · iPhone & MacBook repair in Accra", "Same-day iPhone, MacBook and Samsung repair in East Legon, Accra, with a lifetime warranty.", home),
        "services.html": clean_page("services.html", "Services & prices · Wireless", "Repair prices and turnaround times for iPhone, MacBook, iPad, iWatch, AirPods and Samsung.", services),
        "about.html": clean_page("about.html", "About · Wireless", "The story and team behind Wireless, East Legon's device repair specialists.", about),
        "contact.html": clean_page("contact.html", "Book a repair · Wireless", "Book a repair on WhatsApp, call, or visit the Wireless shop in East Legon, Accra.", contact),
    })


# =====================================================================
# B. NOIR — dark, cinematic, full-bleed photography (Gadget / Re-bytes ref)
# =====================================================================
NOIR_CSS = """/*
VOICE: confident, technical, after-hours precision.
IDEA: a dark repair bay where only the work is lit.
PICTURE: full-bleed microscope and bench photography fading into black.
COLOUR and TYPE: near-black ground, one lifted panel tone, Wireless red as the only colour. Manrope.
LAYOUT: cinematic full-width bands, hard edges, small radii, 1240px max.
*/
:root{--bg:#0a0a0b;--bg2:#121215;--bg3:#1a1a1e;--ink:#f4f4f5;--mute:#9b9ba3;--line:#26262c;--red:#e23a3f;--red2:#c92e33;color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Manrope,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%}a{color:inherit;text-decoration:none}
h1,h2,h3{margin:0;letter-spacing:-.03em;text-wrap:balance;font-weight:700}p{margin:0}
.wrap{max-width:1240px;margin:0 auto;padding:0 24px}
.sec{padding:clamp(64px,9vw,128px) 0}.alt{background:var(--bg2)}
.eyebrow{color:var(--red);font-weight:600;font-size:15px;display:block;margin-bottom:14px}
.h2{font-size:clamp(32px,4.4vw,52px);line-height:1.05}
.lead{color:var(--mute);font-size:clamp(17px,1.5vw,19px);max-width:36em;margin-top:18px}
.center{text-align:center}.center .lead{margin-left:auto;margin-right:auto}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 24px;border-radius:6px;font-weight:700;font-size:16px;border:1.5px solid transparent;transition:background .2s,border-color .2s}
.btn-red{background:var(--red);color:#fff}.btn-red:hover{background:var(--red2)}
.btn-ghost{border-color:rgba(255,255,255,.28);color:#fff}.btn-ghost:hover{border-color:#fff}
.btn-lg{min-height:56px;padding:0 30px}
.link{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--ink);border-bottom:1.5px solid var(--red);padding-bottom:2px;white-space:nowrap}
/* header */
.hd{position:sticky;top:0;z-index:50;background:rgba(10,10,11,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.hd.over{position:absolute;left:0;right:0;background:linear-gradient(rgba(0,0,0,.55),transparent);border-color:transparent;backdrop-filter:none;-webkit-backdrop-filter:none}
.hd-in{height:76px;display:flex;align-items:center;justify-content:space-between}
.logo{display:flex;align-items:center;gap:10px}.logo img{height:26px}.logo span{font-weight:800;font-size:19px;letter-spacing:-.03em}
.nav{display:flex;align-items:center;gap:36px;font-size:15px;font-weight:600}
.nav a:not(.btn){color:#c9c9cf}.nav a:not(.btn):hover,.nav a.on{color:#fff}
.nav a.on{box-shadow:inset 0 -2px var(--red);padding-bottom:4px}
.nav .btn{min-height:42px;padding:0 18px;font-size:15px}
.burger{display:none;width:44px;height:44px;border:0;background:none;color:#fff;font-size:26px;cursor:pointer}
/* hero */
.hero{position:relative;min-height:max(640px,min(100svh,940px));display:flex;align-items:flex-end;overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.04);animation:zoom 14s ease-out both}
@keyframes zoom{to{transform:scale(1)}}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,11,.94) 0%,rgba(10,10,11,.72) 42%,rgba(10,10,11,.15) 100%),linear-gradient(0deg,var(--bg) 0%,transparent 40%)}
.hero .wrap{position:relative;z-index:1;width:100%;padding-top:140px;padding-bottom:56px}
.hero h1{font-size:clamp(48px,7.4vw,96px);line-height:.98;letter-spacing:-.045em;max-width:9.5em}
.hero .lead{color:#c4c4cb;max-width:30em}
.hero-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:36px}
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:clamp(56px,8vw,96px);border-top:1px solid rgba(255,255,255,.14)}
.fact{display:flex;gap:16px;align-items:flex-start;padding:28px 28px 0 0}
.fact+.fact{padding-left:28px;border-left:1px solid rgba(255,255,255,.14)}
.fact i{font-size:28px;color:var(--red);flex:none}.fact b{display:block;font-size:17px}.fact span{color:var(--mute);font-size:15px}
/* band hero for inner pages */
.band{position:relative;padding:clamp(140px,16vw,200px) 0 clamp(56px,7vw,88px);overflow:hidden}
.band>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.42}
.band::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,var(--bg),rgba(10,10,11,.35))}
.band .wrap{position:relative;z-index:1}
.band h1{font-size:clamp(44px,6.4vw,84px);line-height:1;letter-spacing:-.045em;max-width:11em}
/* split */
.split{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(32px,6vw,96px);align-items:center}
.split-img{aspect-ratio:5/4;overflow:hidden;border-radius:8px}.split-img img{width:100%;height:100%;object-fit:cover}
.split .btn{margin-top:32px}
/* service cards */
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:56px}
.card{background:var(--bg2);border-radius:8px;overflow:hidden;display:flex;flex-direction:column;transition:transform .3s}
.alt .card{background:var(--bg3)}
.card:hover{transform:translateY(-4px)}
.card-img{aspect-ratio:3/2;overflow:hidden}.card-img img{width:100%;height:100%;object-fit:cover;filter:saturate(.85);transition:transform .6s,filter .3s}
.card:hover .card-img img{transform:scale(1.05);filter:none}
.card-body{padding:28px;display:flex;flex-direction:column;gap:10px;flex:1}
.card h3{font-size:24px}.card p{color:var(--mute);font-size:16px;flex:1}
.card .meta{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:12px;font-size:15px;color:var(--mute)}
.card .meta b{color:var(--ink);white-space:nowrap}
.card .go{color:var(--red);font-weight:700;display:inline-flex;gap:6px;align-items:center}
/* why */
.why{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:40px;margin-top:64px}
.why div{text-align:center}.why i{font-size:44px;color:var(--red)}
.why h3{font-size:19px;margin-top:20px}.why p{color:var(--mute);font-size:16px;margin-top:8px}
/* faq */
.faqs{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(32px,6vw,96px);align-items:start}
.faqs .btn{margin-top:32px}
details{border-bottom:1px solid var(--line)}details:first-child{border-top:1px solid var(--line)}
summary{list-style:none;cursor:pointer;display:flex;gap:16px;align-items:center;justify-content:space-between;padding:22px 0;font-weight:700;font-size:18px}
summary::-webkit-details-marker{display:none}
summary i{color:var(--red);transition:transform .25s;flex:none}details[open] summary{color:var(--red)}details[open] summary i{transform:rotate(45deg)}
details p{color:var(--mute);padding-bottom:24px}
/* reviews */
.revs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:56px}
.rev{background:var(--bg2);border-radius:8px;padding:36px;display:flex;flex-direction:column;gap:28px}
.alt .rev{background:var(--bg3)}
.rev blockquote{margin:0;font-size:18px;line-height:1.55;color:#dcdce0;flex:1}
.rev i{color:var(--red);font-size:32px}
.rev footer b{display:block}.rev footer span{color:var(--mute);font-size:14px}
/* call strip */
.call{display:grid;grid-template-columns:minmax(0,1.2fr) auto;gap:32px;align-items:center}
.call h2{font-size:clamp(32px,4.6vw,56px);line-height:1.05}.call h2 a{color:var(--red)}
.call-act{display:flex;gap:12px;flex-wrap:wrap}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.stat{padding:40px 24px 40px 0}.stat+.stat{padding-left:28px;border-left:1px solid var(--line)}
.stat b{display:block;font-size:clamp(34px,4.4vw,56px);letter-spacing:-.04em;line-height:1}.stat span{color:var(--mute);font-size:15px;display:block;margin-top:10px}
/* service rows */
.svc{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,5vw,72px);align-items:center;padding:56px 0;border-top:1px solid var(--line)}
.svc-img{aspect-ratio:4/3;overflow:hidden;border-radius:8px}.svc-img img{width:100%;height:100%;object-fit:cover}
.svc h2{font-size:clamp(30px,3.6vw,44px)}.svc p{color:var(--mute);margin-top:14px;max-width:32em}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}.chips span{border:1px solid var(--line);border-radius:4px;padding:5px 12px;font-size:14px;color:#c9c9cf}
.svc-meta{display:flex;flex-wrap:wrap;gap:36px;align-items:center;margin-top:30px;font-size:14px;color:var(--mute)}
.svc-meta b{display:block;color:var(--ink);font-size:19px;white-space:nowrap}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:56px}
.step{border-top:2px solid var(--red);padding-top:24px}.step b{color:var(--red);font-size:15px}
.step h3{font-size:22px;margin-top:10px}.step p{color:var(--mute);margin-top:8px;font-size:16px}
.values{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:56px}
.val{background:var(--bg3);border-radius:8px;padding:32px}.val h3{font-size:21px}.val p{color:var(--mute);margin-top:10px;font-size:16px}
.team{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:48px}
.member{border-top:1px solid var(--line);padding-top:20px}.member b{display:block;font-size:19px}.member span{color:var(--mute);font-size:15px}
.story p{color:#c4c4cb;font-size:18px}.story p+p{margin-top:16px}
/* contact */
.contact{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(32px,5vw,72px);align-items:start}
.info>div{padding:24px 0;border-bottom:1px solid var(--line)}.info>div:first-child{padding-top:0}
.info h3{font-size:14px;color:var(--mute);font-weight:600;letter-spacing:0;margin-bottom:6px}
.info .big{font-size:24px;font-weight:700;display:block;letter-spacing:-.02em}
.info .row{display:flex;justify-content:space-between;padding:4px 0}.info .row span:last-child{color:var(--mute)}
.info .link{margin-top:12px}
.form-box{background:var(--bg2);border-radius:8px;padding:clamp(24px,4vw,48px)}
.form-box h2{font-size:30px}.form-box>p{color:var(--mute);margin:8px 0 28px}
.form{display:grid;gap:18px}.row2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.form label{display:grid;gap:8px;font-size:14px;font-weight:600;color:#c9c9cf}
.form input,.form select,.form textarea{font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:14px 16px;width:100%;outline:none;transition:border-color .2s}
.form input:focus,.form select:focus,.form textarea:focus{border-color:var(--red)}
.form input::placeholder,.form textarea::placeholder{color:#5f5f67}
.form textarea{resize:vertical}.form-note{color:var(--mute);font-size:14px}
:focus-visible{outline:2px solid var(--red);outline-offset:3px}
/* footer */
.ft{background:#050506;border-top:1px solid var(--line);padding:80px 0 32px;font-size:15px}
.ft-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.3fr;gap:40px}
.ft-brand p{color:var(--mute);margin-top:16px;max-width:22em}
.ft h4{margin:0 0 16px;font-size:18px;font-weight:700}
.ft-grid a,.ft-grid span{display:block;color:var(--mute);padding:4px 0}.ft-grid a:hover{color:#fff}
.ft-bot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:56px;padding-top:24px;border-top:1px solid var(--line);color:var(--mute);font-size:14px}
.rise{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}@keyframes rise{from{opacity:0;transform:translateY(18px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media(max-width:960px){
 .split,.faqs,.svc,.contact,.call{grid-template-columns:minmax(0,1fr)}
 .cards,.revs,.values{grid-template-columns:repeat(2,minmax(0,1fr))}
 .why,.team{grid-template-columns:repeat(2,minmax(0,1fr))}
 .steps{grid-template-columns:minmax(0,1fr)}
 .stats{grid-template-columns:repeat(2,minmax(0,1fr))}.stat:nth-child(3){padding-left:0;border-left:0}.stat:nth-child(n+3){border-top:1px solid var(--line)}
 .ft-grid{grid-template-columns:1fr 1fr}
}
@media(max-width:760px){
 .burger{display:grid;place-items:center}
 .nav{display:none;position:absolute;top:76px;left:0;right:0;background:var(--bg);flex-direction:column;align-items:stretch;gap:0;padding:8px 24px 24px;border-bottom:1px solid var(--line)}
 .nav a:not(.btn){padding:14px 0;font-size:18px;border-bottom:1px solid var(--line);box-shadow:none}
 .nav .btn{margin-top:16px;min-height:50px}
 body.open .nav{display:flex}body.open .hd.over{background:var(--bg)}
 .facts{grid-template-columns:minmax(0,1fr)}.fact,.fact+.fact{padding:20px 0 0;border-left:0}
 .hero::after{background:linear-gradient(0deg,var(--bg) 8%,rgba(10,10,11,.7) 60%,rgba(10,10,11,.45))}
}
@media(max-width:600px){
 .cards,.revs,.values,.row2,.why,.team{grid-template-columns:minmax(0,1fr)}
 .ft-grid{grid-template-columns:1fr}
 .stat{padding:28px 12px 28px 0}.stat+.stat{padding-left:16px}
}
"""


def noir_page(active, title, desc, body, over=False):
    hd = header(active, "hd over" if over else "hd")
    return head(title, desc, "family=Manrope:wght@400;500;600;700;800") + f'\n<body>\n{hd}\n<main>\n{body}\n</main>\n{footer()}\n{JS}\n</body>\n</html>\n'


def noir_band(img, eyebrow, h1, lead):
    return f"""<section class="band"><img src="{IMG}{img}" alt=""><div class="wrap rise"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p></div></section>"""


def noir_reviews(alt=True):
    r = "".join(f'<figure class="rev"><i class="ph-fill ph-quotes"></i><blockquote>{q}</blockquote><footer><b>{n}</b><span>{d}</span></footer></figure>' for q, n, d in REVIEWS)
    return f"""<section class="sec{' alt' if alt else ''}"><div class="wrap"><div class="center"><span class="eyebrow">Reviews</span><h2 class="h2">4.9 stars from 4,900+ customers.</h2></div><div class="revs">{r}</div></div></section>"""


def noir_call():
    return f"""<section class="sec"><div class="wrap call">
<div><span class="eyebrow">Get in touch</span><h2>Walk in, or call us at <a href="{TEL}">{PHONE}</a></h2><p class="lead">{ADDR1}, {ADDR2}. Mon–Fri 9–7, Sat 10–5.</p></div>
<div class="call-act"><a class="btn btn-red btn-lg" href="contact.html#book"><i class="ph-fill ph-whatsapp-logo"></i> Book on WhatsApp</a><a class="btn btn-ghost btn-lg" href="{MAPS}">Get directions</a></div>
</div></section>"""


def noir_steps():
    s = "".join(f'<div class="step"><b>Step {i}</b><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS, 1))
    return f"""<section class="sec alt"><div class="wrap"><span class="eyebrow">How it works</span><h2 class="h2">Broken to fixed in three steps.</h2><div class="steps">{s}</div></div></section>"""


def build_noir():
    cards = "".join(f"""<a class="card" href="services.html#{s['name'].lower()}"><div class="card-img"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy"></div>
<div class="card-body"><h3>{s['name']} repair</h3><p>{s['short']}.</p><div class="meta"><span>From <b>{s['price'].split(' –')[0]}</b></span><span class="go">Repair now <i class="ph ph-arrow-right"></i></span></div></div></a>""" for s in SERVICES)
    why = "".join(f'<div><i class="ph {ic}"></i><h3>{t}</h3><p>{d}</p></div>' for ic, t, d in WHY)
    home = f"""<section class="hero"><img src="{IMG}img(2).jpg" alt="Technician repairing a circuit board under a microscope" fetchpriority="high">
<div class="wrap"><div class="rise"><span class="eyebrow">Wireless · East Legon, Accra</span>
<h1>Fixed today. Guaranteed for life.</h1>
<p class="lead">Expert repair for iPhone, MacBook, iPad, iWatch, AirPods and Samsung. Certified technicians, genuine-grade parts.</p>
<div class="hero-cta"><a class="btn btn-red btn-lg" href="contact.html#book">Book a repair</a><a class="btn btn-ghost btn-lg" href="services.html">View services</a></div></div>
<div class="facts">
<div class="fact"><i class="ph ph-lightning"></i><div><b>Same-day service</b><span>Most repairs done while you wait</span></div></div>
<div class="fact"><i class="ph ph-shield-check"></i><div><b>Lifetime warranty</b><span>On parts and labour</span></div></div>
<div class="fact"><i class="ph ph-receipt"></i><div><b>GH₵200 diagnostic</b><span>Fixed quote before we start</span></div></div>
</div></div></section>
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">About us</span><h2 class="h2">More than a phone repair shop.</h2>
<p class="lead">Since 2018 we've repaired more than 12,500 devices in East Legon. Every one gets a full diagnostic, a clear quote and a technician who knows it inside out.</p>
<a class="btn btn-red" href="about.html">Our story</a></div>
<div class="split-img"><img src="{IMG}img(3).jpg" alt="Technician working on a MacBook" loading="lazy"></div>
</div></section>
<section class="sec alt"><div class="wrap"><div class="center"><span class="eyebrow">Our services</span><h2 class="h2">Repairs we do every day.</h2><p class="lead">Prices include parts and labour.</p></div><div class="cards">{cards}</div></div></section>
<section class="sec"><div class="wrap"><div class="center"><span class="eyebrow">Why choose us</span><h2 class="h2">Repair done properly.</h2></div><div class="why">{why}</div></div></section>
<section class="sec alt"><div class="wrap faqs">
<div><span class="eyebrow">Questions</span><h2 class="h2">Frequently asked.</h2><p class="lead">Still unsure? Send us a message and a technician will answer.</p><a class="btn btn-red" href="{WA}"><i class="ph-fill ph-whatsapp-logo"></i> Ask on WhatsApp</a></div>
<div>{faq_html()}</div></div></section>
{noir_reviews(False)}
{noir_call()}"""

    rows = "".join(f"""<article class="svc" id="{s['name'].lower()}"><div class="svc-img"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy"></div>
<div><h2>{s['name']} repair</h2><p>{s['desc']}</p><div class="chips">{''.join(f'<span>{t}</span>' for t in s['tags'])}</div>
<div class="svc-meta"><div>Price<b>{s['price']}</b></div><div>Turnaround<b>{s['time']}</b></div><a class="link" href="contact.html#book">Book this repair <i class="ph ph-arrow-right"></i></a></div></div></article>""" for s in SERVICES)
    services = f"""{noir_band('img(4).jpg', 'Services', 'Every repair, one price list.', 'Prices include parts and labour. Your final quote is confirmed after the GH₵200 diagnostic, before any work starts.')}
<section style="padding-bottom:clamp(64px,9vw,128px)"><div class="wrap">{rows}</div></section>
{noir_steps()}
<section class="sec"><div class="wrap faqs"><div><span class="eyebrow">Questions</span><h2 class="h2">Good to know.</h2></div><div>{faq_html()}</div></div></section>
{noir_call()}"""

    stats = "".join(f'<div class="stat"><b>{n}</b><span>{l}</span></div>' for n, l in STATS)
    vals = "".join(f'<div class="val"><h3>{t}</h3><p>{d}</p></div>' for t, d in VALUES)
    team = "".join(f'<div class="member"><b>{n}</b><span>{r}</span></div>' for n, r in TEAM)
    about = f"""{noir_band('img(3).jpg', 'About', 'Repair people can trust.', 'We started Wireless because device repair deserved better: more honest, faster and built around the customer.')}
<section><div class="wrap"><div class="stats">{stats}</div></div></section>
<section class="sec"><div class="wrap split">
<div class="story"><span class="eyebrow">Our story</span><h2 class="h2" style="margin-bottom:24px">Built out of frustration. Grown on trust.</h2>{''.join(f'<p>{p}</p>' for p in STORY)}</div>
<div class="split-img"><img src="{IMG}img(2).jpg" alt="Circuit board repair under a microscope" loading="lazy"></div></div></section>
<section class="sec alt"><div class="wrap"><span class="eyebrow">Why us</span><h2 class="h2">What makes us different.</h2><div class="values">{vals}</div></div></section>
<section class="sec"><div class="wrap"><span class="eyebrow">The team</span><h2 class="h2">People behind every repair.</h2><div class="team">{team}</div></div></section>
{noir_reviews(True)}
{noir_call()}"""

    hours = "".join(f'<div class="row"><span>{d}</span><span>{t}</span></div>' for d, t in HOURS)
    contact = f"""{noir_band('img(10).jpg', 'Contact', 'Book a repair.', 'Walk in, call, or send your details on WhatsApp and we will have the part ready when you arrive.')}
<section style="padding-bottom:clamp(64px,9vw,128px)"><div class="wrap contact">
<div class="info">
<div><h3>Call or WhatsApp</h3><a class="big" href="{TEL}">{PHONE}</a><a class="link" href="{WA}">Chat on WhatsApp <i class="ph ph-arrow-right"></i></a></div>
<div><h3>Visit</h3><span class="big">{ADDR1}</span><span style="color:var(--mute)">{ADDR2}</span><br><a class="link" href="{MAPS}">Get directions <i class="ph ph-arrow-up-right"></i></a></div>
<div><h3>Hours</h3>{hours}</div>
<div><h3>Email</h3><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
<div class="form-box" id="book"><h2>Send your details</h2><p>We'll reply on WhatsApp with a time and an estimate.</p>{form_html()}</div>
</div></section>
<section class="sec alt"><div class="wrap faqs"><div><span class="eyebrow">Questions</span><h2 class="h2">Before you come in.</h2></div><div>{faq_html()}</div></div></section>"""

    write("noir", {
        "style.css": NOIR_CSS,
        "index.html": noir_page("index.html", "Wireless · Fixed today, guaranteed for life", "Same-day iPhone, MacBook and Samsung repair in East Legon, Accra, with a lifetime warranty.", home, over=True),
        "services.html": noir_page("services.html", "Services & prices · Wireless", "Repair prices and turnaround times for iPhone, MacBook, iPad, iWatch, AirPods and Samsung.", services, over=True),
        "about.html": noir_page("about.html", "About · Wireless", "The story and team behind Wireless, East Legon's device repair specialists.", about, over=True),
        "contact.html": noir_page("contact.html", "Book a repair · Wireless", "Book a repair on WhatsApp, call, or visit the Wireless shop in East Legon, Accra.", contact, over=True),
    })


# =====================================================================
# C. STUDIO — soft panels, one red colour block, black pills (nano service ref)
# =====================================================================
STUDIO_CSS = """/*
VOICE: friendly, tidy, quietly premium: a well-run service desk.
IDEA: trays on a counter: soft grey panels holding the content, one red block holding the work.
PICTURE: repair photography framed inside a flat Wireless-red block with a fine dot grid.
COLOUR and TYPE: white, #f4f4f6 panels, ink #121214, Wireless red as the single colour field. Onest.
LAYOUT: rounded panels in a 1240px grid, black pill buttons, device icons as quick links.
*/
:root{--bg:#fff;--panel:#f4f4f6;--ink:#121214;--mute:#6c6c74;--line:#e4e4e8;--red:#d0142c;--red2:#b30f25;color-scheme:light}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:88px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Onest,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%}a{color:inherit;text-decoration:none}p{margin:0}
h1,h2,h3{margin:0;font-weight:600;letter-spacing:-.03em;text-wrap:balance}
.wrap{max-width:1240px;margin:0 auto;padding:0 20px}
.sec{padding:clamp(56px,7vw,104px) 0}
.h2{font-size:clamp(30px,3.6vw,44px);line-height:1.08}
.lead{color:var(--mute);font-size:clamp(16px,1.4vw,18px);max-width:34em;margin-top:14px}
.head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap;margin-bottom:36px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 26px;border-radius:999px;font-weight:500;font-size:16px;border:1.5px solid transparent;transition:background .2s,color .2s,border-color .2s;white-space:nowrap}
.btn-ink,.btn-red{background:var(--ink);color:#fff}.btn-ink:hover,.btn-red:hover{background:#2c2c31}
.btn-out{border-color:var(--ink)}.btn-out:hover{background:var(--ink);color:#fff}
.btn-w{background:#fff;color:var(--ink)}.btn-w:hover{background:var(--ink);color:#fff}
.btn-wo{border-color:rgba(255,255,255,.6);color:#fff}.btn-wo:hover{border-color:#fff;background:rgba(255,255,255,.1)}
.btn-lg{min-height:56px;padding:0 30px}
.more{display:inline-flex;align-items:center;gap:8px;font-weight:500;white-space:nowrap}.more i{width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:15px;transition:transform .2s}
.more:hover i{transform:translateX(3px)}
/* header */
.hd{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.9);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}
.hd-in{height:76px;display:flex;align-items:center;justify-content:space-between}
.logo{display:flex;align-items:center;gap:9px}.logo img{height:26px}.logo span{font-weight:700;font-size:19px;letter-spacing:-.03em}
.nav{display:flex;align-items:center;gap:34px;font-size:15px}
.nav a:not(.btn){color:var(--mute)}.nav a:not(.btn):hover,.nav a.on{color:var(--ink)}
.nav .btn{min-height:42px;padding:0 20px;font-size:15px;background:transparent;color:var(--ink);border-color:var(--ink)}.nav .btn:hover{background:var(--ink);color:#fff}
.burger{display:none;width:44px;height:44px;border:0;background:none;font-size:26px;cursor:pointer;color:var(--ink)}
/* panels and the red block */
.panel{background:var(--panel);border-radius:28px;padding:clamp(28px,4vw,56px)}
.block{position:relative;background:var(--red);border-radius:28px;overflow:hidden;min-height:320px}
.block::before{content:"";position:absolute;right:20px;top:20px;width:150px;height:150px;background:radial-gradient(rgba(255,255,255,.35) 1.4px,transparent 1.6px) 0 0/15px 15px}
.block::after{content:"";position:absolute;left:20px;bottom:20px;width:110px;height:110px;background:radial-gradient(rgba(255,255,255,.25) 1.4px,transparent 1.6px) 0 0/15px 15px}
.block img{position:absolute;inset:clamp(28px,4vw,48px);width:calc(100% - 2*clamp(28px,4vw,48px));height:calc(100% - 2*clamp(28px,4vw,48px));object-fit:cover;border-radius:18px;z-index:1;box-shadow:0 30px 60px -30px rgba(60,0,10,.6)}
/* hero */
.hero{padding:8px 0 0}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:20px}
.hero .panel{display:flex;flex-direction:column;justify-content:space-between;gap:40px;min-height:520px}
.hero h1{font-size:clamp(40px,5.4vw,68px);line-height:1.02;letter-spacing:-.04em}
.hero h1 em{font-style:normal;color:var(--mute)}
.hero .lead{max-width:30em}
.hero-cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:30px}
.price-from{font-size:15px;color:var(--mute)}.price-from b{color:var(--ink);font-size:clamp(28px,3vw,36px);font-weight:600;letter-spacing:-.03em;display:block;line-height:1.1}
.side{display:flex;flex-direction:column;gap:20px}
.quick{display:flex;gap:10px;justify-content:flex-end}
.quick a{width:52px;height:52px;border-radius:14px;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:24px;transition:background .2s}
.quick a:hover{background:var(--red)}
.side .block{flex:1;min-height:448px}
.perks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:20px}
.perk{display:flex;gap:14px;align-items:center;border:1px solid var(--line);border-radius:999px;padding:14px 22px;font-size:15px;line-height:1.35}
.perk i{font-size:24px;color:var(--red);flex:none}
/* devices */
.devs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.dev{background:var(--panel);border-radius:22px;padding:28px 16px 22px;text-align:center;transition:background .2s,transform .2s}
.dev:hover{background:#ebebef;transform:translateY(-3px)}
.dev i{font-size:52px;display:block;margin:0 auto 18px}
.dev b{display:block;font-weight:600;font-size:17px}.dev span{color:var(--mute);font-size:14px}
/* estimate */
.est{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:20px}
.est .block{min-height:440px}
.mini{display:grid;gap:12px;margin-top:28px}
.mini .row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.fld{font:inherit;font-size:16px;color:var(--ink);background:#fff;border:1.5px solid transparent;border-radius:999px;padding:15px 22px;width:100%;outline:none;transition:border-color .2s}
.fld:focus{border-color:var(--ink)}
.mini .btn{justify-self:start;margin-top:6px}
.fine{color:var(--mute);font-size:13px;margin-top:14px}
/* steps */
.steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.step{background:var(--panel);border-radius:22px;padding:26px 24px 30px;display:flex;flex-direction:column;gap:42px}
.step b{color:var(--red);font-weight:500;font-size:28px;letter-spacing:-.03em}
.step h3{font-size:18px;letter-spacing:-.02em}.step p{color:var(--mute);font-size:15px;margin-top:6px;line-height:1.5}
/* reviews */
.revs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.rev{background:var(--panel);border-radius:22px;padding:32px;display:flex;flex-direction:column;gap:24px}
.rev .stars{color:var(--red);letter-spacing:3px;font-size:15px}
.rev blockquote{margin:0;font-size:18px;line-height:1.5;flex:1}
.rev footer{display:flex;align-items:center;gap:12px}
.rev .av{width:42px;height:42px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-weight:600;font-size:15px;flex:none}
.rev footer b{display:block;font-weight:600;font-size:15px}.rev footer span{color:var(--mute);font-size:14px}
/* cta */
.cta{background:var(--red);color:#fff;border-radius:28px;padding:clamp(36px,5vw,64px);display:flex;justify-content:space-between;align-items:center;gap:28px;flex-wrap:wrap;position:relative;overflow:hidden}
.cta::before{content:"";position:absolute;right:28px;top:24px;width:180px;height:120px;background:radial-gradient(rgba(255,255,255,.3) 1.4px,transparent 1.6px) 0 0/15px 15px}
.cta>*{position:relative}
.cta h2{font-size:clamp(30px,4vw,48px);line-height:1.05}.cta p{opacity:.85;margin-top:10px;max-width:30em}
.cta-act{display:flex;gap:10px;flex-wrap:wrap}
/* page head */
.pagehead{padding:8px 0 0}
.pagehead .panel{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:28px;align-items:end}
.pagehead h1{font-size:clamp(40px,5.4vw,68px);line-height:1.02;letter-spacing:-.04em}
.pagehead .quick{justify-content:flex-end}
/* services list */
.svcs{display:grid;gap:12px}
.svc{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr) auto;gap:clamp(20px,3vw,40px);align-items:center;background:var(--panel);border-radius:28px;padding:16px clamp(16px,3vw,40px) 16px 16px}
.svc img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:18px}
.svc h2{font-size:clamp(26px,2.6vw,34px);display:flex;align-items:center;gap:12px}.svc h2 i{font-size:30px;color:var(--red)}
.svc p{color:var(--mute);margin-top:10px;max-width:34em;font-size:16px}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:16px}.tags span{background:#fff;border-radius:999px;padding:6px 14px;font-size:14px}
.svc-side{display:grid;gap:14px;justify-items:start;min-width:190px}
.svc-side div{font-size:14px;color:var(--mute)}.svc-side b{display:block;color:var(--ink);font-size:20px;font-weight:600;white-space:nowrap;letter-spacing:-.02em}
/* faq */
.faq{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(24px,5vw,72px)}
details{background:#fff;border-radius:20px;margin-bottom:10px}
summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:20px 24px;font-weight:500;font-size:17px}
summary::-webkit-details-marker{display:none}
summary i{width:32px;height:32px;border-radius:50%;background:var(--panel);display:grid;place-items:center;flex:none;transition:transform .25s,background .2s}
details[open] summary i{transform:rotate(45deg);background:var(--ink);color:#fff}
details p{color:var(--mute);padding:0 24px 22px;font-size:16px}
/* about */
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.stat{background:var(--panel);border-radius:22px;padding:28px}
.stat b{display:block;font-size:clamp(32px,3.6vw,46px);font-weight:600;letter-spacing:-.04em;line-height:1}
.stat span{color:var(--mute);font-size:15px;display:block;margin-top:8px}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px}
.split .block{min-height:480px}
.story p{font-size:18px;color:#3b3b42}.story p+p{margin-top:16px}
.values{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.val{background:var(--panel);border-radius:22px;padding:30px}.val i{font-size:30px;color:var(--red)}
.val h3{font-size:20px;margin-top:22px}.val p{color:var(--mute);font-size:16px;margin-top:8px}
.team{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.member{border:1px solid var(--line);border-radius:22px;padding:24px;display:flex;gap:14px;align-items:center}
.member .av{width:48px;height:48px;border-radius:50%;background:var(--panel);display:grid;place-items:center;font-weight:600;flex:none}
.member b{display:block;font-weight:600}.member span{color:var(--mute);font-size:14px;line-height:1.4;display:block}
/* contact */
.contact{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:20px;align-items:start}
.info{display:grid;gap:12px}
.ic{background:var(--panel);border-radius:22px;padding:24px 26px;display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;align-items:start}
.ic>i{width:48px;height:48px;border-radius:14px;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:22px}
.ic h3{font-size:14px;color:var(--mute);font-weight:400;letter-spacing:0}
.ic .big{font-size:20px;font-weight:600;letter-spacing:-.02em;display:block}
.ic .row{display:flex;justify-content:space-between;gap:12px;font-size:16px;padding:2px 0}.ic .row span:last-child{color:var(--mute)}
.ic .more{margin-top:10px;font-size:15px}.ic .more i{width:28px;height:28px;font-size:13px}
.form-panel h2{font-size:30px}.form-panel>p{color:var(--mute);margin:8px 0 26px}
.form{display:grid;gap:16px}.form .row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.form label{display:grid;gap:8px;font-size:14px;font-weight:500;padding-left:6px}
.form input,.form select,.form textarea{font:inherit;font-size:16px;font-weight:400;color:var(--ink);background:#fff;border:1.5px solid transparent;border-radius:16px;padding:14px 18px;width:100%;outline:none;transition:border-color .2s}
.form input,.form select{border-radius:999px}
.form input:focus,.form select:focus,.form textarea:focus{border-color:var(--ink)}
.form textarea{resize:vertical}.form .btn{justify-self:start;background:var(--ink)}.form-note{color:var(--mute);font-size:14px}
:focus-visible{outline:2px solid var(--red);outline-offset:3px}
/* footer */
.ft{background:var(--ink);color:#fff;margin-top:clamp(56px,7vw,104px);padding:64px 0 28px;font-size:15px}
.ft-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.3fr;gap:32px}
.ft-brand p{color:#9d9da6;margin-top:16px;max-width:22em}
.ft h4{margin:0 0 14px;font-size:15px;font-weight:500}.ft-grid a,.ft-grid span{display:block;color:#9d9da6;padding:3px 0}.ft-grid a:hover{color:#fff}
.ft-bot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:48px;padding-top:24px;border-top:1px solid #2a2a30;color:#9d9da6;font-size:14px}
.rise{animation:rise .8s cubic-bezier(.2,.7,.2,1) both}.rise2{animation-delay:.1s}
@keyframes rise{from{opacity:0;transform:translateY(16px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media(max-width:1080px){.devs{grid-template-columns:repeat(3,minmax(0,1fr))}.steps{grid-template-columns:repeat(3,minmax(0,1fr))}.svc{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}.svc-side{grid-column:2;grid-template-columns:auto auto auto;align-items:end;gap:24px}}
@media(max-width:960px){
 .hero-grid,.est,.split,.contact,.faq,.pagehead .panel{grid-template-columns:minmax(0,1fr)}
 .hero .panel{min-height:0}.side .block{min-height:380px}.quick{justify-content:flex-start}.pagehead .quick{justify-content:flex-start}
 .perks{grid-template-columns:minmax(0,1fr)}
 .revs,.values{grid-template-columns:repeat(2,minmax(0,1fr))}
 .stats,.team{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ft-grid{grid-template-columns:1fr 1fr}
}
@media(max-width:760px){
 .burger{display:grid;place-items:center}
 .nav{display:none;position:absolute;top:76px;left:0;right:0;background:#fff;flex-direction:column;align-items:stretch;gap:0;padding:8px 20px 24px;border-bottom:1px solid var(--line)}
 .nav a:not(.btn){padding:14px 0;font-size:18px;color:var(--ink);border-bottom:1px solid var(--line)}
 .nav .btn{margin-top:16px;min-height:50px}
 body.open .nav{display:flex}
 .svc{grid-template-columns:minmax(0,1fr);padding:12px 12px 24px}.svc>div{padding:0 8px}.svc-side{grid-column:1;padding:0 8px}
}
@media(max-width:600px){
 .devs,.steps{grid-template-columns:repeat(2,minmax(0,1fr))}
 .revs,.values,.team,.row2,.mini .row2,.form .row2,.ft-grid{grid-template-columns:minmax(0,1fr)}
 .side .block,.est .block,.split .block{min-height:300px}
 .svc-side{grid-template-columns:1fr 1fr}
 .panel{border-radius:22px}
}
"""

DEV_ICON = {"iPhone": "ph-device-mobile", "MacBook": "ph-laptop", "iPad": "ph-device-tablet",
            "iWatch": "ph-watch", "AirPods": "ph-headphones", "Samsung": "ph-device-mobile-camera"}
STEPS5 = [("Drop-off", "Walk in, or book on WhatsApp so the part is ready."),
          ("Diagnostic", "A full check of the device for GH₵200."),
          ("Fixed quote", "You approve the price before any work starts."),
          ("Repair", "Most jobs are done the same day, with photo updates."),
          ("Collect", "We message you the moment it's ready.")]


def studio_page(active, title, desc, body):
    return head(title, desc, "family=Onest:wght@400;500;600;700") + f'\n<body>\n{header(active)}\n<main>\n{body}\n</main>\n{footer()}\n{JS}\n</body>\n</html>\n'


def studio_quick():
    return '<div class="quick">' + "".join(
        f'<a href="services.html#{n.lower()}" aria-label="{n} repair" title="{n}"><i class="ph {DEV_ICON[n]}"></i></a>' for n in ("iPhone", "MacBook", "iWatch")) + "</div>"


def studio_steps():
    s = "".join(f'<div class="step"><b>{i:02d}</b><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(STEPS5, 1))
    return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><h2 class="h2">Repair with us is easy.</h2></div><div class="steps">{s}</div></div></section>'


def studio_reviews():
    r = "".join(f'<figure class="rev" style="margin:0"><span class="stars">★★★★★</span><blockquote>“{q}”</blockquote><footer><span class="av">{n[0]}</span><div><b>{n}</b><span>{d}</span></div></footer></figure>' for q, n, d in REVIEWS)
    return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><div><h2 class="h2">4.9 stars from 4,900+ reviews.</h2></div></div><div class="revs">{r}</div></div></section>'


def studio_cta():
    return f"""<section><div class="wrap"><div class="cta"><div><h2>Bring it in today.</h2><p>{ADDR1}, Accra. Walk-ins welcome Mon–Fri 9–7, Sat 10–5.</p></div>
<div class="cta-act"><a class="btn btn-w btn-lg" href="contact.html#book"><i class="ph-fill ph-whatsapp-logo"></i> Book on WhatsApp</a><a class="btn btn-wo btn-lg" href="{TEL}">{PHONE}</a></div></div></div></section>"""


def studio_faq(title="Questions, answered."):
    return f"""<section class="sec" style="padding-top:0"><div class="wrap"><div class="panel faq"><div><h2 class="h2">{title}</h2><p class="lead">Anything else? A technician will answer on WhatsApp.</p><div class="hero-cta"><a class="btn btn-ink" href="{WA}"><i class="ph-fill ph-whatsapp-logo"></i> Ask a question</a></div></div><div>{faq_html()}</div></div></div></section>"""


def build_studio():
    devs = "".join(f'<a class="dev" href="services.html#{s["name"].lower()}"><i class="ph {DEV_ICON[s["name"]]}"></i><b>{s["name"]}</b><span>from {s["price"].split(" –")[0]}</span></a>' for s in SERVICES)
    opts = "".join(f"<option>{s['name']}</option>" for s in SERVICES) + "<option>Other</option>"
    home = f"""<section class="hero"><div class="wrap">
<div class="hero-grid">
<div class="panel rise"><div><h1>Same&#8209;day repair for iPhone, MacBook <em>and more.</em></h1>
<p class="lead">Certified technicians in East Legon, genuine-grade parts and a lifetime warranty on every repair.</p>
<div class="hero-cta"><a class="btn btn-ink btn-lg" href="contact.html#book">Book a repair</a><a class="btn btn-out btn-lg" href="services.html">See prices</a></div></div>
<div class="price-from">Repairs from<b>GH₵800</b></div></div>
<div class="side rise rise2">{studio_quick()}<div class="block"><img src="{IMG}hero-bg.jpg" alt="Technician repairing a phone at a bright workbench" fetchpriority="high"></div></div>
</div>
<div class="perks"><div class="perk"><i class="ph ph-stethoscope"></i>GH₵200 diagnostic, fixed quote</div><div class="perk"><i class="ph ph-lightning"></i>Most repairs done the same day</div><div class="perk"><i class="ph ph-shield-check"></i>Lifetime warranty on every repair</div></div>
</div></section>
<section class="sec"><div class="wrap"><div class="head"><h2 class="h2">We repair all your devices.</h2><a class="more" href="services.html">All services <i class="ph ph-arrow-right"></i></a></div><div class="devs">{devs}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap est">
<div class="block"><img src="{IMG}img(4).jpg" alt="Technician running diagnostics on a phone" loading="lazy"></div>
<div class="panel"><h2 class="h2">We'll estimate your repair.</h2><p class="lead">Leave your details and a technician will message you on WhatsApp with a price and a time.</p>
<form id="book" class="mini" novalidate><div class="row2"><input class="fld" name="name" placeholder="Your name" autocomplete="name" aria-label="Your name"><input class="fld" name="phone" type="tel" placeholder="Phone" autocomplete="tel" aria-label="Phone"></div>
<select class="fld" name="device" aria-label="Device">{opts}</select><input class="fld" name="issue" placeholder="What's wrong? e.g. cracked screen" aria-label="What's wrong">
<a id="wa" class="btn btn-ink btn-lg" href="{WA}" target="_blank" rel="noopener"><i class="ph-fill ph-whatsapp-logo"></i> Send on WhatsApp</a></form>
<p class="fine">Opens WhatsApp with your details filled in. Nothing is sent until you press send.</p></div>
</div></section>
{studio_steps()}
{studio_reviews()}
{studio_cta()}"""

    rows = "".join(f"""<article class="svc" id="{s['name'].lower()}"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy">
<div><h2><i class="ph {DEV_ICON[s['name']]}"></i>{s['name']} repair</h2><p>{s['desc']}</p><div class="tags">{''.join(f'<span>{t}</span>' for t in s['tags'])}</div></div>
<div class="svc-side"><div>Price<b>{s['price']}</b></div><div>Turnaround<b>{s['time']}</b></div><a class="btn btn-ink" href="contact.html#book">Book</a></div></article>""" for s in SERVICES)
    services = f"""<section class="pagehead"><div class="wrap"><div class="panel rise"><div><h1>Services and prices.</h1><p class="lead">Parts and labour included. Your final quote is confirmed after the GH₵200 diagnostic, before any work starts.</p></div>{studio_quick()}</div></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap svcs">{rows}</div></section>
{studio_steps()}
{studio_faq()}
{studio_cta()}"""

    stats = "".join(f'<div class="stat"><b>{n}</b><span>{l}</span></div>' for n, l in STATS)
    vicons = ["ph-eye", "ph-shield-check", "ph-lightning"]
    vals = "".join(f'<div class="val"><i class="ph {vicons[k]}"></i><h3>{t}</h3><p>{d}</p></div>' for k, (t, d) in enumerate(VALUES))
    team = "".join(f'<div class="member"><span class="av">{"".join(w[0] for w in n.split())}</span><div><b>{n}</b><span>{r}</span></div></div>' for n, r in TEAM)
    about = f"""<section class="pagehead"><div class="wrap"><div class="panel rise"><div><h1>Repair people can trust.</h1><p class="lead">We started Wireless because device repair deserved better: more honest, faster and built around the customer.</p></div></div></div></section>
<section style="padding-top:12px"><div class="wrap stats">{stats}</div></section>
<section class="sec"><div class="wrap split"><div class="panel story"><h2 class="h2" style="margin-bottom:22px">Built out of frustration. Grown on trust.</h2>{''.join(f'<p>{p}</p>' for p in STORY)}<div class="hero-cta"><a class="btn btn-ink" href="contact.html#book">Book a repair</a></div></div>
<div class="block"><img src="{IMG}img(3).jpg" alt="Technician working on a MacBook" loading="lazy"></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><h2 class="h2">What makes us different.</h2></div><div class="values">{vals}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><div><h2 class="h2">The team.</h2><p class="lead">24 certified technicians. A few of the people you'll meet.</p></div></div><div class="team">{team}</div></div></section>
{studio_reviews()}
{studio_cta()}"""

    hours = "".join(f'<div class="row"><span>{d}</span><span>{t}</span></div>' for d, t in HOURS)
    contact = f"""<section class="pagehead"><div class="wrap"><div class="panel rise"><div><h1>Book a repair.</h1><p class="lead">Walk in, call, or send your details on WhatsApp and we'll have the part ready when you arrive.</p></div></div></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap contact">
<div class="info">
<div class="ic"><i class="ph ph-phone"></i><div><h3>Call or WhatsApp</h3><a class="big" href="{TEL}">{PHONE}</a><a class="more" href="{WA}">Chat on WhatsApp <i class="ph ph-arrow-right"></i></a></div></div>
<div class="ic"><i class="ph ph-map-pin"></i><div><h3>Visit the shop</h3><span class="big">{ADDR1}</span><span style="color:var(--mute)">{ADDR2}</span><br><a class="more" href="{MAPS}">Get directions <i class="ph ph-arrow-up-right"></i></a></div></div>
<div class="ic"><i class="ph ph-clock"></i><div><h3>Opening hours</h3>{hours}</div></div>
<div class="ic"><i class="ph ph-envelope-simple"></i><div><h3>Email</h3><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></div></div>
</div>
<div class="panel form-panel" id="book"><h2>Send your details</h2><p>We'll reply on WhatsApp with a time and an estimate.</p>{form_html()}</div>
</div></section>
{studio_faq("Before you come in.")}"""

    write("studio", {
        "style.css": STUDIO_CSS,
        "index.html": studio_page("index.html", "Wireless · Same-day iPhone & MacBook repair", "Same-day iPhone, MacBook and Samsung repair in East Legon, Accra, with a lifetime warranty.", home),
        "services.html": studio_page("services.html", "Services & prices · Wireless", "Repair prices and turnaround times for iPhone, MacBook, iPad, iWatch, AirPods and Samsung.", services),
        "about.html": studio_page("about.html", "About · Wireless", "The story and team behind Wireless, East Legon's device repair specialists.", about),
        "contact.html": studio_page("contact.html", "Book a repair · Wireless", "Book a repair on WhatsApp, call, or visit the Wireless shop in East Legon, Accra.", contact),
    })


# =====================================================================
# D. BENTO — centred, product-page feel, mixed-size photo tiles
# =====================================================================
BENTO_CSS = """/*
VOICE: modern, light, confident: a product launch page for a service.
IDEA: a bento box: every service and promise in its own tile, sized by importance.
PICTURE: large photo tiles with soft bottom gradients and floating glass chips.
COLOUR and TYPE: white, #f2f2f4 tiles, ink #0b0b0c tiles for weight, Wireless red for one tile and actions. Geist.
LAYOUT: centred headlines, floating pill nav, 4-column bento grid, giant wordmark footer.
*/
:root{--bg:#fff;--tile:#f2f2f4;--ink:#0b0b0c;--mute:#6b6b73;--line:#e6e6ea;--red:#d71a2f;--red2:#b9142a;color-scheme:light}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:96px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Geist,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%}a{color:inherit;text-decoration:none}p{margin:0}
h1,h2,h3{margin:0;font-weight:600;letter-spacing:-.04em;text-wrap:balance}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
.sec{padding:clamp(64px,8vw,120px) 0}
.c{text-align:center}.c .lead{margin-left:auto;margin-right:auto}
.h2{font-size:clamp(34px,4.6vw,56px);line-height:1.04}
.lead{color:var(--mute);font-size:clamp(17px,1.5vw,20px);max-width:34em;margin-top:16px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 26px;border-radius:999px;font-weight:500;font-size:16px;border:1px solid transparent;transition:background .2s,transform .2s,border-color .2s;white-space:nowrap}
.btn:hover{transform:translateY(-1px)}
.btn-red{background:var(--red);color:#fff}.btn-red:hover{background:var(--red2)}
.btn-ink{background:var(--ink);color:#fff}
.btn-soft{background:var(--tile)}.btn-soft:hover{background:#e7e7ea}
.btn-glass{background:rgba(255,255,255,.18);color:#fff;border-color:rgba(255,255,255,.35);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.btn-lg{min-height:56px;padding:0 30px;font-size:17px}
.acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:32px}.c .acts{justify-content:center}
/* floating header */
.hd{position:sticky;top:12px;z-index:50;padding:0 12px}
.hd-in{max-width:1100px;margin:0 auto;height:62px;padding:0 10px 0 22px;display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.82);backdrop-filter:saturate(180%) blur(16px);-webkit-backdrop-filter:saturate(180%) blur(16px);border:1px solid var(--line);border-radius:999px;box-shadow:0 8px 30px -12px rgba(0,0,0,.12)}
.logo{display:flex;align-items:center;gap:8px}.logo img{height:24px}.logo span{font-weight:700;font-size:18px;letter-spacing:-.04em}
.nav{display:flex;align-items:center;gap:6px;font-size:15px}
.nav a:not(.btn){padding:8px 14px;border-radius:999px;color:var(--mute);transition:background .2s,color .2s}
.nav a:not(.btn):hover{color:var(--ink)}.nav a.on{background:var(--tile);color:var(--ink)}
.nav .btn{min-height:42px;padding:0 18px;font-size:15px;margin-left:8px}
.burger{display:none;width:44px;height:44px;border:0;background:none;font-size:24px;cursor:pointer;color:var(--ink)}
/* hero */
.hero{padding:clamp(56px,8vw,104px) 0 0}
.badge{display:inline-flex;align-items:center;gap:10px;background:var(--tile);border-radius:999px;padding:7px 16px 7px 12px;font-size:14px;color:var(--mute)}
.badge i{width:8px;height:8px;border-radius:50%;background:#1faa59;box-shadow:0 0 0 4px rgba(31,170,89,.18)}
.hero h1{font-size:clamp(46px,8vw,104px);line-height:.98;letter-spacing:-.055em;margin-top:24px}
.hero h1 span{color:var(--red)}
.hero-pic{position:relative;margin-top:clamp(48px,6vw,72px);border-radius:32px;overflow:hidden;aspect-ratio:16/7}
.hero-pic img{width:100%;height:100%;object-fit:cover}
.chips{position:absolute;left:20px;bottom:20px;right:20px;display:flex;gap:10px;flex-wrap:wrap}
.chip{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.86);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-radius:999px;padding:10px 18px;font-size:15px;font-weight:500}
.chip i{color:var(--red);font-size:18px}
/* bento */
.bento{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:250px;gap:14px;margin-top:48px}
.t{position:relative;border-radius:28px;overflow:hidden;background:var(--tile);padding:28px;display:flex;flex-direction:column;justify-content:flex-end}
.t.w2{grid-column:span 2}.t.h2x{grid-row:span 2}
.t.photo{color:#fff}
.t.photo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s}
.t.photo::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.72),rgba(0,0,0,0) 58%)}
.t.photo>*:not(img){position:relative;z-index:1}
a.t:hover img{transform:scale(1.05)}
.t h3{font-size:clamp(24px,2.4vw,32px);line-height:1.05}
.t .sub{font-size:15px;opacity:.85;margin-top:4px}
.t .row{display:flex;justify-content:space-between;align-items:flex-end;gap:12px}
.t .go{width:44px;height:44px;border-radius:50%;background:#fff;color:var(--ink);display:grid;place-items:center;font-size:18px;flex:none;transition:transform .2s}
a.t:hover .go{transform:rotate(-45deg)}
.t.ink{background:var(--ink);color:#fff}.t.red{background:var(--red);color:#fff}
.t .num{font-size:clamp(48px,6vw,80px);font-weight:600;letter-spacing:-.05em;line-height:.95}
.t .num.sm{font-size:clamp(34px,3.6vw,54px);white-space:nowrap}
.t .ico{position:absolute;top:26px;left:28px;font-size:32px}
.t.red .ico,.t.ink .ico{color:#fff}.t .ico{color:var(--red)}
.t p{font-size:16px;opacity:.8;margin-top:8px;max-width:26em}
.t.top{justify-content:flex-start}
/* steps */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:48px;position:relative}
.step{background:var(--tile);border-radius:28px;padding:32px;text-align:left}
.step b{width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;font-weight:600;margin-bottom:40px}
.step h3{font-size:22px;letter-spacing:-.03em}.step p{color:var(--mute);margin-top:8px;font-size:16px}
/* reviews */
.revs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:48px;text-align:left}
.rev{background:var(--tile);border-radius:28px;padding:32px;display:flex;flex-direction:column;gap:22px;margin:0}
.rev:nth-child(2){background:var(--ink);color:#fff}.rev:nth-child(2) footer span{color:#a1a1aa}
.rev blockquote{margin:0;font-size:19px;line-height:1.45;letter-spacing:-.015em;flex:1}
.rev .stars{color:var(--red);letter-spacing:3px}
.rev footer b{display:block;font-weight:600}.rev footer span{color:var(--mute);font-size:14px}
/* cta */
.cta{background:var(--tile);border-radius:36px;padding:clamp(48px,7vw,96px) 24px;text-align:center}
.cta h2{font-size:clamp(40px,6vw,76px);line-height:1;letter-spacing:-.05em}
/* page head */
.pagehead{padding:clamp(56px,8vw,104px) 0 0}
.pagehead h1{font-size:clamp(44px,7vw,88px);line-height:1;letter-spacing:-.055em;margin-top:20px}
.wide{margin-top:clamp(40px,5vw,64px);border-radius:32px;overflow:hidden;aspect-ratio:16/7}.wide img{width:100%;height:100%;object-fit:cover}
/* services cards */
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:56px}
.card{background:var(--tile);border-radius:28px;padding:12px 12px 28px;display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:20px}
.card .body{padding:24px 16px 0;display:flex;flex-direction:column;gap:10px;flex:1}
.card h2{font-size:clamp(26px,2.6vw,32px)}
.card p{color:var(--mute);font-size:16px;flex:1}
.tags{display:flex;flex-wrap:wrap;gap:6px}.tags span{background:#fff;border-radius:999px;padding:5px 12px;font-size:13px}
.meta{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:14px;padding-top:18px;border-top:1px solid #e2e2e6}
.meta div{display:flex;gap:24px}.meta small{display:block;color:var(--mute);font-size:13px}.meta b{font-weight:600;white-space:nowrap}
/* faq */
.faq{max-width:780px;margin:48px auto 0;text-align:left}
details{background:var(--tile);border-radius:22px;margin-bottom:10px;transition:background .2s}
details[open]{background:#ececef}
summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:22px 26px;font-weight:500;font-size:18px}
summary::-webkit-details-marker{display:none}
summary i{flex:none;transition:transform .25s}details[open] summary i{transform:rotate(45deg)}
details p{color:var(--mute);padding:0 26px 24px}
/* about */
.cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,5vw,64px);margin-top:40px;text-align:left;font-size:19px;color:#34343a}
.team{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:40px}
.member{display:flex;align-items:center;gap:12px;background:var(--tile);border-radius:999px;padding:8px 22px 8px 8px}
.member .av{width:44px;height:44px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-weight:600;font-size:14px}
.member b{display:block;font-weight:600;font-size:15px;line-height:1.2}.member span{font-size:13px;color:var(--mute)}
/* contact */
.cb{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:56px}
.cb .t{min-height:220px}
.cb .t .big{font-size:clamp(22px,2.2vw,28px);font-weight:600;letter-spacing:-.03em;line-height:1.15}
.cb .t small{display:block;font-size:14px;opacity:.75;margin-bottom:6px}
.cb .hrs .r{display:flex;justify-content:space-between;font-size:15px;padding:2px 0}.cb .hrs .r span:last-child{color:var(--mute)}
.formt{grid-column:span 4;background:var(--tile);border-radius:28px;padding:clamp(28px,4vw,56px);display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:clamp(24px,4vw,56px)}
.formt h2{font-size:clamp(30px,3.4vw,42px)}
.form{display:grid;gap:16px}.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.form label{display:grid;gap:8px;font-size:14px;font-weight:500}
.form input,.form select,.form textarea{font:inherit;font-size:16px;font-weight:400;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;width:100%;outline:none;transition:border-color .2s,box-shadow .2s}
.form input:focus,.form select:focus,.form textarea:focus{border-color:var(--ink);box-shadow:0 0 0 4px rgba(0,0,0,.06)}
.form textarea{resize:vertical}.form .btn{justify-self:start}.form-note{color:var(--mute);font-size:14px}
:focus-visible{outline:2px solid var(--red);outline-offset:3px}
/* footer */
.ft{padding:clamp(64px,8vw,112px) 0 28px;font-size:15px;overflow:hidden}
.ft-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.3fr;gap:32px;padding-top:40px;border-top:1px solid var(--line)}
.ft-brand p{color:var(--mute);margin-top:16px;max-width:22em}
.ft h4{margin:0 0 14px;font-size:15px;font-weight:600}.ft-grid a,.ft-grid span{display:block;color:var(--mute);padding:3px 0}.ft-grid a:hover{color:var(--ink)}
.ft-bot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:40px;color:var(--mute);font-size:14px}
.ft::after{content:"wireless";display:block;text-align:center;font-weight:700;letter-spacing:-.07em;line-height:.8;font-size:clamp(90px,22vw,300px);color:var(--tile);margin-top:48px;user-select:none}
.rise{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}.rise2{animation-delay:.15s}
@keyframes rise{from{opacity:0;transform:translateY(20px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media(max-width:960px){
 .bento{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:230px}
 .t.w2{grid-column:span 2}
 .steps,.revs{grid-template-columns:minmax(0,1fr)}
 .cards{grid-template-columns:minmax(0,1fr)}
 .cb{grid-template-columns:repeat(2,minmax(0,1fr))}.formt{grid-column:span 2;grid-template-columns:minmax(0,1fr)}
 .ft-grid{grid-template-columns:1fr 1fr}
 .hero-pic,.wide{aspect-ratio:4/3}
}
@media(max-width:760px){
 .burger{display:grid;place-items:center}
 .hd-in{border-radius:28px;flex-wrap:wrap;height:auto;min-height:62px;padding:8px 10px 8px 22px}
 .nav{display:none;width:100%;flex-direction:column;align-items:stretch;gap:2px;padding:8px 0 10px}
 .nav a:not(.btn){padding:12px 14px;font-size:17px;color:var(--ink)}
 .nav .btn{margin:8px 0 0;min-height:50px}
 body.open .nav{display:flex}
}
@media(max-width:600px){
 .bento{grid-template-columns:minmax(0,1fr);grid-auto-rows:220px}
 .t.w2{grid-column:span 1}.t.h2x{grid-row:span 1}
 .cols,.row2,.ft-grid{grid-template-columns:minmax(0,1fr)}
 .cb{grid-template-columns:minmax(0,1fr)}.formt{grid-column:span 1}
 .chips{left:12px;right:12px;bottom:12px}.chip{font-size:13px;padding:8px 14px}
 .chip:nth-child(3){display:none}
}
"""


def bento_page(active, title, desc, body):
    return head(title, desc, "family=Geist:wght@400;500;600;700") + f'\n<body>\n{header(active)}\n<main>\n{body}\n</main>\n{footer()}\n{JS}\n</body>\n</html>\n'


BENTO_LAYOUT = ["w2 h2x", "w2", "", "", "w2", "w2"]


def bento_services():
    return "".join(f"""<a class="t photo {BENTO_LAYOUT[k]}" href="services.html#{s['name'].lower()}"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy">
<div class="row"><div><h3>{s['name']}</h3><div class="sub">From {s['price'].split(' –')[0]} · {s['time']}</div></div><span class="go"><i class="ph ph-arrow-up-right"></i></span></div></a>""" for k, s in enumerate(SERVICES))


def bento_why():
    return f"""<div class="bento" style="grid-auto-rows:230px">
<div class="t ink w2"><i class="ph ph-wrench ico"></i><div class="num">12,500+</div><p>Repairs completed since 2018 by 24 certified technicians.</p></div>
<div class="t red"><i class="ph ph-shield-check ico"></i><h3>Lifetime warranty</h3><p>Parts and labour, for as long as you own it.</p></div>
<div class="t"><i class="ph ph-lightning ico"></i><h3>Same day</h3><p style="color:var(--mute);opacity:1">Most repairs done while you wait.</p></div>
<div class="t"><i class="ph ph-receipt ico"></i><h3>GH₵200 diagnostic</h3><p style="color:var(--mute);opacity:1">Fixed quote before any work.</p></div>
<div class="t"><i class="ph ph-seal-check ico"></i><h3>Genuine-grade parts</h3><p style="color:var(--mute);opacity:1">Tested before they go in.</p></div>
<div class="t w2 photo"><img src="{IMG}img(2).jpg" alt="Board-level repair under a microscope" loading="lazy"><div><div class="num">4.9 ★</div><div class="sub">Average across 4,900+ reviews</div></div></div>
</div>"""


def bento_steps():
    s = "".join(f'<div class="step"><b>{i}</b><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS, 1))
    return f'<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">Three steps. No surprises.</h2><p class="lead">You know the price before we pick up a screwdriver.</p><div class="steps">{s}</div></div></section>'


def bento_reviews():
    r = "".join(f'<figure class="rev"><span class="stars">★★★★★</span><blockquote>“{q}”</blockquote><footer><b>{n}</b><span>{d}</span></footer></figure>' for q, n, d in REVIEWS)
    return f'<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">Loved in East Legon.</h2><p class="lead">4.9 stars across more than 4,900 reviews.</p><div class="revs">{r}</div></div></section>'


def bento_cta():
    return f"""<section><div class="wrap"><div class="cta"><h2>Broken today.<br>Fixed today.</h2><p class="lead" style="margin:18px auto 0">{ADDR1}, Accra · Mon–Fri 9–7 · Sat 10–5</p>
<div class="acts" style="justify-content:center"><a class="btn btn-red btn-lg" href="contact.html#book"><i class="ph-fill ph-whatsapp-logo"></i> Book on WhatsApp</a><a class="btn btn-ink btn-lg" href="{TEL}"><i class="ph ph-phone"></i> {PHONE}</a></div></div></div></section>"""


def bento_head(badge, h1, lead):
    return f'<section class="pagehead"><div class="wrap c rise"><span class="badge"><i></i>{badge}</span><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'


def build_bento():
    home = f"""<section class="hero"><div class="wrap c">
<div class="rise"><span class="badge"><i></i>Walk-ins welcome · East Legon, Accra</span>
<h1>Your devices,<br>fixed <span>today.</span></h1>
<p class="lead">Expert repair for iPhone, MacBook, iPad, iWatch, AirPods and Samsung, with a lifetime warranty on every job.</p>
<div class="acts"><a class="btn btn-red btn-lg" href="contact.html#book">Book a repair</a><a class="btn btn-soft btn-lg" href="services.html">See prices</a></div></div>
<div class="hero-pic rise rise2"><img src="{IMG}hero-bg.jpg" alt="Technician repairing a phone at a bright workbench" fetchpriority="high">
<div class="chips"><span class="chip"><i class="ph-fill ph-star"></i>4.9 from 4,900+ reviews</span><span class="chip"><i class="ph ph-shield-check"></i>Lifetime warranty</span><span class="chip"><i class="ph ph-lightning"></i>Same-day service</span></div></div>
</div></section>
<section class="sec"><div class="wrap c"><h2 class="h2">What we repair.</h2><p class="lead">Every major Apple device, plus Samsung Galaxy. Prices include parts and labour.</p><div class="bento" style="text-align:left">{bento_services()}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">Why people choose Wireless.</h2><div style="text-align:left">{bento_why()}</div></div></section>
{bento_steps()}
{bento_reviews()}
{bento_cta()}"""

    cards = "".join(f"""<article class="card" id="{s['name'].lower()}"><img src="{IMG}{s['img']}" alt="{s['name']} repair" loading="lazy"><div class="body">
<h2>{s['name']} repair</h2><p>{s['desc']}</p><div class="tags">{''.join(f'<span>{t}</span>' for t in s['tags'])}</div>
<div class="meta"><div><span><small>Price</small><b>{s['price']}</b></span><span><small>Turnaround</small><b>{s['time']}</b></span></div><a class="btn btn-ink" href="contact.html#book">Book</a></div></div></article>""" for s in SERVICES)
    services = f"""{bento_head('Parts and labour included', 'Services and prices.', 'Your final quote is confirmed after the GH₵200 diagnostic, before any work starts.')}
<section class="sec" style="padding-top:0"><div class="wrap"><div class="cards">{cards}</div></div></section>
{bento_steps()}
<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">Questions.</h2><div class="faq">{faq_html()}</div></div></section>
{bento_cta()}"""

    vals = "".join(f'<div class="t {cls}"><i class="ph {ic} ico"></i><h3>{t}</h3><p{"" if cls else " style=color:var(--mute);opacity:1"}>{d}</p></div>' for (t, d), ic, cls in zip(VALUES, ["ph-eye", "ph-shield-check", "ph-lightning"], ["", "red", "ink"]))
    team = "".join(f'<div class="member"><span class="av">{"".join(w[0] for w in n.split())}</span><div><b>{n}</b><span>{r}</span></div></div>' for n, r in TEAM)
    stats = "".join(f'<div class="t {cls}"><div class="num sm">{n}</div><p{"" if cls else " style=color:var(--mute);opacity:1"}>{l}</p></div>' for (n, l), cls in zip(STATS, ["ink", "", "", "red"]))
    about = f"""{bento_head('Since 2018', 'Repair people can trust.', 'We started Wireless because device repair deserved better: more honest, faster and built around the customer.')}
<section><div class="wrap"><div class="wide rise rise2"><img src="{IMG}img(3).jpg" alt="Technician working on a MacBook"></div></div></section>
<section class="sec"><div class="wrap c"><h2 class="h2">Built out of frustration.<br>Grown on trust.</h2><div class="cols">{''.join(f'<p>{p}</p>' for p in STORY)}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="bento" style="grid-auto-rows:220px;margin-top:0">{stats}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">What makes us different.</h2><div class="bento" style="grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:260px;text-align:left">{vals}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">The team.</h2><p class="lead">24 certified technicians. A few of the people you'll meet.</p><div class="team">{team}</div></div></section>
{bento_reviews()}
{bento_cta()}"""

    hours = "".join(f'<div class="r"><span>{d}</span><span>{t}</span></div>' for d, t in HOURS)
    contact = f"""{bento_head('Usually replies within minutes', 'Book a repair.', "Walk in, call, or send your details on WhatsApp and we'll have the part ready when you arrive.")}
<section class="sec" style="padding-top:0"><div class="wrap"><div class="cb">
<a class="t red w2" href="{TEL}"><i class="ph ph-phone ico"></i><small>Call or WhatsApp</small><span class="big" style="font-size:clamp(28px,3.4vw,44px)">{PHONE}</span></a>
<a class="t photo w2" href="{MAPS}"><img src="{IMG}hero-bg.jpg" alt="The Wireless workshop" loading="lazy"><div class="row"><div><small>Visit the shop · get directions</small><span class="big">{ADDR1}<br>{ADDR2}</span></div><span class="go"><i class="ph ph-arrow-up-right"></i></span></div></a>
<div class="t w2 hrs"><i class="ph ph-clock ico"></i><small style="color:var(--mute);opacity:1">Opening hours</small>{hours}</div>
<a class="t ink w2" href="mailto:{EMAIL}"><i class="ph ph-envelope-simple ico"></i><small>Email</small><span class="big">{EMAIL}</span></a>
<div class="formt" id="book"><div><h2>Send your details.</h2><p class="lead">We'll reply on WhatsApp with a time and an estimate.</p></div>{form_html()}</div>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap c"><h2 class="h2">Before you come in.</h2><div class="faq">{faq_html()}</div></div></section>"""

    write("bento", {
        "style.css": BENTO_CSS,
        "index.html": bento_page("index.html", "Wireless · Your devices, fixed today", "Same-day iPhone, MacBook and Samsung repair in East Legon, Accra, with a lifetime warranty.", home),
        "services.html": bento_page("services.html", "Services & prices · Wireless", "Repair prices and turnaround times for iPhone, MacBook, iPad, iWatch, AirPods and Samsung.", services),
        "about.html": bento_page("about.html", "About · Wireless", "The story and team behind Wireless, East Legon's device repair specialists.", about),
        "contact.html": bento_page("contact.html", "Book a repair · Wireless", "Book a repair on WhatsApp, call, or visit the Wireless shop in East Legon, Accra.", contact),
    })


# =====================================================================
# Chooser page: concepts/index.html (and a root copy for the share link)
# =====================================================================
CONCEPTS = [
    ("clean", "A · Clean", "Light and product-led. White space, soft grey trays, rounded photography. Closest to Apple's own feel.", "Inter"),
    ("noir", "B · Noir", "Dark and cinematic. Full-bleed workshop photography, red accents, bold service cards.", "Manrope"),
    ("studio", "C · Studio", "Soft and friendly. Rounded grey panels, one red colour block, black pill buttons and device icons.", "Onest"),
    ("bento", "D · Bento", "Modern and centred. Floating pill menu, services as photo tiles in a bento grid, big centred headlines.", "Geist"),
]


def chooser(prefix, img):
    cards = "".join(f"""<a class="c" href="{prefix}{slug}/index.html"><div class="shot"><img src="{prefix}{slug}/preview.jpg" alt="{name} homepage preview"></div>
<div class="m"><h2>{name}</h2><p>{d}</p><span>Typeface: {f} · 4 pages <i class="ph ph-arrow-right"></i></span></div></a>""" for slug, name, d, f in CONCEPTS)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wireless website concepts</title>
<meta name="claude:search" content="A chooser page presenting four complete minimalist website concepts for a phone and laptop repair shop: a light product-led design, a dark cinematic design a soft panel-based design and a bento-grid design. Each card shows a homepage preview and opens a full four-page site with home, services, about and contact pages.">
<link rel="icon" href="{img}logo-mark.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<style>
/*
VOICE: a calm presentation table. IDEA: three proofs laid side by side for a client to pick.
PICTURE: real screenshots of each homepage. COLOUR and TYPE: white, ink, Wireless red; Inter.
LAYOUT: short intro, three equal cards, stacked on phones.
*/
:root{{--ink:#111;--mute:#6b6b72;--line:#e7e7ea;--red:oklch(.5 .2 24);color-scheme:light}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;font:17px/1.55 Inter,system-ui,sans-serif;color:var(--ink);background:#fff;-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}img{{display:block;width:100%}}
.w{{max-width:1240px;margin:0 auto;padding:clamp(40px,6vw,88px) 24px}}
.top{{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:-.03em;font-size:18px}}.top img{{height:24px;width:auto}}
h1{{font-size:clamp(36px,5vw,56px);line-height:1.04;letter-spacing:-.045em;margin:40px 0 0;max-width:14em;text-wrap:balance}}
.lead{{color:var(--mute);margin-top:16px;max-width:38em}}
.g{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:56px}}
.c{{border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;transition:transform .25s,box-shadow .25s}}
.c:hover{{transform:translateY(-4px);box-shadow:0 24px 48px -24px rgba(0,0,0,.25)}}
.shot{{aspect-ratio:16/10;overflow:hidden;border-bottom:1px solid var(--line);background:#f5f5f7}}.shot img{{height:100%;object-fit:cover;object-position:top}}
.m{{padding:24px;display:flex;flex-direction:column;gap:8px;flex:1}}
.m h2{{margin:0;font-size:22px;letter-spacing:-.03em}}.m p{{margin:0;color:var(--mute);font-size:16px;flex:1}}
.m span{{font-size:14px;font-weight:600;color:var(--red);display:flex;align-items:center;gap:6px;margin-top:8px}}
.note{{margin-top:40px;color:var(--mute);font-size:15px}}
@media(max-width:900px){{.g{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body><div class="w">
<div class="top"><img src="{img}logo-mark.png" alt="">wireless</div>
<h1>Four website directions to choose from.</h1>
<p class="lead">Each one is a complete site with Home, Services, About and Contact pages, using the same content, photos and WhatsApp booking. Open one, click through it, and pick the feel you like best.</p>
<div class="g">{cards}</div>
<p class="note">Team photos are left out until real staff photos are available. Booking opens WhatsApp with the customer's details filled in.</p>
</div></body></html>
"""


if __name__ == "__main__":
    build_clean()
    build_noir()
    build_studio()
    build_bento()
    with open(os.path.join(ROOT, "index.html"), "w") as fh:
        fh.write(chooser("", "../assets/images/"))
    with open(os.path.join(ROOT, "_share_index.html"), "w") as fh:
        fh.write(chooser("concepts/", "assets/images/"))
    print("built")
