"""Build the portfolio pages from the editable profile and templates."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist"
SRC = ROOT / "src"
profile = json.loads((SRC / "profile.json").read_text())
projects = profile["projects"]
chat = (SRC / "chat.html").read_text()
links = {"Home": "index.html", "Projects": "projects.html", "Case studies": "case-studies.html", "About": "about.html", "Contact": "contact.html"}
brand = '<i data-i="orbit"></i>Hemanth<b>.</b>'

def page(filename, section, title, description, body, slug=""):
    base = "../" if "/" in filename else ""
    nav = "".join(f'<a href="{base}{url}" '+ ('class="active" aria-current="page"' if k == section else "") + f'>{k}</a>' for k, url in links.items())
    dialog = '<dialog aria-labelledby="contactTitle"><button class="x" aria-label="Close dialog">×</button><div id="details"></div></dialog>' if section == "Contact" else ""
    scripts = ["site.js","knowledge.js","orbit.js"] + (["contact.js"] if dialog else [])
    script_tags = "".join(f'<script defer src="{base}{f}"></script>' for f in scripts)
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#efeffa"><meta name="description" content="{escape(description,quote=True)}"><title>{escape(title)} · V Hemanth</title><link rel="stylesheet" href="{base}style.css">{script_tags}</head>
<body data-base="{base}" data-project="{slug}"><a class="skip" href="#content">Skip to content</a><header><a class="brand" href="{base}index.html" aria-label="Hemanth home">{brand}</a><nav id="mainnav" aria-label="Primary">{nav}</nav><button class="menu" aria-expanded="false" aria-controls="mainnav" aria-label="Toggle navigation">☰</button></header><main id="content">{body}</main><footer><a class="brand" href="{base}index.html">Hemanth<b>.</b></a><span>Palakkad, Kerala · India</span><a href="mailto:hemanthmannattil@gmail.com">Email Hemanth</a></footer>{chat}{dialog}</body></html>'''
    dest=OUT/filename
    dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(html)

def art(p,base=""):
    if p.get("pic"):
        return f'<div class="art"><img src="{base}art/{p["pic"]}.webp" alt="{escape(p["n"])} concept illustration" loading="lazy"></div>'
    return f'<div class="art abstract {p["slug"]}"><i data-i="{p["i"]}"></i></div>'

def card(p):
    return f'<a class="card" href="projects/{p["slug"]}.html">{art(p)}<div class="cardbody"><p class="cat">{p["c"]}</p><h3>{p["n"]}</h3><p>{p["d"]}</p></div></a>'

def title(k,h,d):
    return f'<section class="pagehead"><div><p class="eyebrow">{k}</p><h1>{h}<b>.</b></h1><p class="lede">{d}</p></div></section>'

hero=(SRC/"hero.html").read_text()
home=hero+'<section class="sec"><div class="sechead"><div><p class="eyebrow">PROJECT INDEX</p><h2>Selected projects<b>.</b></h2></div><a class="btn" href="projects.html">View all 7 projects <i data-i="grid"></i></a></div><div class="cards">'+''.join(card(p) for p in projects[:3])+'</div></section>'
page('index.html','Home','Engineering at the edge','V Hemanth’s portfolio of intelligent hardware, embedded sensing and robotics.',home)
index=title('PROJECT INDEX','Engineering projects','Seven investigations in reliable silicon, embedded sensing, autonomous systems and health technology.')+'<section class="sec collection" aria-label="All projects"><div class="cards">'+''.join(card(p) for p in projects)+'</div></section>'
page('projects.html','Projects','Projects','Explore all seven engineering projects by V Hemanth.',index)

bio=title('ABOUT ME','V Hemanth','Electronics and Communication Engineering undergraduate in Palakkad, Kerala.')
facts=''.join(f'<article class="fact"><h3>{n}</h3><p>{d}</p></article>' for n,d in profile["facts"])
bio+='<section class="sec about"><div><h2>From logic gates to living systems<b>.</b></h2><p>My work begins with a hardware question. How can a chip detect its own faults? What can two sensors tell us about a breath? I explore those questions through RTL design, FPGA prototypes and embedded intelligence.</p><div class="actions"><a class="btn black" href="Hemanth-Resume.pdf" download><i data-i="file"></i>Download résumé</a><a class="btn" href="https://www.linkedin.com/in/hemanthv2004/" target="_blank" rel="noopener">LinkedIn</a></div></div><div>'+facts+'</div></section>'
page('about.html','About','About','Hemanth’s background, education, engineering tools, leadership and résumé.',bio)
contact=title('CONTACT','Let’s build something','Choose the enquiry that fits. Tell me what you’re working on and where I can help.')+'<section class="sec"><div class="cards" id="forms"></div><p class="direct">Prefer email? <a href="mailto:hemanthmannattil@gmail.com">hemanthmannattil@gmail.com</a></p></section>'
page('contact.html','Contact','Contact','General, project and startup enquiries for V Hemanth.',contact)
for i,p in enumerate(projects):
    tags=''.join(f'<span class="tag">{t}</span>' for t in p["tech"].split(', '))
    steps=''.join(f'<li>{step}</li>' for step in p["flow"])
    next_project=projects[(i+1)%len(projects)]
    body=f'''<section class="casehead"><div class="casewrap"><div><a class="crumb" href="../projects.html">Projects</a><p class="eyebrow">{p["c"]}</p><h1>{p["n"]}<b>.</b></h1><p class="lede">{p["d"]}</p></div>{art(p,"../")}</div></section>
<section class="sec casestudy"><div class="story"><p class="eyebrow">ENGINEERING QUESTION</p><h2>{p["question"]}</h2><p>{p["problem"]}</p><h3>Inside the design</h3><p>{p["approach"]}</p><p>{p["detail"]}</p><ol class="flow">{steps}</ol><h3>Progress and outcomes</h3><p>{p["status"]}</p></div><aside class="caseinfo"><h3>Tools &amp; technologies</h3><div>{tags}</div><hr><h3>Explore this project</h3><button class="btn askproject"><i data-i="spark"></i>Discuss with Orbit</button></aside></section><section class="sec next"><a class="btn" href="../projects.html">All projects</a><a href="{next_project["slug"]}.html">Next project · <strong>{next_project["n"]}</strong></a></section>'''
    page('projects/'+p["slug"]+'.html','Projects',p["n"],p["d"],body,p["slug"])
(OUT/"knowledge.js").write_text('const portfolio = '+json.dumps(profile,ensure_ascii=False,indent=2)+';\n')

# The entry manifest sets the collection order for case studies and blog posts.
entries = json.loads((SRC / "writing/entries.json").read_text())
collection = title("ENGINEERING JOURNAL", "Case studies &amp; blogs",
                   "Technical reviews and field notes on the hardware behind edge intelligence.")
cards = []
for entry in entries:
    slug = entry["slug"]
    name, kind, summary, image, alt = (escape(entry[key], quote=True) for key in
                                       ("title", "type", "summary", "image", "image_alt"))
    route = f"writing/{slug}.html"
    cards.append(f'<a class="writing-feature" href="{route}"><img src="art/{image}" alt="{alt}"><div><p class="cat">{kind}</p><h2>{name}</h2><p>{summary}</p><span class="btn">Read {kind.lower()}</span></div></a>')
    article = (SRC / "writing" / f"{slug}.html").read_text()
    import re
    headings = re.findall(r'<h2 id="([\w-]+)">([^<]+)</h2>', article)
    contents = ''.join(f'<a href="#{anchor}">{heading}</a>' for anchor, heading in headings)
    sidebar = f'<aside aria-label="Table of contents"><p class="eyebrow">ON THIS PAGE</p>{contents}</aside>' if contents else ''
    body = f'''<section class="casehead"><div class="casewrap"><div><a class="crumb" href="../case-studies.html">Case studies &amp; blogs</a><p class="eyebrow">{kind} · V Hemanth</p><h1>{name}</h1><p class="lede">{summary}</p></div><div class="art"><img src="../art/{image}" alt="{alt}"></div></div></section><section class="sec reading">{sidebar}<article>{article}</article></section>'''
    if 'class="array-demo"' in article:
        body += '<script defer src="../array-demo.js"></script>'
    page(route, "Case studies", entry["title"], entry["summary"], body)
page("case-studies.html", "Case studies", "Case studies & blogs",
     "Engineering case studies and blog posts by V Hemanth.",
     collection + '<section class="sec collection" aria-label="Articles">' + ''.join(cards) + '</section>')
