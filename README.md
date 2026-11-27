# GeoCaraxx

Personal site of PD Dr. Luca Caracciolo (sedimentary petrology): research atlas, research statement, teaching platforms, field course, School of Sandstone Reservoirs, tools and publications.

Served by GitHub Pages from `main` at https://caraxxhub.github.io/geocaraxx/

- `index.html`, `research.html`, `teaching.html`, `publications.html`, `about.html`, `assets/`: the published site.
- `src/`: build sources. `build.py` assembles one page, and `build_site.py` splits it into the five pages, from `template.html`, `data.py` (map pins, research stations), `statement.html` and the publication list parsed from the CV (not stored here).

Status: preview. The page carries `<meta name="robots" content="noindex">` until an Impressum and privacy notice are added. The learning platforms are separate repositories and are only linked from here.
