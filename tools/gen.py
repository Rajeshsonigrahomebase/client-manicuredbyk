import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WA="https://wa.me/447933495281?text=Hi%20Khushboo%2C%20I%27d%20like%20to%20book%20an%20appointment%20at%20Manicured%20by%20K."
IG="https://www.instagram.com/manicuredbyk/"
HOURS="Tuesday to Friday 5pm to 9pm, Saturday 9am to 4pm"
NAV=[("index.html","Home"),("services.html","Services"),("gallery.html","Gallery"),("prices.html","Prices"),("about.html","About"),("faqs.html","FAQs"),("contact.html","Contact")]
SERV=[("Gel polish","Long-lasting, glossy colour on your natural nails."),
("Builder gel","Added strength and length, shaped to suit you."),
("Infills and maintenance","Keep your set looking fresh between full appointments."),
("Removal","Gentle removal of gel polish or builds."),
("Nail art","Simple designs and finishes added to any set.")]
SPH={"Gel polish":"boudoir-red","Builder gel":"festive-gingerbread","Infills and maintenance":"sheer-nude-pearl","Nail art":"floral-blush"}
DET={"Gel polish":("45 minutes","30"),"Builder gel":("2 hours","45"),"Infills and maintenance":("1 hour 30 minutes","35"),"Removal":("30 minutes","10"),"Nail art":("Varies","5")}

def page(fn,title,desc,body):
    cur=' aria-current="page"'
    links="".join(f'<li><a href="{h}"{cur if h==fn else ""}>{t}</a></li>' for h,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#DDD4C3">
<title>{title} | Manicured by K</title>
<meta name="description" content="{desc}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500&family=Jost:wght@400&family=Montserrat:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
<script src="js/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<a class="brand" href="index.html"><img src="assets/logo.jpg" alt="Manicured by K" width="126" height="44"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav"><span class="label">Menu</span><span class="bars" aria-hidden="true"></span></button>
<nav id="nav" aria-label="Main"><ul>{links}<li class="nav-book"><a class="btn" href="contact.html">Book now</a></li></ul></nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<p>Syston, Leicester</p>
<p><a href="{IG}">Instagram</a> · <a href="privacy.html">Privacy notice</a> · <a href="cookies.html">Cookie notice</a></p>
<p>&copy; Manicured by K</p>
</footer>
<div class="book-bar"><a class="btn" href="{WA}">Book now on WhatsApp</a></div>
</body>
</html>
'''

PHOTOS={
"gift-wreath-red":("gift-wreath-red.webp",1000,1366,"Short nails in deep red glitter gel with festive gift and wreath nail art on a soft pink base"),
"pearl-shimmer":("pearl-shimmer.webp",1000,1395,"Short square nails in a pearly rose shimmer gel with a single crystal accent"),
"floral-blush":("floral-blush.webp",1000,1398,"Glossy sheer pink gel nails with a deep pink floral design on two accent nails"),
"sheer-nude-pearl":("sheer-nude-pearl.webp",1000,1351,"Short nails in a sheer nude gel with a soft pearl sheen"),
"festive-gingerbread":("festive-gingerbread.webp",1000,1414,"Long almond nails with hand-painted festive designs: gingerbread person, reindeer, wreath and red bow"),
"emerald-glitter":("emerald-glitter.webp",1000,1387,"Oval nails in emerald green glitter gel with a high-gloss finish"),
"boudoir-red":("boudoir-red.webp",1000,1571,"Short nails in a glossy deep autumnal red gel polish"),
"khushboo":("khushboo.webp",900,1125,"Khushboo, owner of Manicured by K"),
"milky-pink":("milky-pink.webp",1000,1414,"Short nails in a glossy sheer milky pink gel with a pink floral accent"),
}
def img(key,eager=False):
    f,w,h,alt=PHOTOS[key]
    return f'<img src="assets/images/{f}" alt="{alt}" width="{w}" height="{h}" '+('fetchpriority="high"' if eager else 'loading="lazy" decoding="async"')+'>'

def media(label,ratio="4-5",px=None,sandy=False,mask=False,extra="",photo=None):
    cls=f"media r{ratio}"+(" mask" if mask else "")+(" "+extra if extra else "")
    attr=f' data-parallax="{px}"' if px else ""
    s=" sandy" if sandy else ""
    inner=img(photo) if photo else f'<div class="ph{s}" role="img" aria-label="Photo to come"><span>[PHOTO: {label}]</span></div>'
    return f'<div class="{cls}"{attr}><div class="px">{inner}</div></div>'
def sec(inner,cls="",extra=""):
    return f'<section class="sec {cls}"{extra}><div class="wrap">{inner}</div></section>'
def head(eyebrow,h,sub=""):
    return f'<section class="page-head wrap"><p class="eyebrow">{eyebrow}</p><h1>{h}</h1>{f"<p class=lead>{sub}</p>" if sub else ""}</section>'
def cta(h="Book your appointment."):
    return f'''<section class="sec dark" data-dark><div class="wrap"><p class="eyebrow rv">By appointment · Syston, Leicester</p>
<h2 class="big rv">{h}</h2>
<p class="lead rv">Message on WhatsApp for the quickest reply. Booking hours: {HOURS}.</p>
<div class="actions rv"><a class="btn btn-light btn-lg" href="{WA}">WhatsApp</a><a class="btn btn-line btn-lg" href="tel:+447933495281">Call</a><a class="btn btn-line btn-lg" href="{IG}">Instagram</a></div></div></section>'''


# ---------- THE ART OF THE MANICURE (signature section) ----------
# Drop real files into assets/images/ and re-run: art-natural.webp, art-painted.webp, art-brush.png
def _asset(fn): return os.path.exists(f"{ROOT}/assets/images/{fn}")
def _layer(label,fn,cls=""):
    if _asset(fn): return f'<img src="assets/images/{fn}" alt="" width="800" height="1000" loading="lazy">'
    return f'<div class="ph{cls}"><span>[PHOTO: {label}]</span></div>'
SW=[("#D9BFA9","Sample shade 1"),("#B98A7B","Sample shade 2"),("#7A5547","Sample shade 3"),("#2B2523","Sample shade 4")]
swatches="".join(f'<button class="swatch" style="--c:{c}" data-colour="{c}" data-name="{n}" aria-pressed="{"true" if i==0 else "false"}" aria-label="{n}"></button>' for i,(c,n) in enumerate(SW))
brush='<img class="art-brush" src="assets/images/art-brush.png" alt="" width="400" height="900" loading="lazy">' if _asset("art-brush.png") else ""
ART=f'''<section class="art" id="art" data-art style="--polish:#D9BFA9" aria-labelledby="art-h"><div class="art-stage"><div class="wrap art-inner">
<div class="art-frame" aria-hidden="true">
<div class="art-layer art-base">{_layer("natural nails, close-up","art-natural.webp")}</div>
<div class="art-layer art-paint">{_layer("finished polish, same framing","art-painted.webp"," sandy")}<span class="tint"></span><span class="gloss"></span></div>
{brush}
</div>
<div class="art-copy"><p class="eyebrow">Manicured by K</p><h2 id="art-h">The Art of the Manicure</h2>
<ol class="art-steps"><li><p class="num">01</p><h3>Begin with a clean, natural nail.</h3><p>Every set starts with careful preparation.</p></li>
<li><p class="num">02</p><h3>Colour, applied by hand.</h3><p>Each layer is applied slowly and evenly.</p></li>
<li><p class="num">03</p><h3>Finished with a glossy shine.</h3><p>Long-lasting colour with a smooth, polished finish.</p></li></ol>
<div class="art-bar" aria-hidden="true"><i></i></div>
<div class="swatches"><p class="eyebrow" style="margin:0">Try a shade</p><div class="swatch-row" role="group" aria-label="Sample shades">{swatches}</div><p class="swatch-name" aria-live="polite">Sample shade 1 [SHADE NAMES TO BE CONFIRMED]</p></div>
</div></div></div></section>'''

pages={}

# ---------- HOME ----------
steps=""; layers=""
for i,(n,d) in enumerate(SERV[:3]):
    steps+=f'''<article class="step" data-i="{i}"><p class="num">0{i+1}</p>{media(n,"4-5",mask=True,photo=SPH.get(n))}<h3>{n}</h3><p>{d}</p><p class="meta">{DET[n][0]} · from £{DET[n][1]}</p><a class="step-link" href="contact.html?service={n.replace(" ","+")}">Book this</a></article>'''
    layers+=f'<div class="layer" data-i="{i}">{media(n,"4-5",extra="fill",photo=SPH.get(n))}</div>'
rows="".join(f'<li><strong>{n}</strong><span>from £{DET[n][1]}</span><p class="meta">{DET[n][0]}</p></li>' for n,_ in SERV[:4])
RAIL=["gift-wreath-red","pearl-shimmer","floral-blush","emerald-glitter","milky-pink"]
tiles="".join(f'<div>{media(k,"4-5",px=0.06,photo=k)}</div>' for k in RAIL)

pages["index.html"]=("Builder gel and gel polish nails in Syston, Leicester","Home-based nail studio in Syston, Leicester specialising in builder gel and gel polish. Book on WhatsApp.",f'''
<section class="hero" data-theme="greige">
<div class="hero-copy" data-hero-copy>
<p class="eyebrow">Builder gel &amp; gel polish · Syston, Leicester</p>
<h1><span class="ln"><span>Considered nails,</span></span><span class="ln"><span>beautifully finished.</span></span></h1>
<p class="lead">A private home studio for builder gel and gel polish. Simple to book, a pleasure to visit.</p>
<a class="btn btn-lg" href="{WA}">Book now</a>
</div>
<a class="scroll-cue" href="#intro" aria-label="Scroll to content"><span></span></a>
</section>

{sec('<p class="eyebrow rv">Manicured by K</p><p class="statement rv">Builder gel and gel polish, finished with care in a private home studio in Syston, Leicester.</p>','',' id="intro"')}

{ART}

{sec(f'<div class="rv" style="margin-bottom:clamp(2rem,6vw,4rem)"><p class="eyebrow">The treatments</p><h2 class="rv">Made to suit your hands.</h2></div><div class="story"><div class="story-media" aria-hidden="true">{layers}</div><div class="story-steps">{steps}</div></div><p class="rv"><a class="btn btn-line on-light" href="services.html">All services</a></p>','alt')}

<section class="sec dark" data-dark><div class="wrap"><p class="eyebrow rv">Craftsmanship</p><h2 class="rv">Detail, from first file to final shine.</h2>
<div class="craft rv-stagger"><div><p class="num">01</p><h3>Prepared</h3><p>Clean tools and a fresh file for every client.</p></div><div><p class="num">02</p><h3>Shaped</h3><p>Every set is shaped to suit you.</p></div><div><p class="num">03</p><h3>Finished</h3><p>Glossy, long-lasting colour.</p></div></div></div></section>

{sec(f'<div class="rv" style="margin-bottom:2.5rem"><p class="eyebrow">The gallery</p><h2 class="rv">Recent sets.</h2></div><div class="rail rv-stagger">{tiles}</div><p class="rv"><a class="btn btn-line on-light" href="gallery.html">View the gallery</a></p>')}

{sec(f'<div class="two"><div>{media("Khushboo","4-5",px=0.08,mask=True,photo="khushboo")}</div><div><p class="eyebrow rv">Meet Khushboo</p><h2 class="rv">A personal, unhurried appointment.</h2><p class="rv">I&rsquo;m a builder gel and gel polish specialist working from a private home studio in Syston, Leicester. I also work full time as a teacher, so appointments are in the evenings and on Saturdays.</p><p class="rv"><a class="step-link" href="about.html">About Khushboo</a></p></div></div>','alt')}

{sec(f'<div class="two flip"><div><p class="eyebrow rv">The studio</p><h2 class="rv">By appointment, in Syston.</h2><p class="rv">A calm, private home studio. The full address is shared once your booking is confirmed.</p><p class="meta rv">Booking hours: {HOURS}.</p><blockquote class="rv">[TESTIMONIAL]<footer>[CLIENT FIRST NAME, only with written permission]</footer></blockquote></div><div>{media("studio","4-5",px=0.08,mask=True)}</div></div>')}

{sec(f'<p class="eyebrow rv">Prices</p><h2 class="rv">Simple, clear pricing.</h2><ul class="rows rv">{rows}</ul><p class="rv"><a class="btn btn-line on-light" href="prices.html">Full price list</a></p>','alt')}

{cta()}''')

# ---------- SERVICES ----------
cards="".join(f'''<article class="card rv">{media(n,"4-5",photo=SPH.get(n))}<h2 style="font-size:1.9rem">{n}</h2><p>{d}</p><p class="meta">{DET[n][0]} · from £{DET[n][1]}</p><a class="btn" href="contact.html?service={n.replace(" ","+")}">Book this</a></article>''' for n,d in SERV)
pages["services.html"]=("Services","Builder gel, gel polish and more, by appointment in Syston, Leicester.",head("Services","Treatments","All appointments are by appointment only.")+sec(f'<div class="grid3">{cards}</div>')+cta("Ready when you are."))

# ---------- GALLERY ----------
th="".join(f'<div class="rv"><button class="thumb" aria-label="Enlarge photo: {PHOTOS[k][3]}">{media(k,"4-5",photo=k)}</button></div>' for k in PHOTOS if k != "khushboo")
pages["gallery.html"]=("Gallery","A selection of builder gel and gel polish nails by Manicured by K.",head("Gallery","Recent sets","Only photos shared with the client&rsquo;s written consent appear here.")+sec(f'<div class="gallery">{th}</div><p class="rv" style="margin-top:2.5rem"><a class="btn btn-line on-light" href="{IG}">See more on Instagram</a></p>')+'<dialog id="lightbox" aria-label="Enlarged photo"><button class="close" aria-label="Close">Close</button><div id="lb-content"></div></dialog>'+cta("Love a set?"))

# ---------- PRICES ----------
trs="".join(f"<tr><td>{n}</td><td>{DET[n][0]}</td><td>from £{DET[n][1]}</td></tr>" for n,_ in SERV)
pages["prices.html"]=("Prices","Price list for builder gel and gel polish.",head("Prices","Price list")+sec(f'<div class="table-wrap rv"><table><caption class="sr">Price list</caption><thead><tr><th scope="col">Service</th><th scope="col">Duration</th><th scope="col">Price</th></tr></thead><tbody>{trs}</tbody></table></div><h2 class="rv" style="margin-top:4rem;font-size:clamp(1.8rem,4vw,2.6rem)">Deposit and cancellation</h2><p class="rv">A £10 deposit secures your appointment and is taken off the final price. Please give at least 24 hours&rsquo; notice to move or cancel, otherwise the deposit is not refundable.</p>')+cta())

# ---------- ABOUT ----------
pages["about.html"]=("About","About Khushboo and Manicured by K, a builder gel and gel polish home studio in Syston, Leicester.",head("About","Hello, I&rsquo;m Khushboo")+sec(f'''<div class="two"><div>{media("portrait","4-5",px=0.08,mask=True,photo="khushboo")}</div><div><p class="rv">I&rsquo;m a builder gel and gel polish specialist working from a private home studio in Syston, Leicester. I also work full time as a teacher, so appointments are in the evenings and on Saturdays.</p>
<h3 class="rv">Training</h3><p class="rv">[TRAINING AND QUALIFICATIONS]</p><h3 class="rv">Hygiene</h3><p class="rv">Clean tools and surfaces for every client and a fresh file for each appointment.</p>
<h3 class="rv">The studio</h3><p class="rv">I work by appointment from a home studio in Syston, Leicester. The full address is shared once your booking is confirmed.</p></div></div>''')+cta("Come and visit."))

# ---------- FAQS ----------
faq=[("How long does an appointment take?","It depends on the service. See the prices page for typical durations."),("How do I book?","Message me on WhatsApp, call, or send the enquiry form on the contact page."),("What if I need to cancel?","Please give at least 24 hours&rsquo; notice. See the prices page for the deposit policy."),("How do I look after my gel nails?","See the aftercare guidance below.")]
pages["faqs.html"]=("FAQs and aftercare","Answers to common questions and aftercare for builder gel and gel polish.",head("FAQs","Questions &amp; aftercare")+sec('<div class="rv">'+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)+'</div><h2 class="rv" style="margin-top:4rem;font-size:clamp(1.8rem,4vw,2.6rem)">Aftercare</h2><div class="rv"><details open><summary>Gel polish</summary><p>Avoid using your nails as tools, wear gloves for cleaning, and moisturise your hands and cuticles daily. Do not peel or pick off polish; book a removal instead.</p></details><details><summary>Builder gel</summary><p>Use cuticle oil daily and avoid prying or picking. Book an infill every few weeks, and have builds removed professionally rather than at home.</p></details></div>')+cta("Still have a question?"))

# ---------- CONTACT ----------
opts="".join(f"<option>{n}</option>" for n,_ in SERV)
pages["contact.html"]=("Contact and booking","Book or enquire by WhatsApp, phone, Instagram or form.",head("Contact","Book your appointment","Syston, Leicester. By appointment only.")+sec(f'''<div class="actions rv"><a class="btn btn-lg" href="{WA}">WhatsApp</a><a class="btn btn-lg" href="tel:+447933495281">Call 07933 495281</a><a class="btn btn-lg" href="{IG}">Instagram</a></div>
<p class="rv" style="margin-top:1.5rem">Booking hours: {HOURS}. I usually reply within 24 hours.</p>''')+sec(f'''<h2 class="rv">Send an enquiry</h2>
<form class="rv" action="[FORM-SERVICE-URL]" method="post">
<label for="name">Name</label><input id="name" name="name" required autocomplete="name">
<label for="contact">Phone or email</label><input id="contact" name="contact" required autocomplete="email">
<label for="service">Service</label><select id="service" name="service"><option value="">Choose a service</option>{opts}</select>
<label for="times">Preferred days and times</label><input id="times" name="times">
<label for="message">Message</label><textarea id="message" name="message" rows="5"></textarea>
<label class="check"><input type="checkbox" name="consent" required><span>I agree to my details being used to reply to this enquiry, as set out in the <a href="privacy.html">privacy notice</a>.</span></label>
<button class="btn btn-lg" type="submit">Send enquiry</button></form>''','alt'))

pages["privacy.html"]=("Privacy notice","Privacy notice for Manicured by K.",head("Legal","Privacy notice")+sec('<p><strong>[PLACEHOLDER: to be checked by a professional before launch.]</strong></p><p>[WHAT DATA IS COLLECTED (enquiry form, WhatsApp, phone), WHY, HOW LONG IT IS KEPT, AND HOW TO REQUEST ACCESS OR DELETION]</p><p>Contact: hello@example.com</p>'))
pages["cookies.html"]=("Cookie notice","Cookie notice for Manicured by K.",head("Legal","Cookie notice")+sec('<p><strong>[PLACEHOLDER: to be checked by a professional before launch.]</strong></p><p>This site does not use tracking or advertising cookies. [CONFIRM ONCE FINAL SERVICES, SUCH AS FONTS AND THE FORM PROVIDER, ARE CHOSEN]</p>'))

for fn,(t,d,b) in pages.items():
    open(f"{ROOT}/{fn}","w").write(page(fn,t,d,b))
