# Verified content for the GeoCaraxx hub. Sources: CV (Claude Docs, 25 Nov 2026), platform repos, GZN page.
import re, html

def load_pubs(path):
    s = open(path, encoding="utf-8").read()
    a = s.index("### Articles"); b = s.index("### Editorials")
    pubs, year = [], None
    for line in s[a:b].splitlines():
        m = re.match(r"\*\*(\d{4})\*\*", line.strip())
        if m: year = int(m.group(1)); continue
        m = re.match(r"(\d+)\.\s+(.*)$", line.strip())
        if not m: continue
        n, text = int(m.group(1)), m.group(2)
        doi = None
        d = re.search(r"https://doi\.org/\S+", text)
        if d:
            doi = d.group(0).rstrip(".")
            text = text.replace(d.group(0), "").strip()
        note = None
        if " — " in text:
            text, note = [t.strip() for t in text.split(" — ", 1)]
        authors = text.split(" (" + str(year) + ")")[0]
        rest = text.split("(" + str(year) + "). ", 1)[1] if "(" + str(year) + "). " in text else ""
        jm = re.search(r"\*([^*]+)\*", rest)
        journal = jm.group(1) if jm else ""
        title = rest.split("*")[0].strip().rstrip(".")
        first = authors.split(",")[0].strip()
        nauth = len(re.split(r"\.,\s", authors)) + (5 if "et al" in authors else 0)
        second = None
        if nauth == 2:
            second = re.split(r"\.,\s", authors)[1].split(",")[0].strip()
        short = first + (" et al." if nauth > 2 else (" & " + second if second else "")) + " " + str(year)
        pubs.append(dict(n=n, year=year, text=text.rstrip(". ") + ".", doi=doi, note=note, journal=journal,
                         title=title, short=short, first=authors.startswith("Caracciolo, L.")))
    return pubs

def md_inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)

# lon, lat are approximate region markers, not sampling sites.
PINS = [
 dict(id="namib", name="Namib Sand Sea and the Namibian margin", lon=15.3, lat=-24.7, layers=["research"],
      blurb="Eleven million years of sand generation, littoral transport from the Orange River and aeolian reworking; burial and cementation of the Jurassic Etjo sand sea; Holocene regimes of the Huab River.",
      refs=[1, 11, 18, 26]),
 dict(id="snsm", name="Sierra Nevada de Santa Marta, Colombia", lon=-73.7, lat=10.85, layers=["research"],
      blurb="Earth's highest coastal range as a natural laboratory for how tectonics, tropical climate and lithology control sand generation in the upper part of a source-to-sink system.",
      refs=[4, 16]),
 dict(id="magdalena", name="Upper Magdalena Valley, Colombia", lon=-75.6, lat=2.6, layers=["research"],
      blurb="Quantitative provenance analysis used to separate natural from anthropic controls on sediment generation and flux, from sand down to the clay fraction.",
      refs=[7, 8]),
 dict(id="caribbean", name="Colombian Caribbean margin", lon=-75.0, lat=10.95, layers=["research"],
      blurb="Diagenetic forward modelling of modern beach sands to predict the controls on reservoir properties.",
      refs=[3]),
 dict(id="bogota", name="Bogotá, Colombia", lon=-74.07, lat=4.71, layers=["research", "teaching"],
      blurb="Geothermal energy as a way to decarbonise megacities, and a base for courses on provenance and diagenesis.",
      refs=[17],
      teach=["The diagenesis of siliciclastic sediments, 4 days, ACGGP (April 2022)", "Course on provenance and diagenesis, Gmas (May 2022)", "Training course, Agencia Nacional de Hidrocarburos (2021)"]),
 dict(id="calabria", name="Calabrian Arc and southern Italy", lon=16.5, lat=39.2, layers=["research"],
      blurb="Exhumation of the Calabrian Arc, Miocene forearc drainage, and sediment generation from the granitoids of the Sila Massif.",
      refs=[2, 6, 32, 40]),
 dict(id="bavaria", name="SE Germanic Basin, northern Bavaria", lon=11.5, lat=49.9, layers=["research"],
      blurb="Environmental signals across the Permian–Triassic boundary: provenance, palaeodrainage, sediment flux and chemostratigraphy of continental red beds.",
      refs=[19, 20, 21, 15]),
 dict(id="thrace", name="Thrace Basin: Greece, Bulgaria, Turkey", lon=25.8, lat=41.2, layers=["research"],
      blurb="Provenance, petrofacies and thermal evolution of the Eocene–Oligocene fill, including detrital heavy minerals and amphibole and pyroxene chemistry, and the geological map of Limnos.",
      refs=[31, 33, 34, 35, 38, 42, 43, 44]),
 dict(id="spain", name="Triassic red beds, SE Spain", lon=-2.5, lat=38.6, layers=["research"],
      blurb="Outcrop analogues of fluvial reservoirs: how depositional facies and diagenesis shape pore systems and reservoir heterogeneity.",
      refs=[30, 36]),
 dict(id="lithuania", name="Lithuanian Baltic coast", lon=21.07, lat=55.7, layers=["research"],
      blurb="Heavy minerals as tracers of beach sediment distribution and coastal dynamics.", refs=[9]),
 dict(id="tanzania", name="Mandawa Basin, Tanzania", lon=39.3, lat=-9.5, layers=["research"],
      blurb="A multidisciplinary route to quantitative provenance analysis of siltstone in a Mesozoic basin.", refs=[25]),
 dict(id="peru", name="Tacna, southern Peru", lon=-70.25, lat=-18.0, layers=["research"],
      blurb="Facies analysis and stratigraphic reorganisation of Mesozoic clastic rocks at 18°S.", refs=[27]),
 dict(id="apennines", name="Central Apennines, Italy", lon=13.6, lat=42.6, layers=["research"],
      blurb="Provenance and dispersal pathways in the early Messinian Adriatic foreland.", refs=[29]),
 dict(id="california", name="Diligencia Basin, southern California", lon=-115.7, lat=33.6, layers=["research"],
      blurb="A Miocene half graben above a detachment fault, and the diagenetic destruction of plutoniclastic reservoirs.",
      refs=[37, 39]),
 dict(id="bohemia", name="Bohemian Cretaceous Basin, Czech Republic", lon=14.9, lat=50.3, layers=["research"],
      blurb="Sandstone petrology and mudstone geochemistry of the Peruc–Korycany Formation.", refs=[45]),
 # teaching and training
 dict(id="erlangen", name="Erlangen, Germany", lon=11.0, lat=49.6, layers=["teaching"],
      blurb="Home base at GeoZentrum Nordbayern, FAU.",
      teach=["BSc and MSc courses in sedimentary petrology, sequence stratigraphy, geochemistry and diagenesis",
             "School of Sandstone Reservoirs: 2018, 2019, 2022 and 2026 editions"]),
 dict(id="almeria", name="Almería and Guadix basins, Spain", lon=-2.39, lat=37.05, layers=["teaching"],
      blurb="MSc field course in the Neogene basins of the Betic Cordillera: Tabernas, Sorbas, Guadix and Cabo de Gata.",
      teach=["Next edition 15–24 March 2027, 14 places"]),
 dict(id="granada", name="Granada, Spain", lon=-3.6, lat=37.18, layers=["teaching"],
      blurb="Long-standing collaboration with the University of Granada.",
      teach=["5th School of Sandstone Reservoirs, University of Granada (September 2024)"]),
 dict(id="iowa", name="Iowa City, USA", lon=-91.53, lat=41.66, layers=["teaching"],
      blurb="Schools hosted at the University of Iowa.",
      teach=["4th School of Sandstone Reservoirs (2023)", "NSF workshop: Heavy minerals in solving tectonic problems (November 2022)", "Heavy Mineral School (2025)"]),
 dict(id="medellin", name="Medellín, Colombia", lon=-75.57, lat=6.24, layers=["teaching"],
      blurb="Universidad EAFIT.", teach=["Sediment Provenance School: 2018, 2019, 2025"]),
 dict(id="lima", name="Lima, Peru", lon=-77.04, lat=-12.05, layers=["teaching"],
      blurb="Training for the Peruvian Geological Survey.",
      teach=["Introduction to provenance analysis for exploration in frontier basins, 5 days, INGEMMET (September 2017)", "Training course (March 2018)"]),
 dict(id="houston", name="Houston, USA", lon=-95.37, lat=29.76, layers=["teaching"],
      blurb="Industry training.", teach=["Sediment provenance, early diagenesis and reservoir quality, Noble Energy (March 2016)"]),
 dict(id="kl", name="Kuala Lumpur, Malaysia", lon=101.69, lat=3.14, layers=["teaching"],
      blurb="Industry training.", teach=["Analytical methods in clastic sedimentology applied to reservoir quality, Pertamina (October 2015)", "Industry training course, Petronas (October 2015)"]),
 dict(id="milan", name="Milan, Italy", lon=9.19, lat=45.46, layers=["teaching"],
      blurb="University of Milano-Bicocca.", teach=["1st Heavy Mineral School, co-organiser (June 2013)", "Heavy Mineral School, invited lecturer (2017)"]),
 dict(id="dubrovnik", name="Dubrovnik, Croatia", lon=18.09, lat=42.65, layers=["teaching"],
      blurb="36th IAS Meeting of Sedimentology.", teach=["Short course: Open questions and future perspectives in Quantitative Provenance Analysis (June 2023)"]),
]

# ongoing research without papers yet (stated by Luca, 27 Nov 2026)
PINS += [
 dict(id="paloduro", name="Palo Duro Basin, Texas", lon=-101.5, lat=34.8, layers=["research"],
      blurb="Ongoing: part of the DFG project on environmental signal propagation across the Permian–Triassic boundary, testing whether the signal seen in the Germanic Basin is global.", refs=[]),
 dict(id="argentina", name="Argentina", lon=-68.5, lat=-33.0, layers=["research"],
      blurb="Ongoing: Permian–Triassic successions studied within the same DFG project. Country-level marker.", refs=[]),
 dict(id="china", name="China", lon=109.0, lat=36.0, layers=["research"],
      blurb="Ongoing: Permian–Triassic successions studied within the same DFG project. Country-level marker.", refs=[]),
]
IND = "Provenance and reservoir-quality work for industry. Client and project details are confidential."
def ind(id, name, lon, lat, extra=""):
    return dict(id="i-" + id, name=name, lon=lon, lat=lat, layers=["industry"], blurb=(extra + " " if extra else "") + IND)
PINS += [
 ind("nws", "North West Shelf, Australia", 116.5, -19.5), ind("nz", "New Zealand", 173.5, -40.5),
 ind("indonesia", "Indonesia", 107.0, -5.0), ind("borneo", "Borneo", 114.5, 1.5),
 ind("thailand", "Thailand", 101.0, 10.0), ind("vietnam", "Vietnam", 108.8, 10.0),
 ind("cg", "Central Graben, UK North Sea", 2.0, 57.0, "UK Triassic and Jurassic plays."),
 ind("sns", "Southern North Sea", 2.6, 53.7, "Rotliegend."),
 ind("moray", "Moray Firth, UK", -2.3, 58.1, "Multi-client study."),
 ind("wos", "West of Shetland", -3.6, 60.6, "Multi-client study."),
 ind("faroe", "Faroe Islands margin", -6.8, 61.6),
 ind("ireland", "Ireland", -9.5, 53.3),
 ind("viking", "Viking Graben, Norway", 2.8, 60.4, "Including a multi-client study."),
 ind("voring", "Vøring Basin, Norway", 5.0, 66.5), ind("barents", "Barents Sea, Norway", 28.0, 72.5),
 ind("libya", "Libya", 18.0, 28.0), ind("saudi", "Saudi Arabia", 46.0, 24.0), ind("oman", "Oman", 56.5, 21.0),
 ind("kenya", "Kenya", 39.5, 0.5), ind("tanzania", "Tanzania", 39.8, -6.8, "Including a multi-client study."),
 ind("southafrica", "South Africa", 21.0, -33.5), ind("angola", "Angola", 12.3, -9.5),
 ind("nigeria", "Nigeria", 6.0, 4.9), ind("cameroon", "Cameroon", 9.4, 3.7),
 ind("senegal", "Senegal", -17.2, 14.5), ind("guineabissau", "Guinea-Bissau", -16.2, 11.7),
 ind("bolivia", "Bolivia", -63.8, -19.5), ind("uruguay", "Uruguay", -54.5, -35.6),
 ind("gom", "Gulf of Mexico", -91.0, 27.0),
 ind("novascotia", "Nova Scotia, eastern Canada", -60.0, 44.0), ind("mcmurray", "McMurray oil sands, western Canada", -111.4, 57.0),
]

STATIONS = [
 dict(n=1, key="Lithosphere", title="The source is not static",
      body="As a mountain belt is uplifted and eroded, deeper structural levels reach the surface: cover sequences first, then upper-crustal granitoids, then mid-crustal metamorphic rocks. Sediment composition records this unroofing. Detrital geochronology, thermochronology and heavy minerals preserve the thermal and metamorphic history of source rocks that have since been eroded away.",
      methods="U-Pb geochronology, fission-track and (U-Th)/He thermochronology, single-grain geochemistry",
      refs=[2, 35, 29]),
 dict(n=2, key="Sediment generation", title="How much sediment, and of what composition",
      body="Sediment generation asks how much sediment a known parent rock produces and what it is made of under given tectonic, climatic and lithological conditions. In the upper Magdalena, end-member mixing models show lithological erodibility raising sediment generation from sedimentary rocks by up to 40%, while low structural connectivity cuts the flux from metamorphic terrains by up to 60%.",
      methods="Gazzi-Dickinson point counting, heavy minerals by Raman, end-member mixing, compositional data analysis",
      refs=[7, 8, 4, 16, 41]),
 dict(n=3, key="Routing and signals", title="What survives the journey",
      body="Environmental signals are buffered, shredded or lost as sediment moves through a routing system. Across the Permian–Triassic boundary in the SE Germanic Basin, sediment flux rose from about 2.3 to about 7.4 Mt/yr. In the Namib, compositional signatures survive more than 11 million years of fluvial, littoral and aeolian transport. The same tools separate human modification from natural variability in modern rivers.",
      methods="Palaeodrainage reconstruction, sediment flux modelling (BQART), multidimensional scaling of varietal data",
      refs=[19, 20, 1, 13, 22]),
 dict(n=4, key="Deposition", title="Facies set the starting conditions",
      body="Hydraulic sorting during transport and deposition creates systematic differences in grain size and composition between facies. These differences decide where early cements form and how heterogeneous a reservoir becomes, which is why outcrop analogues in SE Spain are central to both my research and my field teaching.",
      methods="Facies analysis, outcrop analogues, integration of core and wireline logs",
      refs=[12, 5, 24, 30]),
 dict(n=5, key="Diagenesis", title="From loose sand to sandstone",
      body="The composition and texture a sand inherits control how it changes during burial. Our experimental programme cements sand under controlled conditions: fine-grained layers took up about 28% calcite cement against about 6% in coarse layers under the same chemistry. Combined with microCT and digital rock models, the experiments turn observations into predictions.",
      methods="Experimental diagenesis, cathodoluminescence, SEM-EDS, stable isotopes, microCT, forward modelling (Touchstone)",
      refs=[10, 14, 11, 36]),
 dict(n=6, key="Reservoirs and energy", title="Predicting the rocks that store heat, water and CO₂",
      body="Provenance, facies and diagenesis together give a workflow for predicting reservoir quality where wells are few. Applications run from hydrocarbon reservoirs to geothermal systems and CO₂ and hydrogen storage. Current work includes numerical diagenetic and reservoir-quality modelling of the Mesozoic of northern Bavaria for the Bavarian Environment Agency (2025–2028).",
      methods="Diagenetic forward modelling, reservoir quality prediction, basin and thermal history",
      refs=[17, 3, 39]),
]
