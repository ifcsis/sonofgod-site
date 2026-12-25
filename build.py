#!/usr/bin/env python3
"""Build sonofgod.love as a static site for GitHub Pages.

src/  holds the four pages exported from the old GoDaddy site (home, chart,
survey, glossary). This script adds SEO metadata and a Library link to them,
and generates the Library, the paper briefs, Understanding, sitemap and robots.

Run:  python3 build.py   -> writes site/   (copy site/* to the repo root)
"""
import html, json, os, re, shutil

SITE = "https://sonofgod.love"
OUT = "site"
EMAIL = "steele@sonofgod.love"
ORCID = "https://orcid.org/0009-0004-3600-4115"
UPDATED = "2026-12-02"

PERSON = {
    "@type": "Person", "@id": SITE + "/library#author",
    "name": "S. Harrison Knudson", "honorificSuffix": "J.D.",
    "alternateName": ["Steele Harrison Knudson", "S Harrison Knudson", "Steele H. Knudson",
                      "Steele Knudson", "Harrison Knudson"],
    "givenName": "Steele", "additionalName": "Harrison", "familyName": "Knudson",
    "url": SITE + "/library",
    "sameAs": [ORCID, "https://semperism.org/about.html", "https://ifcsis.org/director.html",
               "https://semperism.substack.com", "https://superelements.com/", "https://peachfire.ink/"],
    "image": [{"@type": "ImageObject", "@id": SITE + "/img/s-harrison-knudson.jpg#image",
            "url": SITE + "/img/s-harrison-knudson.jpg", "contentUrl": SITE + "/img/s-harrison-knudson.jpg",
            "name": "Portrait of S. Harrison Knudson",
            "caption": "S. Harrison Knudson (Steele Harrison Knudson, Steele Knudson)",
            "about": {"@id": SITE + "/library#author"}},
            {"@type": "ImageObject", "@id": "https://semperism.org/img/knudson-with-ronald-reagan.jpg#image",
             "url": "https://semperism.org/img/knudson-with-ronald-reagan.jpg",
             "contentUrl": "https://semperism.org/img/knudson-with-ronald-reagan.jpg",
             "name": "S. Harrison Knudson with President Ronald Reagan",
             "caption": "S. Harrison Knudson (Steele Harrison Knudson, Steele Knudson) with President Ronald Reagan"}],
  "knowsAbout": ["New Testament", "Gospel of Matthew", "Cleansing of the Temple",
                   "Social-scientific criticism", "Church and state", "Christian denominations"],
}

def e(s): return html.escape(s, quote=True)
def ld(obj): return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False)

def meta(title, desc, path, og_type="website", extra=""):
    url = SITE + path
    return (f'<meta name="description" content="{e(desc)}">\n'
            f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="{og_type}">\n'
            f'<meta property="og:site_name" content="Son of God · A Theological Spectrum">\n'
            f'<meta property="og:title" content="{e(title)}">\n'
            f'<meta property="og:description" content="{e(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta name="author" content="S. Harrison Knudson">\n'
            f'<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
            f'<link rel="icon" href="/img/icon-96.png" type="image/png" sizes="96x96">\n'
            f'<link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">\n'
            f'<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n' + extra)


LOGO_MARK = ('<a class="mark" href="/" target="_top"><img src="/img/son-of-god-logo.png" '
             'alt="Son of God" width="157" height="36"></a>')
LOGO_CSS = ('<style>.sitenav a.mark{padding:0;border:0;margin-right:auto}'
            '.sitenav a.mark img{display:block;height:36px;width:auto}'
            '.herologo{display:block;width:min(420px,80%);height:auto;margin:0 0 18px}</style>\n')
def brand(doc):
    doc = doc.replace('<span class="mark">A Theological Spectrum</span>', LOGO_MARK)
    if LOGO_CSS not in doc:
        doc = doc.replace('</head>', LOGO_CSS + '</head>', 1)
    return doc

NAV_ITEMS = [("home", "/", "Home"), ("glossary", "/glossary", "Glossary"),
             ("chart", "/chart", "View the chart"), ("survey", "/survey", "Take the survey"),
             ("library", "/library", "Library")]

def nav(here):
    links = "".join(f'<a href="{h}" data-to="{k}"{" class=\"here\"" if k == here else ""}>{t}</a>'
                    for k, h, t in NAV_ITEMS)
    return f'<nav class="sitenav"><span class="mark">A Theological Spectrum</span>{links}</nav>'

# ---------------------------------------------------------------- papers
PAPERS = [
    dict(
        slug="one-cleansing-or-two",
        title="One Cleansing or Two",
        sub="Why the Scholarship Shifted",
        kind="Research note", status="November 2026",
        description="Why the English Lives of Christ of 1905 counted two cleansings of the temple, why "
                    "most scholars now count one, and why the question is a majority view rather than a "
                    "settled one.",
        keywords=["Cleansing of the Temple", "John 2", "Mark 11", "gospel harmony",
                  "James E. Talmage", "Jesus the Christ"],
        brief=[
            ("The question", [
                "John tells the clearing of the temple at the first Passover of the ministry; Matthew, "
                "Mark and Luke tell it in the last week. The core acts match, and the details and "
                "sayings differ. Every answer, one cleansing or two, is an answer to that table.",
            ]),
            ("Why 1905 counted two", [
                "The books an English-speaking scholar reached for in 1905 — Farrar, Geikie, Edersheim, "
                "Andrews, the Broadus harmony — all counted two. They read the four Gospels as four "
                "chronicles to be fitted into one timeline, so a different placement meant a different "
                "event. The method goes back to Augustine’s <i>Harmony of the Gospels</i>, about AD 400. "
                "James E. Talmage’s <i>Jesus the Christ</i> followed those sources.",
                "The other reading was already present in his day, mostly in German and critical work: "
                "Neander judged a repeat “hardly probable,” and a 1902 survey in <i>Bibliotheca Sacra</i> "
                "set out all three positions as live.",
            ]),
            ("What changed", [
                "No single discovery moved the question. In 1919 Karl Ludwig Schmidt argued that much of "
                "the order of events in Matthew, Mark and Luke is the evangelists’ own arrangement of "
                "stories that had once circulated separately, and form critics in Germany, and later in "
                "Britain and America, built on that argument. Scholars began reading the Gospels as "
                "arranged testimony rather than as chronicles.",
                "Whether John’s order is arranged too is a separate question, and an old one. In the third "
                "century Origen noticed that John puts the clearing first and the others put it last, and "
                "he allowed that an evangelist might set an event at another time for the sake of its "
                "spiritual truth. Once an evangelist could place an event for its meaning, one cleansing "
                "told twice became a live reading, though not a proven one.",
            ]),
            ("Where it stands", [
                "By 2015 Allan Chapple, who himself defends two cleansings, called one late cleansing "
                "the view of “the overwhelming majority.” It is a majority, not a settlement: a standing "
                "group of commentators still holds two, and a minority of one-event scholars places the "
                "single event early, where John has it. “Generally” is the honest word.",
            ]),
            ("Why the texts must decide", [
                "A majority does not settle the question; the texts must. The strongest evidence for an "
                "early event is John’s own setting, an early Passover (John 2:13). The sayings and the "
                "responses differ too: in John the authorities ask for a sign, while in Mark the chief "
                "priests and scribes seek a way to destroy him (Mark 11:18). Those differences are why "
                "careful scholars still count two.",
                "The case for one rests on the acts the accounts share, the disrupted commerce, the "
                "overturned tables and the dove sellers, and on Mark’s sequence, which ties the clearing "
                "to the final visit. In John the early placement brings the death and resurrection into "
                "view from the start: the narrator identifies the temple with Jesus’ body (John 2:19–22). "
                "I read one clearing, in the last week. That is a judgment on the evidence, not a "
                "settlement of it.",
            ]),
        ],
    ),
    dict(
        slug="the-church-binds-the-conscience",
        title="The Church Binds the Conscience, the State Binds the Estate",
        sub="Marriage as Incorporation",
        kind="Draft article", status="November 2026",
        description="Religious communities decide whom they regard as married; the state should decide "
                    "only what people owe one another. A proposal to replace civil marital status with "
                    "registered domestic incorporation.",
        keywords=["marriage", "church and state", "family law", "religious liberty",
                  "domestic incorporation", "Obergefell v. Hodges"],
        brief=[
            ("The wrong fight", [
                "The state has two powers over domestic life. One is the power to enforce obligations: "
                "support, property, the care of children. The other is the power to define what a "
                "relationship means — whether it is a marriage at all. The first is ordinary government. "
                "The second is a question of conscience, and the state answers it every time it licenses "
                "a union or asks on a form whether a person is married.",
                "The American argument over marriage has been an argument over who may enter the "
                "category. This article asks the prior question: why the state maintains the category "
                "at all.",
            ]),
            ("The proposal", [
                "<b>First, a narrow step.</b> A religious ceremony should have no civil effect on its own. "
                "Alabama has already moved this way, replacing marriage licenses with a recorded form in "
                "2019, and much of continental Europe keeps civil registration separate from the rite.",
                "<b>Second, the contribution.</b> Replace marital status with registered domestic "
                "incorporation: people register the household they are actually forming, choose among a "
                "small menu of standard forms, and sit on a floor no agreement can waive — support for "
                "children, recognition of caregiving, full disclosure, and protection against coercion "
                "and abuse.",
            ]),
            ("The hard question", [
                "<i>Obergefell v. Hodges</i> (2015) holds that marriage is a fundamental right. Whether a "
                "state could honor that right while withdrawing civil marriage from everyone is "
                "unanswered by precedent, and the article says so. If the answer is no, the framework "
                "survives in narrower form, with civil marriage kept as one standard form among several.",
            ]),
            ("In a sentence", [
                "The church binds the conscience. The state binds the estate.",
            ]),
        ],
    ),
]


# ---------------------------------------------------------------- images
# Off until the images are revised; set True (and restore img/cleansing/) to republish.
SHOW_CLEANSING_IMAGES = False
CREDIT = "Images directed by S. Harrison Knudson, made with AI image tools."
IMAGES = [
    dict(f="teaching-outer-court.jpg", w=1800, h=768,
         title="Teaching in the outer court",
         cap="Late afternoon. Jesus teaches a seated crowd on the open pavement of the outer court, "
             "with the colonnades running the length of the platform behind them.",
         ref="Luke 19:47"),
    dict(f="sellers-lead-animals-out.jpg", w=1800, h=600,
         title="The sellers lead their animals out",
         cap="Sheep, oxen and caged doves are led out under the portico, while the court beyond "
             "stretches toward the sanctuary. A cord hangs at his side.",
         ref="John 2:14–16"),
    dict(f="take-these-things-hence.jpg", w=1774, h=887,
         title="“Take these things hence”",
         cap="He points the way out; the flocks and herds move off across the court, and a man "
             "carries his doves beside him.",
         ref="John 2:16"),
    dict(f="teaching-beneath-portico.jpg", w=1774, h=887,
         title="Teaching beneath the portico",
         cap="Seated in the shade of the portico, he teaches a family and elders, with the "
             "Passover crowds filling the court behind.",
         ref="Mark 11:17"),
    dict(f="healing-blind-and-lame.jpg", w=1536, h=1024,
         title="The blind and the lame",
         cap="The blind and the lame come to him in the temple and are healed; children shout, "
             "and two leaders look on.",
         ref="Matthew 21:14–15"),
]
def fig(im, cls="fig", lazy=True):
    return (f'<figure class="{cls}"><img src="/img/cleansing/{im["f"]}" alt="{e(im["title"] + ". " + im["cap"])}" '
            f'width="{im["w"]}" height="{im["h"]}"{" loading=\"lazy\"" if lazy else ""}>'
            f'<figcaption><b>{e(im["title"])}</b> {e(im["cap"])} <span class="ref">({e(im["ref"])})</span></figcaption></figure>')

# ---------------------------------------------------------------- shared CSS for new pages
def base_css():
    s = open("src/home.html").read()
    css = s[s.find("<style>") + 7:s.find("</style>")]
    return css + """
.sitenav a{margin-left:0}
.prose{max-width:72ch}
.prose h1{max-width:22ch}
.prose h2{font:400 24px/1.2 Georgia,serif;margin:38px 0 12px}
.prose p{color:var(--soft);font-size:16.5px;margin:0 0 14px}
.prose p b,.prose p i{color:var(--ink)}
.sub{font:400 20px/1.35 Georgia,serif;color:var(--soft);margin:0 0 18px;max-width:46ch}
.tag{display:inline-block;font:500 10px/1 ui-monospace,Menlo,monospace;letter-spacing:.14em;
 text-transform:uppercase;color:var(--verd);margin:0 0 14px}
.cards{display:grid;gap:18px;margin:34px 0 0}
.card{display:block;text-decoration:none;color:inherit;background:var(--surface);
 border:1px solid var(--rule);border-left:3px solid var(--verd);padding:24px 28px}
.card:hover{border-left-color:var(--gold);background:#F7F8F5}
.card h2{font:400 23px/1.2 Georgia,serif;margin:0 0 4px}
.card .s{color:var(--soft);font-style:italic;margin:0 0 10px}
.card p{margin:0;color:var(--soft);font-size:15px;max-width:70ch}
.card .m{display:block;margin-top:12px;font:500 10px/1 ui-monospace,Menlo,monospace;
 letter-spacing:.12em;text-transform:uppercase;color:var(--faint)}
.actions{margin:34px 0 0;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.cite{font:400 13px/1.6 ui-monospace,Menlo,monospace;color:var(--faint);margin-top:30px;
 padding-top:16px;border-top:1px solid var(--rule)}
article.hero{padding:56px 0 10px}
.prose p.eyebrow{font:500 11px/1.5 ui-monospace,Menlo,monospace;letter-spacing:.2em;color:var(--verd);margin:0 0 16px}
.prose p.cite{font:400 12.5px/1.6 ui-monospace,Menlo,monospace;color:var(--faint)}
.prose p.lede{font-size:17.5px}
.prose a,.about a,footer a{color:var(--verd)}
.prose a.mail{color:#F1F4F1}
figure.fig{margin:34px 0 0}
figure.fig img,figure.lead img{display:block;width:100%;height:auto;border:1px solid var(--rule)}
figure.lead{margin:26px 0 8px}
figcaption{font-size:14.5px;line-height:1.55;color:var(--soft);margin:10px 0 0;max-width:72ch}
figcaption b{color:var(--ink);font-weight:600}
figcaption .ref{color:var(--faint)}
.gallery{max-width:1100px}
.credit{font-size:13px;color:var(--faint);margin:30px 0 0}
.note{background:var(--surface);border-left:3px solid var(--gold);padding:16px 22px;margin:28px 0 0;
 color:var(--soft);font-size:15px}
"""

FOOTER = ('<footer>Son of God · sonofgod.love · S. Harrison Knudson, J.D. (Steele Harrison Knudson)<br>'
          f'<a href="/library" style="color:inherit">Library</a> · '
          f'<a href="https://semperism.org" style="color:inherit">Semperism</a> · '
          f'<a href="https://ifcsis.org/director.html" style="color:inherit">IFC-SiS</a> · '
          f'<a href="https://superelements.com/" style="color:inherit">Super Elements</a> · '
          f'<a href="https://peachfire.ink/" style="color:inherit">Peachfire</a> · '
          f'<a href="{ORCID}" style="color:inherit">ORCID</a> · '
          f'<a href="mailto:{EMAIL}" style="color:inherit">{EMAIL}</a></footer>')

def page(path, title, desc, here, body, og_type="website", extra_head=""):
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
{meta(title, desc, path, og_type, extra_head)}<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{nav(here)}
{body}
{FOOTER}
</div>
</body>
</html>
"""
    fn = os.path.join(OUT, (path.strip("/") or "index") + ".html")
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write(brand(doc))

def req_link(p):
    subj = f"Request: {p['title']}"
    return "mailto:%s?subject=%s" % (EMAIL, html.escape(subj.replace(" ", "%20"), quote=True))

# ---------------------------------------------------------------- build
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
if os.path.isdir("img"): shutil.copytree("img", os.path.join(OUT, "img"))
CSS = base_css()

# 1. the four exported pages
OLD = {
    "home": ("/", "Son of God — Christian Traditions: A Theological Spectrum — S. Harrison Knudson",
             "Thirty Christian traditions placed along fourteen theological axes, with a glossary, an "
             "interactive chart and a self-placement survey. By S. Harrison Knudson."),
    "chart": ("/chart", "The Spectrum Chart — Christian Traditions: A Theological Spectrum",
              "Interactive chart of thirty Christian traditions across fourteen theological axes, with "
              "the reasoning behind each placement."),
    "survey": ("/survey", "Where Do You Sit? — A Theological Spectrum Self-Placement",
               "Three short surveys that place your own beliefs among thirty Christian traditions. "
               "Nothing is stored or sent."),
    "glossary": ("/glossary", "Glossary — A Theological Spectrum",
                 "Ninety-five theological terms defined in ordinary language, grouped by the spectrum's "
                 "axes."),
}
for key, (path, title, desc) in OLD.items():
    s = open(f"src/{key}.html").read()
    s = re.sub(r"\s*</body>\s*$", "", s.rstrip())          # drop GoDaddy wrapper's extra </body>
    s = s.rstrip() + "\n"
    s = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", s, count=1, flags=re.S)
    extra = ""
    if key == "home":
        extra = ld({"@context": "https://schema.org", "@graph": [
            {"@type": "Organization", "@id": SITE + "/#org", "name": "Son of God", "url": SITE + "/",
             "logo": {"@type": "ImageObject", "url": SITE + "/img/son-of-god-logo.png", "width": 800, "height": 183},
             "image": SITE + "/img/icon-512.png", "founder": {"@id": PERSON["@id"]}},
            {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Son of God",
             "alternateName": "Christian Traditions: A Theological Spectrum", "author": {"@id": PERSON["@id"]},
             "publisher": {"@id": SITE + "/#org"}},
            {"@type": "Dataset", "name": "Christian Traditions: A Theological Spectrum (version 7)",
             "description": desc, "url": SITE + "/chart", "creator": {"@id": PERSON["@id"]},
             "version": "7", "dateModified": "2026-11"},
            PERSON]}) + "\n"
    s = s.replace("</title>", "</title>\n" + meta(title, desc, path, "website", extra), 1)
    # nav: add Library after Take the survey
    s = re.sub(r'(<a href="/survey" data-to="survey"[^>]*>Take the survey</a>)',
               r'\1<a href="/library" data-to="library" target="_top">Library</a>', s, count=1)
    s = s.replace('survey:   "/survey"\n};', 'survey:   "/survey",\n  library:  "/library"\n};')
    s = s.replace(' target="_top"', "")
    if key == "home":
        s = s.replace('<section class="about">',
            '<section class="about">\n  <h3>The library</h3>\n  <p>Alongside the spectrum, this site '
            'keeps one-page briefs of current theological and church-and-state work by S. Harrison Knudson. '
            '<a href="/library" style="color:var(--verd)">Browse the library</a>.</p>\n</section>\n\n<section class="about">', 1)
    assert 'data-to="library"' in s, key
    if key == "home":
        s = s.replace('<h1>Christian Traditions: A Theological Spectrum</h1>',
                      '<img class="herologo" src="/img/son-of-god-logo.png" alt="Son of God" width="800" height="183">'
                      '<h1>Christian Traditions: A Theological Spectrum</h1>', 1)
    open(os.path.join(OUT, "index.html" if key == "home" else f"{key}.html"), "w").write(brand(s))

# 2. library index
cards = "".join(
    f'<a class="card" href="/papers/{p["slug"]}"><span class="tag">{e(p["kind"])}</span>'
    f'<h2>{e(p["title"])}</h2><p class="s">{e(p["sub"])}</p><p>{e(p["description"])}</p>'
    f'<span class="m">{e(p["status"])} · One-page brief</span></a>' for p in PAPERS)
IMAGES_CARD = ('<a class="card" href="/images"><span class="tag">Images</span><h2>The temple courts</h2><p class="s">The clearing of the temple at its true scale</p><p>Five images of the outer court at Passover: teaching, the sellers leading their animals out, and healing.</p><span class="m">December 2026 · Gallery</span></a>') if SHOW_CLEANSING_IMAGES else ""
lib_body = f"""<header class="hero prose">
  <p class="eyebrow">Library</p>
  <h1>Current work</h1>
  <p class="lede">One-page briefs of theological and church-and-state work in progress by S. Harrison Knudson, J.D. (Steele Harrison Knudson). Full papers are available on request.</p>
</header>
<div class="cards">{cards}<a class="card" href="/papers/temple-mount-in-the-time-of-jesus"><span class="tag">Illustrated study</span><h2>The Temple Mount in the Time of Jesus</h2><p class="s">Herod’s Temple, its courts, crowds and Passover</p><p>The platform, gates, courts and sanctuary from Josephus, the Mishnah and archaeology, with plans, model photographs, size and crowd-capacity comparisons, a Passover lamb count, and the best videos and 3D reconstructions.</p><span class="m">December 2026 · Full illustrated paper</span></a><a class="card" href="/papers/the-women-luke-does-not-mention"><span class="tag">Paper</span><h2>The Women Luke Does Not Mention</h2><p class="s">Who attended the birth of Jesus?</p><p>Luke names no midwife and no helper. The birth scenes of the Hebrew Bible, the Mishnah, Roman medicine and early Christian writing show what is most likely, and how far the evidence goes.</p><span class="m">December 2026 · Full paper</span></a>{IMAGES_CARD}</div>
<section class="about">
  <h3>About the author</h3>
  <div style="display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap">
  <img src="/img/s-harrison-knudson.jpg" alt="S. Harrison Knudson (Steele Harrison Knudson, Steele Knudson)" width="150" style="width:150px;height:auto;border:1px solid var(--rule);flex:none">
  <p style="flex:1;min-width:260px;margin:0">S. Harrison Knudson is an independent scholar and regulatory policy researcher in Arlington, Virginia. He writes on the New Testament, on the relation of church and state, and on constitutional theory. His constitutional work is collected at <a href="https://semperism.org">semperism.org</a>; he is also Director of the <a href="https://ifcsis.org">International Foundation for Child-Safe Internet Standards</a>. ORCID <a href="{ORCID}">0009-0004-3600-4115</a>. His Virginia law license has been suspended on impairment grounds since July 2024, by consent, while he received medical treatment for injuries from a May 2023 crash; his reinstatement petition is pending (<a href="https://ifcsis.org/virginia-bar-status.html">statement</a>).</p>
  </div>
</section>"""
page("/library", "Library — S. Harrison Knudson (Steele Harrison Knudson)",
     "One-page briefs of current theological and church-and-state work by S. Harrison Knudson, J.D.: "
     "the temple action of Jesus, one cleansing or two, and marriage as incorporation.",
     "library", lib_body,
     extra_head=ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": "Library",
                    "url": SITE + "/library", "author": PERSON,
                    "hasPart": [{"@type": "ScholarlyArticle", "headline": p["title"],
                                 "url": f"{SITE}/papers/{p['slug']}"} for p in PAPERS]}) + "\n")

# 3. paper briefs
LEAD = {} if not SHOW_CLEANSING_IMAGES else {"one-cleansing-or-two": fig(IMAGES[1], "lead", lazy=False)
        + '<p style="font-size:14px"><a href="/images">More images of the temple courts &rarr;</a></p>'}
for p in PAPERS:
    secs = "".join(f"<h2>{e(h)}</h2>" + "".join(f"<p>{para}</p>" for para in paras) for h, paras in p["brief"])
    cite = f"S. Harrison Knudson, “{p['title']}: {p['sub']},” {p['kind'].lower()}, {p['status'].split(' · ')[-1]}, {SITE}/papers/{p['slug']}."
    body = f"""<article class="hero prose">
  <p class="eyebrow">{e(p['kind'])} · {e(p['status'])}</p>
  <h1>{e(p['title'])}</h1>
  <p class="sub">{e(p['sub'])}</p>
  <p>By <a href="/library">S. Harrison Knudson, J.D.</a></p>
  {LEAD.get(p['slug'], '')}
  {secs}
  <div class="note">This page is a one-page brief. The full paper is available on request.</div>
  <div class="actions"><a class="mail" href="{req_link(p)}">Request the full paper</a>
  <a href="/library">&larr; Back to the library</a></div>
  <p class="cite">Cite this brief: {e(cite)}</p>
</article>"""
    extra = (f'<meta name="citation_title" content="{e(p["title"] + ": " + p["sub"])}">\n'
             f'<meta name="citation_author" content="Knudson, S. Harrison">\n'
             f'<meta name="citation_author_orcid" content="{ORCID}">\n'
             f'<meta name="keywords" content="{e(", ".join(p["keywords"]))}">\n'
             + ld({"@context": "https://schema.org", "@type": "ScholarlyArticle",
                   "headline": p["title"], "alternativeHeadline": p["sub"], "description": p["description"],
                   "author": PERSON, "keywords": p["keywords"], "url": f"{SITE}/papers/{p['slug']}",
                   "isAccessibleForFree": True, "inLanguage": "en", "creativeWorkStatus": p["kind"]}) + "\n")
    page(f"/papers/{p['slug']}", f"{p['title']}: {p['sub']} — S. Harrison Knudson", p["description"],
         "library", body, og_type="article", extra_head=extra)

# 3b. images
if SHOW_CLEANSING_IMAGES:
  page("/images", "The Temple Courts: Images — S. Harrison Knudson",
     "Images of the outer court of Herod's temple at Passover: Jesus teaching, the sellers leading their animals out, and the healing of the blind and the lame.",
     "library", f"""<header class="hero prose">
  <p class="eyebrow">Images</p>
  <h1>The temple courts</h1>
  <p class="lede">The outer court of Herod’s temple was a vast open platform, ringed by colonnades and filled at Passover with pilgrims and their animals. These images set the clearing of the temple, and what followed it, in a space of that size: teaching, the sellers leading their animals out, and healing.</p>
</header>
<div class="gallery">{"".join(fig(im) for im in IMAGES)}</div>
<p class="credit">{e(CREDIT)} See also the brief <a href="/papers/one-cleansing-or-two" style="color:var(--verd)">One Cleansing or Two</a>.</p>""",
     extra_head=ld({"@context": "https://schema.org", "@type": "ImageGallery", "name": "The temple courts",
                    "url": SITE + "/images", "author": PERSON,
                    "image": [{"@type": "ImageObject", "contentUrl": f"{SITE}/img/cleansing/{im['f']}",
                               "name": im["title"], "caption": im["cap"] + " (" + im["ref"] + ")",
                               "creditText": CREDIT, "creator": {"@id": PERSON["@id"]}} for im in IMAGES]}) + "\n")

# 3c. temple mount illustrated study
import sys as _sys
_sys.path.insert(0, "src/temple-mount")
from figures import FIGS as TM_FIGS
TM_PATH = "/papers/temple-mount-in-the-time-of-jesus"
def tm_credit(f):
    who = e(f["by"])
    if not f["lic"]: return who
    lic = f["lic"][0] if not f["lic"][1] else f'<a href="{f["lic"][1]}">{f["lic"][0]}</a>'
    return f'{who}, {lic}, <a href="{f["src"]}">via Wikimedia Commons</a>'
def tm_fig(key, lead=False):
    f = TM_FIGS[key]
    cls = "lead" if lead else "fig"
    return (f'<figure class="{cls}"><img src="/img/temple-mount/{key}.jpg" alt="{e(f["title"])}. {e(re.sub("<[^>]+>", "", f["cap"]))}" '
            f'width="{f["w"]}" height="{f["h"]}"{"" if lead else " loading=\"lazy\""}>'
            f'<figcaption><b>{e(f["title"])}.</b> {f["cap"]} <span class="ref">{tm_credit(f)}</span></figcaption></figure>')
tm = open("src/temple-mount/article.html").read()
tm = re.sub(r"<!--fig:([a-z0-9-]+)(:lead)?-->", lambda m: tm_fig(m.group(1), bool(m.group(2))), tm)
tm = re.sub(r"<!--svg:([a-z]+)-->", lambda m: open(f"src/temple-mount/svg/{m.group(1)}.svg").read(), tm)
tm = tm.replace("<!--credits-->", '<ul class="links credits">' + "".join(
    f'<li><i>{e(f["title"])}</i>: {tm_credit(f)}</li>' for f in TM_FIGS.values())
    + '<li>Diagrams and charts: drawn for this page; free to reuse with credit to sonofgod.love.</li></ul>')
assert "<!--" not in tm, re.findall(r"<!--.*?-->", tm)
TM_CSS = """<style>
.tm h3{font:400 19px/1.25 Georgia,serif;margin:26px 0 8px}
.tm .toc{background:var(--surface);border:1px solid var(--rule);padding:16px 22px;margin:26px 0 0;font-size:15px}
.tm .toc ol{margin:8px 0 0;padding-left:22px;columns:2;column-gap:30px}
.tm .toc li{margin:2px 0}
.tm table{border-collapse:collapse;width:100%;margin:14px 0 18px;font-size:15px;background:var(--surface)}
.tm th,.tm td{border:1px solid var(--rule);padding:8px 10px;text-align:left;vertical-align:top;color:var(--soft)}
.tm th{color:var(--ink);font-weight:600}
.tm table.facts th{width:30%}
.tm ul.tight,.tm ul.links,.tm ol.timeline{color:var(--soft);font-size:16px;padding-left:20px}
.tm ul.tight li,.tm ul.links li,.tm ol.timeline li{margin:0 0 8px}
.tm ol.timeline{list-style:none;padding-left:0;border-left:3px solid var(--gold);margin-left:4px}
.tm ol.timeline li{padding-left:16px}
.tm ol.timeline b{color:var(--ink);font-family:ui-monospace,Menlo,monospace;font-size:13px;margin-right:6px}
.tm .figrow{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}
.tm .figrow figure.fig{margin-top:22px}
.tm svg.diagram{display:block;width:100%;height:auto;border:1px solid var(--rule);background:#F3F5F2}
.tm figure.diagram-fig{margin:30px 0 0}
.tm figure.fig img{width:auto;max-width:100%;max-height:640px}
.tm .figrow{margin-bottom:24px}
.tm figure.fig{margin-bottom:22px}
.tm .credits{font-size:13.5px}
.tm figcaption .ref a{color:var(--faint)}
article.prose.tm{max-width:960px}
.tm p,.tm .lede,.tm .sub,.tm h1{max-width:72ch}
.tm .toc,.tm table,.tm ul,.tm ol.timeline{max-width:820px}
@media (max-width:700px){.tm .toc ol{columns:1}.tm .figrow{grid-template-columns:1fr}}
</style>
"""
tm_imgs = [{"@type": "ImageObject", "contentUrl": f"{SITE}/img/temple-mount/{k}.jpg", "name": f["title"],
            "caption": re.sub("<[^>]+>", "", f["cap"]), "creditText": f["by"]} for k, f in TM_FIGS.items()]
page(TM_PATH, "The Temple Mount in the Time of Jesus: Herod’s Temple Illustrated — S. Harrison Knudson",
     "An illustrated study of Herod’s Temple Mount: walls, gates, courts and sanctuary from Josephus, the Mishnah and "
     "archaeology, with plans, model photographs, crowd-capacity and Passover lamb estimates, and videos and 3D reconstructions.",
     "library", tm, og_type="article",
     extra_head=TM_CSS + f'<meta property="og:image" content="{SITE}/img/temple-mount/model-overview.jpg">\n'
     + '<meta name="citation_title" content="The Temple Mount in the Time of Jesus">\n'
     + '<meta name="citation_author" content="Knudson, S. Harrison">\n'
     + f'<meta name="citation_author_orcid" content="{ORCID}">\n'
     + ld({"@context": "https://schema.org", "@type": "ScholarlyArticle",
           "headline": "The Temple Mount in the Time of Jesus",
           "alternativeHeadline": "Herod’s Temple, its courts and gates, the crowds and the Passover",
           "author": PERSON, "url": SITE + TM_PATH, "datePublished": "2026-12-02", "inLanguage": "en",
           "isAccessibleForFree": True, "image": tm_imgs,
           "keywords": ["Temple Mount", "Herod's Temple", "Second Temple", "Josephus", "Mishnah Middot",
                        "Royal Stoa", "Antonia Fortress", "Passover", "Holyland Model"]}) + "\n")

# 3d. who attended the birth of Jesus
WL_PATH = "/papers/the-women-luke-does-not-mention"
WL_CSS = TM_CSS.replace("</style>", ".tm blockquote{margin:18px 0;padding:4px 0 4px 20px;border-left:3px solid var(--gold);font:italic 400 18px/1.5 Georgia,serif;color:var(--ink);max-width:66ch}\n.tm ul.tight b,.tm ul.links b{color:var(--ink)}\n</style>")
page(WL_PATH, "The Women Luke Does Not Mention: Who Attended the Birth of Jesus? — S. Harrison Knudson",
     "Did Mary have a midwife? Luke does not say. Ancient birth customs suggest that women of Bethlehem probably "
     "helped her, with the evidence for and against.",
     "library", open("src/women-luke/article.html").read(), og_type="article",
     extra_head=WL_CSS + '<meta name="citation_title" content="The Women Luke Does Not Mention: Who Attended the Birth of Jesus?">\n'
     + '<meta name="citation_author" content="Knudson, S. Harrison">\n'
     + f'<meta name="citation_author_orcid" content="{ORCID}">\n'
     + '<meta name="citation_publication_date" content="2026/12/24">\n'
     + ld({"@context": "https://schema.org", "@type": "ScholarlyArticle",
           "headline": "The Women Luke Does Not Mention: Who Attended the Birth of Jesus?",
           "author": PERSON, "url": SITE + WL_PATH, "datePublished": "2026-12-24", "inLanguage": "en",
           "isAccessibleForFree": True,
           "keywords": ["Nativity", "Luke 2:7", "midwife", "Mary", "childbirth in antiquity", "kataluma",
                        "Protoevangelium of James", "Jerome", "Mishnah Shabbat"]}) + "\n")

# 4. understanding (old GoDaddy page)
page("/understanding", "Understanding — A Theological Spectrum",
     "Love and respect among fellow believers: why the theological spectrum was made.", "",
     f"""<header class="hero prose">
  <p class="eyebrow">Understanding</p>
  <h1>Love and respect among fellow believers</h1>
  <p class="lede">This chart was designed to foster mutual respect and understanding of belief.</p>
</header>
<section class="about prose">
  <p>It is a draft, and it needs input from people of all creeds and traditions. Comments and suggestions are welcome at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</section>""")

# 5. 404, favicon, robots, sitemap, CNAME
page("/404", "Not found — Son of God", "Page not found.", "",
     '<header class="hero prose"><h1>Not found</h1><p class="lede">That page is not here. '
     'Try the <a href="/">home page</a> or the <a href="/library">library</a>.</p></header>')
shutil.copy("favicon-src.ico", os.path.join(OUT, "favicon.ico"))
shutil.copy("apple-touch-icon-src.png", os.path.join(OUT, "apple-touch-icon.png"))
shutil.copy("d0734324295647ae9605783a50b33ef3.txt", os.path.join(OUT, "d0734324295647ae9605783a50b33ef3.txt"))
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/chart", "/survey", "/glossary", "/library"] + (["/images"] if SHOW_CLEANSING_IMAGES else []) + ["/understanding"] + [f"/papers/{p['slug']}" for p in PAPERS] + [TM_PATH, WL_PATH]
open(os.path.join(OUT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{"2026-12-24" if u in (WL_PATH, "/library") else UPDATED}</lastmod>"
              + (f"<image:image><image:loc>{SITE}/img/s-harrison-knudson.jpg</image:loc></image:image>" if u == "/library" else "")
              + ("".join(f"<image:image><image:loc>{SITE}/img/cleansing/{im['f']}</image:loc></image:image>" for im in IMAGES) if u == "/images" else "")
              + ("".join(f"<image:image><image:loc>{SITE}/img/temple-mount/{k}.jpg</image:loc></image:image>" for k in TM_FIGS) if u == TM_PATH else "")
              + "</url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(OUT, "CNAME"), "w").write("sonofgod.love\n")
print("built", len(urls), "pages")
