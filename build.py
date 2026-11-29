#!/usr/bin/env python3
"""Generate a public, noindex, static Webflow concept preview (not a live booking system)."""
from pathlib import Path
from html import escape as e
from urllib.parse import quote
from datetime import datetime, timezone

ROOT = Path(__file__).parent / 'docs'
BASE = 'https://andrianventures.github.io/floors-today-preview/'
PAGES = {
 '': ('Shop-at-home flooring in metro Atlanta', 'See flooring choices in your home. Preview a free in-home measure and estimate flow with Floors Today.'),
 'how-it-works': ('How it works', 'Explore the shop-at-home process: tell us about your rooms, see samples in your light, and review your estimate.'),
 'payment-options': ('Payment options', 'Discuss flooring payment options with the Floors Today team during an in-home estimate.'),
 'about': ('About Floors Today', 'Get to know the metro Atlanta shop-at-home flooring concept for Floors Today, LLC.'),
 'contact': ('Contact Floors Today', 'Start a flooring conversation in the metro Atlanta area.'),
 'gives-back': ('Gives back', 'Learn about the community involvement concept for Floors Today.'),
 'older-homes': ('Flooring in older homes', 'Ask about older floors and lead-safe planning before work begins.'),
 'waterproof-lvp': ('Waterproof LVP flooring', 'Compare luxury vinyl plank samples at home and request a measure for your rooms.'),
 'carpet': ('Carpet flooring', 'Feel carpet textures in your own home and talk through room-by-room choices.'),
 'laminate': ('Laminate flooring', 'Explore laminate styles at home and plan a measured flooring estimate.'),
 'hardwood': ('Hardwood flooring', 'See hardwood samples in your home and talk through a flooring plan.'),
 'areas/atlanta': ('Flooring in Atlanta', 'Shop-at-home flooring concept for Atlanta homeowners; exact service ZIPs pending owner confirmation.'),
 'areas/sandy-springs': ('Flooring in Sandy Springs', 'Explore the Sandy Springs flooring service-area concept; exact service ZIPs pending owner confirmation.'),
 'areas/roswell': ('Flooring in Roswell', 'Explore the Roswell flooring service-area concept; exact service ZIPs pending owner confirmation.'),
 'areas/alpharetta': ('Flooring in Alpharetta', 'Explore the Alpharetta flooring service-area concept; exact service ZIPs pending owner confirmation.'),
 'areas/marietta': ('Flooring in Marietta', 'Explore the Marietta flooring service-area concept; exact service ZIPs pending owner confirmation.'),
 'areas/decatur': ('Flooring in Decatur', 'Explore the Decatur flooring service-area concept; exact service ZIPs pending owner confirmation.'),
 'book': ('Request an in-home measure', 'Preview a short, mobile-friendly flooring measure request; demo submissions are never sent.'),
 'thank-you': ('Booking confirmation', 'A confirmation screen concept, reserved for verified CRM-accepted bookings.'),
 'offers/facebook': ('Flooring samples at your door', 'Facebook and Instagram flooring campaign landing-page concept with no navigation.'),
 'offers/direct-mail': ('A better floor starts at home', 'Direct-mail flooring landing-page concept with no navigation.'),
 'privacy': ('Privacy policy — draft', 'Preview-only privacy page pending the owner’s approved policy and vendor configuration.'),
 'text-messaging-terms': ('Text messaging terms — draft', 'Preview-only text-messaging terms pending the owner’s approved consent language and legal review.'),
}

def link(slug='', fragment=''):
 return BASE + (slug+'/' if slug else '') + fragment

def anchor(slug,text): return f'<a href="{link(slug)}">{e(text)}</a>'

def header(ad=False):
 nav='' if ad else '<nav id="main-nav" class="nav" aria-label="Main navigation">'+''.join(anchor(s,t) for s,t in [('how-it-works','How it works'),('waterproof-lvp','Flooring'),('payment-options','Payment options'),('about','About'),('contact','Contact')])+f'<a class="nav-cta" href="{link("book")}">Book a free measure →</a></nav><button class="menu-toggle" aria-label="Toggle menu" aria-expanded="false" aria-controls="main-nav"><i></i><i></i><i></i></button>'
 return f'<div class="preview-ribbon">INDEPENDENT DESIGN PREVIEW · NOT THE OFFICIAL FLOORS TODAY SITE · FORM DOES NOT SEND</div><a class="skip" href="#main">Skip to content</a><header class="header"><div class="wrap header-inner"><a href="{BASE}" class="brand" aria-label="Floors Today concept home"><span class="brand-mark" aria-hidden="true">FT</span><span class="brand-name">FLOORS TODAY<small>YOUR HOME’S PERFECT FLOOR AWAITS.</small></span></a>{nav}{"<span class=\"ad-small\">Design preview · number pending</span>" if ad else ""}</div></header>'

def footer():
 cols=[('Explore',[('how-it-works','How it works'),('payment-options','Payment options'),('older-homes','Older homes'),('gives-back','Gives back')]),('Floors',[('waterproof-lvp','Waterproof LVP'),('carpet','Carpet'),('laminate','Laminate'),('hardwood','Hardwood')]),('Details',[('contact','Contact'),('privacy','Privacy draft'),('text-messaging-terms','Text terms draft'),('book','Booking demo')])]
 column=''.join('<div class="footer-col"><strong>'+heading+'</strong>'+''.join(anchor(s,t) for s,t in links)+'</div>' for heading,links in cols)
 return f'<footer class="footer"><div class="wrap"><div class="footer-grid"><div><a class="brand" href="{BASE}"><span class="brand-mark" aria-hidden="true">FT</span><span class="brand-name">FLOORS TODAY<small>YOUR HOME’S PERFECT FLOOR AWAITS.</small></span></a><p class="sample-copy" style="color:#cce0d5;margin-top:22px">Independent speculative preview. Placeholder monogram, stock rooms, and sample copy; no affiliation or approval implied.</p></div>{column}</div><div class="footer-bottom">© Floors Today concept preview · No real calls, leads, appointments, or tracking are active. Six city pages are illustrative, not service commitments.</div></div></footer><div class="sticky-bar"><a href="{link("contact")}">Call · number pending</a><a href="{link("book")}">Book a measure →</a></div>'

def booking_form(prefix):
 def field(name,label,kind='text',extra='',wide=''):
  return f'<div class="field {wide}"><label for="{prefix}-{name}">{label}</label><input id="{prefix}-{name}" name="{name}" type="{kind}" {extra} required></div>'
 step0=field('zip','ZIP code','text','inputmode="numeric" pattern="[0-9]{5}" maxlength="5" autocomplete="postal-code"')+f'<div class="field"><label for="{prefix}-product">Flooring interest</label><select id="{prefix}-product" name="product" required><option value="">Choose one</option>'+''.join(f'<option>{x}</option>' for x in ['Waterproof LVP','Carpet','Laminate','Hardwood','Not sure yet'])+'</select></div>'
 step0+=f'<div class="field"><label for="{prefix}-rooms">Rough room count</label><select id="{prefix}-rooms" name="rooms" required><option value="">Choose one</option>'+''.join(f'<option>{n}</option>' for n in ['1','2','3','4','5+'])+'</select></div>'
 step0+=field('home_year','Year home was built','number','min="1800" max="2027" placeholder="e.g., 1985"')
 step1=field('full_name','Full name','text','autocomplete="name"', 'full')+field('mobile','Mobile phone','tel','autocomplete="tel" pattern="[+0-9() .-]{10,20}"')+field('email','Email','email','autocomplete="email"')+field('street','Street address','text','autocomplete="street-address"','full')
 hidden=''.join(f'<input type="hidden" name="{n}" value="">' for n in ['page_url','utm_source','utm_medium','utm_campaign','fbclid','timestamp','consent_text_version'])
 return f'''<form data-demo-booking novalidate aria-label="Flooring measure request design preview" autocomplete="on">{hidden}<div class="progress" aria-hidden="true"><span class="active"></span><span></span></div><div class="form-step"><h3 tabindex="-1">First, tell us about your floor.</h3><p class="sub">Step 1 of 2 · About your home</p><div class="fields">{step0}</div><div class="form-controls"><button class="button button-dark" type="button" data-next>Continue →</button></div></div><div class="form-step" hidden><h3 tabindex="-1">Where can we reach you?</h3><p class="sub">Step 2 of 2 · Your details</p><div class="fields">{step1}</div><label class="consent"><input type="checkbox" name="consent" required><span>Demo acknowledgment only: I understand this preview does not send my information or book an appointment. <strong>Owner-supplied marketing/SMS consent language is not yet installed.</strong></span></label><div class="form-controls"><button class="back" type="button" data-back>← Back</button><button class="button button-dark" type="submit">Preview request · no send</button></div></div><p class="form-error" role="status" aria-live="polite"></p><div class="review-box" role="status" aria-live="polite" hidden></div><p class="form-disclaimer">Design demonstration only. Sample ZIP allowlist; no webhook, CRM, scheduling, analytics, or call tracking is connected. Never enter sensitive data here.</p></form>'''

def form_section(prefix='main', title='Let’s see what your rooms need.', ad=False):
 return f'<section class="form-area" id="{"measure-again" if "second" in prefix else "measure"}"><div class="wrap form-layout"><div class="form-copy"><span class="eyebrow">YOUR FREE IN-HOME MEASURE</span><h2>{e(title)}</h2><p>Tell us a little about your home. In the finished site, a real request would go straight to the owner’s CRM. This public concept does not send anything.</p><ul><li>See samples where they’ll live</li><li>Talk through the rooms and materials</li><li>Get a measured estimate from the team</li></ul></div><div class="form-card">{booking_form(prefix)}</div></div></section>'

def trust():return '<div class="trust"><div class="wrap trust-inner"><span><b>✓</b> Shop at home</span><span><b>✓</b> Free measure concept</span><span><b>✓</b> Samples in your light</span><span><b>✓</b> Metro Atlanta launch plan</span></div></div>'

def hero(title='A floor you love starts right at home.',intro='We bring flooring samples to you, measure your space, and help you find a floor that feels right in your home.',ad=False):
 return f'<section class="hero"><div class="hero-grid"><div class="hero-copy"><span class="eyebrow gold">METRO ATLANTA · SHOP-AT-HOME FLOORING</span><h1>{title}</h1><p>{intro}</p><div class="hero-actions"><a class="button" href="#measure">Preview a free measure →</a>{"" if ad else f"<a class='text-call' href='{link('how-it-works')}'>See how it works ↗</a>"}</div></div><div class="hero-photo"><img src="{BASE}assets/interior-one.jpg" width="1400" height="952" fetchpriority="high" alt="Illustrative bright living room with warm wood floors and a neutral area rug"><span class="photo-caption">Illustrative stock interior · not a Floors Today project</span></div></div></section>'

def gallery():return f'<section class="section alt" id="inspiration"><div class="wrap"><div class="section-head"><span class="eyebrow">PICTURE THE POSSIBILITY</span><h2>See what a new floor could feel like.</h2><p>Bring the samples into your own light before making a decision.</p></div><div class="photo-pair"><figure><img src="{BASE}assets/interior-two.jpg" loading="lazy" width="1000" height="667" alt="Illustrative dining room with light-toned wood flooring"><figcaption>Illustrative flooring inspiration · stock photo</figcaption></figure><figure><img src="{BASE}assets/interior-one.jpg" loading="lazy" width="1400" height="952" alt="Illustrative living room with warm wood flooring"><figcaption>Illustrative flooring inspiration · stock photo</figcaption></figure></div><p class="note">Actual before/after customer photos have not been supplied. These are not a before/after pair or claims about Floors Today’s work.</p></div></section>'

def steps():return '<section class="section"><div class="wrap"><div class="section-head"><span class="eyebrow">THREE EASY STEPS</span><h2>From “maybe” to measured.</h2></div><div class="steps"><div class="step"><h3>Tell us about your rooms</h3><p>Share the floor you’re considering, how many rooms, and where you live.</p></div><div class="step"><h3>See samples at home</h3><p>Compare texture and color in the light you actually live with.</p></div><div class="step"><h3>Plan the next step</h3><p>Review your measurements and discuss options with the flooring team.</p></div></div></div></section>'

def products():return '<section class="section alt"><div class="wrap"><div class="section-head"><span class="eyebrow">FLOORS FOR REAL LIFE</span><h2>Start with what feels right.</h2><p>No showroom guesswork. Explore a few directions before seeing samples in your space.</p></div><div class="products">'+''.join(f'<a class="product" href="{link(s)}"><div class="sample" aria-hidden="true"></div><div><h3>{e(t)}</h3><small>Explore flooring →</small></div></a>' for s,t in [('waterproof-lvp','Waterproof LVP'),('carpet','Carpet'),('laminate','Laminate'),('hardwood','Hardwood')])+'</div><p class="note">Sample textures above are graphic illustrations, not product swatches or inventory.</p></div></section>'

def final():return f'<section class="final"><div class="wrap final-inner"><div><span class="eyebrow gold">A GOOD PLACE TO START</span><h2>Ready to see the possibilities in your own home?</h2><p>Take the short request flow. The live site will connect this to the owner’s CRM.</p></div><a class="button" href="{link("book")}">Preview the request →</a></div></section>'

def rich(slug):
 if slug.startswith('areas/'):
  city=PAGES[slug][0].replace('Flooring in ','')
  return f'<p>Picture flooring samples in your own living room. This page shows how a local service-area landing page might answer a homeowner in {e(city)} without pretending the coverage is confirmed.</p><div class="area-callout"><strong>Coverage check:</strong> {e(city)} is an illustrative page. Floors Today must approve actual ZIPs and service boundaries before this page goes live.</div><h2>What happens at home?</h2><p>Start with your rooms, compare materials in your light, then discuss measurements and next steps with the team.</p>'
 data={
 'how-it-works':'<p>Shopping for a floor is easier when the samples come to you. Tell the team about your rooms and what matters most, then compare choices at home rather than under showroom lights.</p><h2>First: share your project</h2><p>Let us know your flooring interest, room count, ZIP, and the age of your home.</p><h2>Next: look at your space</h2><p>A home visit lets the team see the rooms and discuss fit, transitions, and practical questions.</p><h2>Then: review your estimate</h2><p>Talk through your options and the next steps before any work begins. Final process details are subject to owner approval.</p>',
 'payment-options':'<p>A new floor is a meaningful home decision. During a real visit, ask the team about the payment methods available for your project.</p><div class="area-callout">Specific financing programs, rates, eligibility, and lender disclosures were not provided. No financing offer is advertised in this preview.</div>',
 'about':'<p>Floors Today, LLC is planning a metro Atlanta shop-at-home flooring launch in February 2027. The idea is simple: bring samples into the rooms where your next floor will actually live.</p><p>This draft needs the owner’s story, team portraits, credentials, and approved brand kit before publication. We have not invented them.</p>',
 'contact':'<p>Have a flooring question? Start with the request form below. A public contact number and address have not been provided for this preview.</p>',
 'gives-back':'<p>Good neighbors matter. This page reserves room for Floors Today’s own community program, with specific partners and activities to be supplied and verified by the owner.</p>',
 'older-homes':'<p>Older homes can have surprises beneath existing flooring. Before planning removal or installation, tell the team when your home was built and what flooring is there today.</p><p>For homes built before 1978, lead-safe requirements may apply to certain renovation work. Ask a qualified professional about the specific scope before disturbing painted surfaces; this preview does not claim certification or provide safety advice for your project.</p>',
 'waterproof-lvp':'<p>Luxury vinyl plank can be a practical option for busy rooms. The right choice depends on the room, subfloor, product specifications, and the look you want.</p><p>Compare real samples in your light and ask the team about wear layers, water exposure, transitions, and care. “Waterproof” does not mean a floor or subfloor is flood-proof.</p>',
 'carpet':'<p>For rooms where comfort underfoot matters, carpet offers a different feel. Compare texture, color, and pile in your own room rather than guessing from a screen.</p><p>Ask about padding, cleaning, traffic patterns, and stairs during a home visit.</p>',
 'laminate':'<p>Laminate gives you a range of wood-look directions. Product construction and moisture ratings vary, so bring the room’s real conditions into the conversation.</p><p>See samples alongside your paint, daylight, and furnishings before deciding.</p>',
 'hardwood':'<p>Hardwood brings natural grain and character to a room. Your subfloor, moisture conditions, species, finish, and budget all shape the right plan.</p><p>Compare samples at home and discuss the installation approach with the team.</p>',
 'privacy':'<div class="legal-draft"><strong>Draft only — not a legal policy.</strong> This preview does not send form entries to an owner or vendor. Final privacy language requires the owner’s actual contact details, Webflow/Zapier/Floorzap setup, analytics configuration, retention rules, and counsel review.</div><p>We have intentionally not invented a collection, retention, deletion, or third-party sharing promise. The published site needs an approved policy before real lead capture or analytics go live.</p>',
 'text-messaging-terms':'<div class="legal-draft"><strong>Draft only — not consent terms.</strong> The business must provide exact SMS consent copy, program description, opt-out instructions, message frequency, carrier disclosure, and contact details; legal review is required before deployment.</div><p>No texts are sent by this demo. Its unchecked acknowledgment is only a preview interaction, not production SMS consent.</p>',
 'thank-you':'<div class="success-guard"><strong>This is a gated confirmation design, not proof of a booking.</strong> The demo never links here after form preview. In production, redirect here only after the CRM accepts the lead; do not fire a “booked appointment” conversion on a mere form view or failed delivery.</div><p>Once integrated, show the confirmed next step and a real contact number supplied by the owner.</p>'}
 return data.get(slug,'')

def generic(slug):
 title,desc=PAGES[slug]; lower=f'<section class="section"><div class="wrap copy">{rich(slug)}<div class="list-links">{anchor("how-it-works","How it works")}{anchor("waterproof-lvp","Explore LVP")}{anchor("carpet","Explore carpet")}{anchor("book","Request a measure")}</div></div></section>'
 if slug=='book':return f'<div class="page-hero"><div class="wrap"><span class="eyebrow gold">A BETTER FLOOR STARTS HERE</span><h1>{e(title)}</h1><p>In a finished site, this form would send your request to the owner. Here it previews the flow without collecting a lead.</p></div></div>{form_section("booking", "Tell us a little about your space.")}'
 if slug=='thank-you':return f'<div class="page-hero"><div class="wrap"><h1>{e(title)}</h1><p>Reserved for a verified CRM response in the production site.</p></div></div>{lower}'
 return f'<div class="page-hero"><div class="wrap"><span class="eyebrow gold">FLOORS TODAY · DESIGN PREVIEW</span><h1>{e(title)}</h1><p>{e(desc)}</p></div></div>{lower}'+('' if slug in ['privacy','text-messaging-terms'] else final())

def ad_page(slug):
 direct=slug.endswith('direct-mail')
 title='A better floor starts right at home.' if direct else 'Your next floor, seen in your own home.'
 return hero(title,'A local flooring visit starts with your rooms, your light, and a conversation about what works for your home.',True)+trust()+form_section('ad', 'Let’s take a look at your rooms.', True)+gallery()+steps()+form_section('ad-second', 'Want to start with your rooms?', True)+final()

def head(slug):
 title,desc=PAGES[slug];url=link(slug);return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | Floors Today concept preview</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#164b43"><link rel="canonical" href="{url}"><link rel="stylesheet" href="{BASE}assets/style.css"><link rel="icon" type="image/svg+xml" href="{BASE}assets/favicon.svg"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preload" as="image" href="{BASE}assets/interior-one.jpg"><meta property="og:title" content="{e(title)} | Floors Today concept preview"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}assets/interior-one.jpg"><script defer src="{BASE}assets/script.js"></script></head><body class="{'ad' if slug.startswith('offers/') else ''}">'''

def render(slug):
 if slug=='':body=hero()+trust()+form_section('home','Let’s see what your rooms need.')+gallery()+steps()+products()+form_section('home-second','Want to see samples in your space?')+final()
 elif slug.startswith('offers/'):body=ad_page(slug)
 else:body=generic(slug)
 return head(slug)+header(slug.startswith('offers/'))+'<main id="main">'+body+'</main>'+footer()+'</body></html>'

for slug in PAGES:
 path=ROOT / slug / 'index.html' if slug else ROOT / 'index.html'
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(render(slug),encoding='utf-8')
(ROOT/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf-8')
# Sitemap for route inventory in preview; the preview itself is intentionally blocked from indexing.
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="utf-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{link(slug)}</loc></url>' for slug in PAGES)+'</urlset>',encoding='utf-8')
print('Generated',len(PAGES),'pages')
