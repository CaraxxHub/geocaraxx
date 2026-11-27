# Splits the assembled single page (../index.html) into the multi-page site in ../site/
import re, os
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, "..", "site"); BASE = "https://geocaraxx.rocks/"
s = open(os.path.join(HERE, "..", "index.html"), encoding="utf-8").read()
a, b, c = s.index('<header class="bar">'), s.index("<main>"), s.index("</main>")
head, chrome, body, tail = s[:a], s[a:b], s[b + 6:c], s[c + 7:]
secs = {i: h for h, i in re.findall(r'(?s)(<section [^>]*?id="([a-z]+)".*?</section>)', body)}
assert len(secs) == 10, list(secs)
npubs = re.search(r'>(\d+) articles, 2009', secs["publications"]).group(1)
secs["explore"] = f'''<section class="band alt" id="explore" aria-labelledby="h-explore">
  <div class="wrap">
    <div class="head"><p class="kicker">On this site</p><h2 id="h-explore">Research, teaching and the record</h2></div>
    <nav class="explore" aria-label="Main pages">
      <a href="#research"><h3>Research</h3><p>From mountain belt to reservoir in six stations, and my full research statement.</p></a>
      <a href="#teaching"><h3>Teaching</h3><p>Three learning platforms, the Almería field course and the School of Sandstone Reservoirs.</p></a>
      <a href="#publications"><h3>Publications</h3><p>{npubs} articles and four editorials, searchable, with links to each paper.</p></a>
      <a href="#about"><h3>About</h3><p>Career, funding, keynotes and how to reach me.</p></a>
    </nav>
  </div>
</section>'''
PAGES = [
 ("index.html", ["top", "atlas", "explore"], "Luca Caracciolo | Sedimentary petrology | GeoCaraxx",
  "GeoCaraxx is the site of PD Dr. Luca Caracciolo, sedimentary petrologist at FAU Erlangen-Nürnberg: research atlas, learning platforms, field courses, tools and publications."),
 ("research.html", ["research"], "Research: sediment generation, provenance and diagenesis | GeoCaraxx",
  "Research of Luca Caracciolo: quantitative provenance analysis, sediment generation, sediment routing systems, sandstone diagenesis and reservoir quality, with the full research statement."),
 ("teaching.html", ["teaching", "field", "school", "tools"], "Teaching: learning platforms, field course and School of Sandstone Reservoirs | GeoCaraxx",
  "Learning platforms for Sedimentary Petrology, Sequence Stratigraphy and Sedimentary Geochemistry at FAU, the Almería field course, the School of Sandstone Reservoirs and teaching tools."),
 ("publications.html", ["publications"], "Publications of Luca Caracciolo | GeoCaraxx",
  "Peer-reviewed articles, editorials and replies by Luca Caracciolo, 2009 to 2025, searchable and linked by DOI."),
 ("about.html", ["about", "contact"], "About Luca Caracciolo | GeoCaraxx",
  "Career, funding, keynotes and contact details of PD Dr. Luca Caracciolo, GeoZentrum Nordbayern, FAU Erlangen-Nürnberg."),
]
HOME = {i: p for p, ids, _, _ in PAGES for i in ids}
def links(h):
    h = h.replace('class="brand" href="#top"', 'class="brand" href="./"')
    return re.sub(r'href="#([a-z]+)"', lambda m: 'href="%s#%s"' % ("./" if HOME[m.group(1)] == "index.html" else HOME[m.group(1)], m.group(1)), h)
cut = tail.index("if (!window.d3)")
tail_lite = tail[:cut].replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>\n', "") + "})();\n</script>\n"
assert "d3.min.js" not in tail_lite
os.makedirs(SITE, exist_ok=True)
for page, ids, title, desc in PAGES:
    url = BASE + ("" if page == "index.html" else page)
    h = head.replace("<title>GeoCaraxx</title>", f"<title>{title}</title>")
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">\n<link rel="canonical" href="{url}">\n<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url}">\n<meta property="og:type" content="website">', h, count=1)
    assert "canonical" in h and title in h
    main = "\n\n".join(secs[i] for i in ids)
    if page != "index.html":
        main, n = re.subn(r'<h2 (id="h-[a-z]+")>(.*?)</h2>', r"<h1 \1>\2</h1>", main, count=1); assert n == 1
    doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           '<meta name="robots" content="noindex">\n<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
           + h + "</head>\n<body>\n" + links(chrome) + "<main>\n" + links(main) + "\n</main>\n" + (tail if page == "index.html" else tail_lite) + "</body>\n</html>\n")
    open(os.path.join(SITE, page), "w", encoding="utf-8").write(doc)
    print(page, len(doc))
open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}{'' if p == 'index.html' else p}</loc></url>\n" for p, *_ in PAGES) + "</urlset>\n")
