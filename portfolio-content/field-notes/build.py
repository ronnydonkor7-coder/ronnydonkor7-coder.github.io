"""Build the portfolio from the currently exported production Worker.

python build.py <baseline-worker.mjs> <output-directory>
The output includes the deployable module, a manifest delta, and a static review tree.
"""
import argparse
import base64
import hashlib
import json
import re
import shutil
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

import content as c

HERE = Path(__file__).resolve().parent
ORIGIN = "https://ronnydonkor.com"
LAB_SHOT = "/assets/evidence/wazuh-overview-2026-11.png"
PORTRAIT = "/assets/images/ronny-navy-suit.jpeg"
WINDOW = "/assets/images/window-reference.330b6e61a4b3.webp"
WINDOW_SMALL = "/assets/images/window-reference-mobile.f0989b988331.webp"
GOLDEN_FRAME = "/assets/images/golden-chyld-crosscuts.334fbab5c5e8.jpg"
GOLDEN_PHOTO = "/assets/images/golden-chyld-campaign.bd015a86b753.jpg"
STONE = "/assets/images/avercairn-stone.05.webp"
ICONS = ["/assets/images/credentials/ccna-official.v1.png", "/assets/images/security-plus.8368c436c5cc.png", "/assets/images/credentials/cssc-white-belt.v1.webp"]
ASSETS = {}


def esc(value):
    return escape(str(value), quote=True)


def link(label, href, style="text-link", extra=""):
    return f'<a class="{style}" href="{esc(href)}"{extra}>{esc(label)}</a>'


def actions(items, first_button=False):
    return '<div class="button-row">' + ''.join(link(label, url, "button-rd" if i == 0 and first_button else "text-link") for i,(label,url) in enumerate(items)) + '</div>'


def eyebrow(value):
    return f'<p class="eyebrow">{esc(value)}</p>'


def section_copy(entries):
    return ''.join(f'<section class="prose-section"><h2>{esc(title)}</h2><p>{esc(body)}</p></section>' for title,body in entries)


def page_header(path):
    sub = {"/story": ["/making-of"], "/experience": ["/certifications"], "/future": ["/avercairn"]}
    items = [("Projects","/projects"),("My story","/story"),("Experience","/experience"),("Now","/future"),("Get in touch","/contact")]
    nav = []
    for label,url in items:
        attr = ' aria-current="page"' if url == path else ''
        if not attr and (path in sub.get(url,[]) or (url == "/projects" and path.startswith("/projects/"))):
            attr = ' data-section="true"'
        nav.append(link(label,url,"contact-nav" if url=="/contact" else "nav-item",attr))
    return ('<a class="skip-rd" href="#main">Skip to content</a><header class="rd-header"><div class="wrap rd-bar">'
            '<a class="brand-rd" href="/"><span class="prompt-mark" aria-hidden="true">&gt;_</span>Ronny Donkor</a>'
            '<button type="button" class="menu-button" aria-expanded="false" aria-controls="rd-navigation">Menu <span aria-hidden="true">+</span></button>'
            '<nav class="rd-links" id="rd-navigation" aria-label="Main navigation">'+''.join(nav)+'</nav></div></header>')


def footer():
    return ('<footer class="rd-footer"><div class="wrap foot-row"><a class="foot-sign" href="/">Ronny Donkor / Still Becoming</a>'
            '<nav class="footer-links" aria-label="Footer navigation">'+''.join(link(label,href,"foot-a") for label,href in [
                ("The Making Of","/making-of"),("Certifications","/certifications"),("LinkedIn",c.LINKEDIN),("GitHub",c.GITHUB),("Email",c.MAIL)])+'</nav></div></footer>')


def document(path,title,desc,body,share=WINDOW):
    name = "Hello World — Still Becoming | Ronny Donkor" if path == "/" else title+" | Ronny Donkor"
    return (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{esc(name)}</title><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#101618">'
            f'<link rel="canonical" href="{ORIGIN}{path}"><meta property="og:url" content="{ORIGIN}{path}"><meta property="og:type" content="website">'
            f'<meta property="og:title" content="{esc(name)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{ORIGIN}{esc(share)}">'
            f'<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/icons/favicon.6e87fad112cf.svg" type="image/svg+xml">'
            f'<link rel="preload" href="{ASSETS["instrument-normal.woff2"]}" as="font" type="font/woff2" crossorigin>'
            f'<link rel="stylesheet" href="{ASSETS["site.css"]}"><script defer src="{ASSETS["site.js"]}"></script></head>'
            f'<body>{page_header(path)}<main id="main">{body}</main>{footer()}</body></html>\n')


def page_head(section,title,intro,parent=("Home","/"),buttons=(),stamp=None):
    trail=f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{esc(parent[1])}">{esc(parent[0])}</a><span aria-hidden="true">/</span><span>{esc(section)}</span></nav>'
    meta=f'<p class="date">{esc(stamp)}</p>' if stamp else ''
    return (f'<header class="page-head"><div class="wrap">{trail}<h1>{esc(title)}</h1><p class="lead">{esc(intro)}</p>'
            + (actions(buttons,True) if buttons else '') + meta+'</div></header>')


def cross(title,items):
    return '<div class="crosslink"><div class="wrap">'+eyebrow(title)+''.join(link(*x) for x in items)+'</div></div>'


def receipt():
    return ('<div class="receipt-wrap"><div class="receipt"><div class="receipt-top"><span>SENTINEL-X / SOC-001</span><time datetime="2026-11-17">17 NOV 2026</time></div>'
            '<p class="receipt-main">Permission denied.</p><dl>'
            '<div><dt>Linux audit</dt><dd>EACCES</dd></div><div><dt>Wazuh rule</dt><dd>110201</dd></div>'
            '<div><dt>Exact event-ID matches</dt><dd>1</dd></div></dl></div></div>')


def work_cards():
    lab=c.CASES["lab"]
    panels=[]
    for key,asset,style,width,height,alt in [
        ("rarest",ASSETS["rarest-campaign.webp"],"rarest",920,658,"Four models wearing different RAREST tracksuit colorways"),
        ("golden",GOLDEN_FRAME,"golden",1280,720,"A cobalt Golden Chyld jersey in a frame from the campaign edit")]:
        case=c.CASES[key]
        panels.append(f'<article class="tile"><a class="image-link" href="{case["route"]}" aria-label="Read the {esc(case["name"])} case study">'
                      f'<img class="media-art {style}" src="{asset}" alt="{esc(alt)}" width="{width}" height="{height}" loading="lazy"></a>'
                      f'<div class="tile-copy"><p class="case-kind">{esc(case["kind"])}</p><h3 class="project-title">{link(case["name"],case["route"],"title-link")}</h3>'
                      f'<p>{esc(case["summary"])}</p>{link("Read the "+("RAREST" if key=="rarest" else "Golden Chyld")+" case study",case["route"])}</div></article>')
    return (f'<article class="feature-lab"><div class="feature-copy"><p class="case-kind">{esc(lab["kind"])}</p>'
            f'<h3 class="feature-title">{link(lab["name"],lab["route"],"title-link")}</h3><p>{esc(lab["summary"])}</p>'
            f'{link("Read the lab case study",lab["route"])}</div>{receipt()}</article><div class="tile-grid">'+''.join(panels)+'</div>')


def contact_band():
    return ('<section class="block contact-band"><div class="wrap dual"><div>'+eyebrow("Contact")+'<h2 class="contact-title">Say hello.</h2></div><div>'
            f'<p>{esc(c.CONTACT["short"])}</p>'+actions(c.CONTACT["links"],True)+'</div></div></section>')


def home():
    h=c.HOME
    return (f'<section class="hero-rd"><picture class="hero-image"><source media="(max-width: 45rem)" srcset="{WINDOW_SMALL}">'
            f'<img src="{WINDOW}" alt="" width="1536" height="1024" fetchpriority="high"></picture><div class="wrap hero-inner">'
            '<p class="terminal-meta"><span>ronny@still-becoming</span> ~ $ whoami<i class="caret" aria-hidden="true"></i></p>'
            '<h1><span>Different Place.</span> <span><em>Same Me.</em></span></h1>'
            f'<p class="hero-intro">{esc(h["intro"])}</p>'+actions([("Inside my security lab","/projects/sentinel-x"),("Read my story","/story")],True)
            +f'<p class="home-caption">{esc(h["caption"])}</p></div></section>'
            '<section class="wrap block" id="projects"><div class="section-lead"><div>'+eyebrow("Selected projects")
            +f'<h2 class="section-title">{esc(h["work_title"])}</h2></div><p class="section-blurb">{esc(h["work"])}</p></div>'
            +work_cards()+'<div class="all-work">'+link("All projects and exercises","/projects")+'</div></section>'
            f'<section class="ruled"><div class="wrap block personal"><img class="portrait" src="{PORTRAIT}" alt="Ronny in a navy suit, taking a mirror portrait" width="864" height="1536" loading="lazy">'
            '<div>'+eyebrow("My story")+f'<h2>{esc(h["story_title"])}</h2><p>{esc(h["story"])}</p>'+link("Read about the restart","/story")+'</div></div></section>'
            '<section class="now-band"><div class="wrap dual block"><div>'+eyebrow("On my desk")+f'<h2 class="section-title">{esc(h["now_title"])}</h2></div>'
            f'<div><p>{esc(h["now"])}</p>'+actions([("Read the Avercairn build note","/avercairn")])+'</div></div></section>'+contact_band())


def figure(src,alt,caption,width,height,style="",target=None):
    img=f'<img class="{style}" src="{esc(src)}" alt="{esc(alt)}" width="{width}" height="{height}" loading="lazy">'
    if target: img=f'<a class="figure-link" href="{esc(target)}" aria-label="{esc("Open full image: "+alt)}">{img}</a>'
    return f'<figure class="media-panel">{img}<figcaption>{esc(caption)}</figcaption></figure>'


def story():
    d=c.STORY
    sidebar=figure(PORTRAIT,"Ronny in a navy suit, taking a mirror portrait","The portrait I kept from The Making Of.",864,1536,"portrait")
    return (page_head(d["title"],d["display"],d["intro"])+'<div class="wrap block case-layout"><div class="prose">'+section_copy(d["sections"])+'</div>'
            '<aside class="sidebar" aria-label="Portrait and related pages">'+sidebar+'<div class="reading-links">'+eyebrow("From here")
            +link("The Making Of","/making-of")+link("Technical experience","/experience")+'</div></aside></div>'+cross("Next chapter",[("The Making Of","/making-of")]))


def entry(kicker,title,body,act=None,subtitle=None):
    sub = f'<p class="stamp">{esc(subtitle)}</p>' if subtitle else ''
    return (f'<article class="note-entry"><p class="tiny-heading">{esc(kicker)}</p><div><h3 class="note-heading">{esc(title)}</h3>'
            f'{sub}<p class="note-body">{esc(body)}</p>'+(link(*act) if act else '')+'</div></article>')


def making():
    d=c.MAKING
    entries=''.join(entry(k,t,b,(l,u)) for k,t,b,l,u in d["entries"])
    return (page_head(d["title"],d["display"],d["intro"],("My story","/story"))+'<div class="wrap block"><h2 class="section-title">Build notes</h2>'
            '<div class="note-list">'+entries+'</div><section class="page-note"><h2 class="note-heading">The first two words.</h2>'
            f'<p>{esc(d["more"])}</p>'+actions([("Try Hello, World!","/hello-world"),("How I put this site online","/case-studies/deployment")])+'</section></div>'
            +cross("Keep reading",[("Explore the projects","/projects")]))


def projects():
    d=c.PROJECTS
    supports=''.join(entry("Local project",t,b,("Read the project",u)) for t,b,u in c.SUPPORT)
    return (page_head(d["title"],d["display"],d["intro"])+'<section class="wrap block"><div class="section-lead"><h2 class="section-title">Selected projects</h2></div>'
            +work_cards()+'</section><section class="ruled"><div class="wrap block">'+eyebrow("More from my desk")
            +'<h2 class="section-title">Smaller projects.</h2><div class="note-list">'+supports+'</div></div></section>'+cross("Behind the projects",[("Technical experience","/experience"),("The Making Of","/making-of")]))


def case_page(key):
    d=c.CASES[key]
    if key=="lab":
        visual=figure(LAB_SHOT,"Wazuh dashboard overview from the home lab","Wazuh overview, November 15. One Pi agent was enrolled when I took this capture.",1768,940,target=LAB_SHOT)
        extra='<div class="reading-links">'+eyebrow("Lab architecture")+link("View the topology diagram",c.LAB_MAP)+'</div>'
    elif key=="rarest":
        visual=figure(ASSETS["rarest-detail.webp"],"Front and back of the burgundy RAREST Piped Flare Set","The burgundy Piped Flare Set as it appears in the catalog. The product link opens the public size selection.",600,600,"product-crop")
        extra=''
    else:
        visual=figure(GOLDEN_PHOTO,"Three models in Golden Chyld jackets from the brand’s campaign","Campaign photography supplied by Golden Chyld Clothing. I built the gallery and edited the campaign for the web.",1280,720)
        extra=''
    rail=(f'<div class="tools"><p class="tiny-heading">My tools</p><p>{esc(" · ".join(d["tools"]))}</p></div><div class="reading-links">'
          +eyebrow("See the work")+''.join(link(label,url) for label,url in d["links"])+ '</div>'+visual+extra)
    others={"lab":("RAREST FASHION","/projects/rarest"),"rarest":("Golden Chyld Clothing","/projects/golden-chyld"),"golden":("The Making Of","/making-of")}
    return (page_head(d["kind"],d["name"],d["intro"],("Projects","/projects"),[d["links"][0]],d["status"])
            +'<div class="wrap block case-layout"><div class="prose">'+section_copy(d["sections"])+'</div><aside class="sidebar" aria-label="Tools and project artifacts">'+rail+'</aside></div>'
            +cross("Keep reading",[others[key],("All projects","/projects")]))


def experience():
    d=c.EXPERIENCE
    roles=''.join(entry(dates,company,body,subtitle=role) for company,role,dates,body in d["roles"])
    return (page_head(d["title"],d["display"],d["intro"])+'<div class="wrap block"><h2 class="section-title">Where I’ve worked</h2><div class="note-list">'+roles
            +'</div><section class="page-note"><h2 class="note-heading">What I practice at home</h2>'+f'<p>{esc(d["practice"])}</p>'
            +actions([("Inside SENTINEL-X","/projects/sentinel-x"),("My certifications","/certifications")])+'</section></div>'+cross("Credentials",[("See the issuer records","/certifications")]))


def credentials():
    d=c.CREDENTIALS
    boxes=[]
    for ix,(name,issuer,date,body,url) in enumerate(d["primary"]):
        boxes.append(f'<article class="credential"><img src="{ICONS[ix]}" alt="" width="90" height="90" loading="lazy"><div><h3 class="note-heading">{esc(name)}</h3>'
                     f'<p class="date">{esc(issuer)} / {esc(date)}</p><p>{esc(body)}</p>{link("Verify "+name,url)}</div></article>')
    more=''.join(f'<li>{link(n,u,"course-link")} <span>({esc(i)})</span></li>' for n,i,u in d["more"])
    return (page_head(d["title"],d["display"],d["intro"],("Experience","/experience"))+'<div class="wrap block"><h2 class="section-title">Core credentials</h2>'
            +''.join(boxes)+'<details class="plain"><summary>Other credentials and coursework</summary><div><ul class="more-creds">'+more+'</ul></div></details>'
            +f'<section class="page-note"><h2 class="note-heading">Walsh University</h2><p>{esc(d["honors"])}</p></section></div>'+cross("In practice",[("See the security lab","/projects/sentinel-x")]))


def future():
    d=c.FUTURE
    parts=section_copy(d["sections"][:1])+actions([("Read the Avercairn build note","/avercairn")])+section_copy(d["sections"][1:])
    return (page_head(d["title"],d["display"],d["intro"],stamp="Updated December 2, 2026")+'<div class="wrap block case-layout"><div class="prose future-copy">'+parts
            +'<details class="plain"><summary>A letter to my future self</summary><div>'+esc(d["letter"])+'</div></details></div><aside class="meta-aside">'+eyebrow("In progress")
            +'<p>SENTINEL-X is still my practice space. The latest notebook entry follows an expected denial into Wazuh.</p>'+link("Open the lab notebook",c.LAB_BOOK)
            +'</aside></div>'+contact_band())


def avercairn():
    d=c.AVERCAIRN
    return (page_head(d["title"],d["display"],d["intro"],("On my desk","/future"),stamp=d["status"]+" / "+d["date"])
            +'<div class="wrap block case-layout"><div class="prose">'+section_copy(d["sections"])+'</div><aside class="sidebar" aria-label="Project identity">'
            +figure(STONE,"Avercairn’s stone A mark","The Avercairn Corp. mark. This build note follows the healthcare software.",620,620)
            +'</aside></div>'+cross("From my desk",[("Back to the future","/future"),("Get in touch","/contact")]))


def contact():
    d=c.CONTACT
    return (page_head(d["title"],d["display"],d["intro"])+'<div class="wrap dual block"><section class="contact-group">'
            +eyebrow("Email")+f'<h2 class="info-title">Write to me</h2><p>{link("ronnydonkor7@gmail.com",c.MAIL,"contact-address")}</p></section>'
            '<section class="contact-group">'+eyebrow("Elsewhere")+'<h2 class="info-title">Follow along</h2>'+f'<p>{esc(d["follow"])}</p>'
            +actions([("LinkedIn",c.LINKEDIN),("GitHub",c.GITHUB)])+'</section></div>'+cross("While you’re here",[("Explore the projects","/projects")]))


def baseline_object(text,name):
    start=text.index('const '+name+'=')+len(name)+7
    return json.JSONDecoder().raw_decode(text,start)


def encode(data,mime,binary):
    return {"type":mime,"binary":binary,"body":base64.b64encode(data).decode() if binary else data.decode()}


def asset(name,data,mime,binary):
    path=Path(name)
    uri=f"/assets/field-notes/{path.stem}.{hashlib.sha256(data).hexdigest()[:12]}{path.suffix}"
    ASSETS[name]=uri
    return uri,encode(data,mime,binary)


def build(source,out):
    original=source.read_text()
    files,_=baseline_object(original,"files")
    routes,_=baseline_object(original,"routes")
    additions={}
    for name,mime in [("instrument-normal.woff2","font/woff2"),("instrument-italic.woff2","font/woff2"),("instrument-OFL.txt","text/plain"),("rarest-detail.webp","image/webp"),("rarest-campaign.webp","image/webp")]:
        url,item=asset(name,(HERE/"assets"/name).read_bytes(),mime,not name.endswith(".txt"))
        additions[url]=item
    css=(HERE/"site.css").read_text()
    for name in ["instrument-normal.woff2","instrument-italic.woff2"]:
        css=css.replace(f'url("{name}")',f'url("{ASSETS[name]}")')
    for name,data,mime in [("site.css",css.encode(),"text/css"),("site.js",(HERE/"site.js").read_bytes(),"application/javascript")]:
        url,item=asset(name,data,mime,False)
        additions[url]=item
    pages={
        "/":("Hello World — Still Becoming",c.HOME["intro"],home(),WINDOW),
        "/story":("My story",c.STORY["intro"],story(),PORTRAIT),
        "/making-of":("The Making Of",c.MAKING["intro"],making(),PORTRAIT),
        "/projects":("Projects",c.PROJECTS["intro"],projects(),WINDOW),
        "/experience":("Technical experience",c.EXPERIENCE["intro"],experience(),WINDOW),
        "/certifications":("Certifications",c.CREDENTIALS["intro"],credentials(),ICONS[0]),
        "/future":("On my desk",c.FUTURE["intro"],future(),WINDOW),
        "/avercairn":("Avercairn",c.AVERCAIRN["intro"],avercairn(),STONE),
        "/contact":("Get in touch",c.CONTACT["intro"],contact(),PORTRAIT),
    }
    for key,share in [("lab",LAB_SHOT),("rarest",ASSETS["rarest-campaign.webp"]),("golden",GOLDEN_PHOTO)]:
        case=c.CASES[key]
        pages[case["route"]]=(case["name"],case["intro"],case_page(key),share)
    for route,(title,desc,body,share) in pages.items():
        filename=routes.setdefault(route,route+".html")
        additions[filename]=encode(document(route,title,desc,body,share).encode(),"text/html",False)
    # The long lab notebook and archived exercises keep their existing deep links and behavior.
    book_path=routes[c.LAB_BOOK]
    book=files[book_path]["body"]
    book,n=re.subn(r'(<a\b[^>]*href=")/projects("[^>]*>)(?:←\s*)?Back to projects(</a>)',r'\1/projects/sentinel-x\2Back to the SENTINEL-X case study\3',book,count=1)
    if n or "Back to the SENTINEL-X case study" in book:
        additions[book_path]=encode(book.encode(),"text/html",False)
    redirects,_=baseline_object(original,"redirects")
    for route in ("/contact","/projects/sentinel-x"):
        redirects[routes[route]]=route
    namespace="http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("",namespace)
    sitemap=ET.Element("{"+namespace+"}urlset")
    for path in sorted(p for p in routes if p!="/404" and p not in redirects):
        url=ET.SubElement(sitemap,"{"+namespace+"}url")
        ET.SubElement(url,"{"+namespace+"}loc").text=ORIGIN+path
    additions["/sitemap.xml"]=encode(ET.tostring(sitemap,encoding="utf-8",xml_declaration=True),"application/xml",False)
    files.update(additions)
    js=original
    for name,obj in [("files",files),("routes",routes),("redirects",redirects)]:
        marker="const "+name+"="
        start=js.index(marker)+len(marker); _,end=json.JSONDecoder().raw_decode(js,start)
        js=js[:start]+json.dumps(obj,separators=(",",":"),ensure_ascii=False)+js[end:]
    out.mkdir(parents=True,exist_ok=True)
    (out/"worker.mjs").write_text(js)
    new_routes={r:routes[r] for r in ("/contact","/projects/sentinel-x")}
    (out/"delta.json").write_text(json.dumps({"files":additions,"routes":new_routes,"redirects":{f:r for r,f in new_routes.items()}},separators=(",",":"),ensure_ascii=False))
    output=out/"static";output.mkdir(exist_ok=True)
    for file,record in files.items():
        dest=output/file.lstrip("/"); dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(base64.b64decode(record["body"]) if record["binary"] else record["body"].encode())
    # Serve clean URLs for a static preview, without modifying the production route map.
    for route,file in routes.items():
        if route=="/" or route in redirects: continue
        dest=output/route.lstrip("/")/"index.html";dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(output/file.lstrip("/"),dest)
    return len(pages),len(additions)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path);parser.add_argument("output",type=Path)
    args=parser.parse_args(); pages,changes=build(args.source,args.output)
    print(f"{pages} portfolio pages built; {changes} changed or new resources.")
