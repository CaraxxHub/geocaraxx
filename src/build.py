import json, html, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from data import load_pubs, md_inline, PINS, STATIONS
HERE = os.path.dirname(__file__)
pubs = load_pubs("/home/claude/cv.md")
assert len(pubs) == 45, len(pubs)  # CV articles; verified extras appended below
P = {p["n"]: p for p in pubs}
# DOIs already used on the approved GZN research page
for n, d in {1: "10.1016/j.earscirev.2025.105247", 4: "10.1016/j.earscirev.2025.105136", 3: "10.1016/j.marpetgeo.2025.107487"}.items():
    if not P[n]["doi"]: P[n]["doi"] = "https://doi.org/" + d
STATIONS[0]["refs"] = [2, 35, 23]
# --- corrections and additions verified against Crossref / OpenAlex on 27 Nov 2026
for n, d in {6: "10.1017/s0016756825100411", 2: "10.1016/j.earscirev.2025.105255", 5: "10.1111/sed.13262", 24: "10.1016/j.earscirev.2020.103297",
             35: "10.1007/s00531-014-1111-9", 45: "10.1080/00206810903429011"}.items():
    P[n]["doi"] = "https://doi.org/" + d
P[35]["text"] = ("Caracciolo, L., Critelli, S., Cavazza, W., Meinhold, G., von Eynatten, H., Manetti, P. (2015). The Rhodope Zone as a primary sediment source "
                 "of the southern Thrace basin (NE Greece and NW Turkey): evidence from detrital heavy minerals and implications for central-eastern "
                 "Mediterranean palaeogeography. *International Journal of Earth Sciences* 104, 815–832.")
def extra(n, year, text, doi, short, journal):
    d = dict(n=n, year=year, text=text, doi="https://doi.org/" + doi, note=None, journal=journal, title="", short=short, first=False)
    pubs.append(d); P[n] = d
extra(46, 2018, "Drews, M.C., Bauer, W., Caracciolo, L., Stollhofen, H. (2018). Disequilibrium compaction overpressure in shales of the Bavarian Foreland Molasse Basin: results and geographical distribution from velocity-based analyses. *Marine and Petroleum Geology* 92, 37–50.",
      "10.1016/j.marpetgeo.2018.02.017", "Drews et al. 2018", "Marine and Petroleum Geology")
extra(47, 2024, "Viseras Alarcón, C., Cabello, P., Yeste, L.M., Alcalde, J., López-Blanco, M., Cuevas, J.L., Gil-Ortiz, M., Caracciolo, L., et al. (2024). Sedimentology for energy transition: SOSGAS project, an example of workflow approach to reservoir quality assessment. *Geogaceta* 76, 15–18.",
      "10.55407/geogaceta104487", "Viseras Alarcón et al. 2024", "Geogaceta")
# editorials, comments and replies (CV section)
import re as _re
_cv = open("/home/claude/cv.md", encoding="utf-8").read()
_ed = _cv[_cv.index("### Editorials"):_cv.index("## Keynotes")]
EDS = []
for line in _ed.splitlines():
    m = _re.match(r"(\d+)\.\s+(.*)$", line.strip())
    if not m: continue
    t = m.group(2); d = _re.search(r"https://doi\.org/\S+", t)
    doi = d.group(0).rstrip(".") if d else None
    if d: t = t.replace(d.group(0), "").strip()
    if "Reply to the discussion" in t and not doi: doi = "https://doi.org/10.1111/j.1365-3091.2012.01368.x"
    EDS.append((t.rstrip(". ") + ".", doi))
assert len(EDS) == 4, len(EDS)
e = html.escape

def cite(n):
    p = P[n]
    label = f'{e(p["short"])}, <em>{e(p["journal"])}</em>'
    return f'<a href="{p["doi"]}" target="_blank" rel="noopener">{label}</a>' if p["doi"] else label

# ---------- publications
years = sorted({p["year"] for p in pubs}, reverse=True)
pub_html = []
for y in years:
    items = []
    for p in [q for q in pubs if q["year"] == y]:
        link = f' <a class="doi" href="{p["doi"]}" target="_blank" rel="noopener">{e(p["doi"].replace("https://doi.org/", "doi:"))}</a>' if p["doi"] else ""
        note = f' <span class="pubnote">{e(p["note"])}</span>' if p["note"] else ""
        items.append(f'<li data-first="{1 if p["first"] else 0}">{md_inline(p["text"])}{link}{note}</li>')
    pub_html.append(f'<div class="pubyear" data-year="{y}"><h3>{y}</h3><ol>{"".join(items)}</ol></div>')
n_first = sum(p["first"] for p in pubs)
_items = "".join(f'<li data-first="1">{md_inline(t)}' + (f' <a class="doi" href="{d}" target="_blank" rel="noopener">{e(d.replace("https://doi.org/", "doi:"))}</a>' if d else "") + "</li>" for t, d in EDS)
pub_html.append(f'<div class="pubyear wide"><h3>Editorials, comments and replies</h3><ol>{_items}</ol></div>')

# ---------- pins
pins_js = []
for p in PINS:
    d = dict(id=p["id"], name=p["name"], lon=p["lon"], lat=p["lat"], layers=p["layers"], blurb=p["blurb"],
             refs=[cite(n) for n in p.get("refs", [])], teach=p.get("teach", []))
    pins_js.append(d)
def chips(layer):
    return "".join(f'<li><button type="button" class="site" data-pin="{p["id"]}">{e(p["name"])}</button></li>'
                   for p in PINS if p["layers"][0] == layer)

# ---------- stations
st_btn = "".join(f'<button type="button" class="st-btn" data-st="{s["n"]}" aria-pressed="{"true" if s["n"]==1 else "false"}"><span class="st-n">{s["n"]}</span>{e(s["key"])}</button>' for s in STATIONS)
st_panels = "".join(
    f'<article class="st-panel" id="st-{s["n"]}"{"" if s["n"]==1 else " hidden"}><h3>{e(s["title"])}</h3><p>{e(s["body"])}</p>'
    f'<dl><div><dt>Methods</dt><dd>{e(s["methods"])}</dd></div><div><dt>Selected papers</dt><dd><ul class="reflist">{"".join("<li>"+cite(n)+"</li>" for n in s["refs"])}</ul></dd></div></dl></article>'
    for s in STATIONS)

tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
land = open(os.path.join(HERE, "land.json")).read()
out = (tpl.replace("@@PUBS@@", "\n".join(pub_html)).replace("@@NPUBS@@", str(len(pubs))).replace("@@NFIRST@@", str(n_first)).replace("@@NTOTAL@@", str(len(pubs) + len(EDS)))
       .replace("@@PINS@@", json.dumps(pins_js, ensure_ascii=False)).replace("@@LAND@@", land)
       .replace("@@SITES_R@@", chips("research")).replace("@@SITES_T@@", chips("teaching")).replace("@@SITES_I@@", chips("industry")).replace("@@NI@@", str(sum(1 for p in PINS if "industry" in p["layers"])))
       .replace("@@STATEMENT@@", open(os.path.join(HERE, "statement.html"), encoding="utf-8").read()).replace("@@ST_BTN@@", st_btn).replace("@@ST_PANELS@@", st_panels)
       .replace("@@NR@@", str(sum(1 for p in PINS if "research" in p["layers"]))))
assert "@@" not in out, [m for m in __import__("re").findall(r"@@\w+@@", out)]
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(out)
print("ok", len(out), "first-author", n_first)
