import re
PAYS={ # pays -> regex sur le titre/chapeau anglais
'Canada':r"canad|toronto|montr|nova scotia|halifax|macdonald bridge|champlain bridge|new champlain|beauharnois|deh cho|golden ears|pitt river|british columbia|vancouver|port mann|walterdale|nipigon|calgary|ontario|st lawrence|gordie howe|la salle causeway|deux montagnes|patullo|pattullo",
'États-Unis':r"\busa?\b|\bUS\b|united states|america's|san francisco|(?<!izmit )(?<!tokyo )bay bridge|tappan|cuomo|new york|manhattan|minnea|minnesota|florida|ohio|cleveland|chesapeake|louisiana|texas|oregon|willamette|boston|massachusetts|delaware|alabama|alaskan way|kentucky|utah valley|gilmerton|bayonne|bronx|san diego|tennessee|mississippi|greenville|toledo|glass city|schuyler|hoover dam|luling|sacramento|washington dc|frederick douglass|philadelphia|benjamin franklin|arizona|fiu|marc basnight|carolina|portageville|gerald desmond|sarah mildred|moody pedestrian|longfellow|lake hodges|california|milton madison|lowry|innerbelt|huey p long|john james audubon|new orleans|oklahoma|indianapolis|miami|connecticut|new jersey|raritan|new rochelle|hawaii|waco|st anthony falls|lake champlain|manhattan|pennsylvania",
'Royaume-Uni':r"\buk\b|london|england|scotland|scottish|bristol|clifton|hammersmith|humber|forth |queensferry|welsh|wales|oxford|ely's|iron bridge|devon|middlesbrough|blackfriars|westminster|tower bridge|river wear|taw bridge|network rail|birmingham|curzon|british|severn",
'Irlande':r"ireland|irish|dublin|limerick|waterford|suir",
'France':r"france|french|\bparis|lyon|bordeaux|normandie|poitiers|mont st michel|st nazaire|seine|millau|dieppe|bondy|simone de beauvoir",
'La Réunion (France)':r"r[ée]union island|route du littoral",
'Espagne':r"spain|spanish|madrid|c[aá]diz|almonte|tajo|valencia|zaragoza|girona|galicia|seville|vigo|hernani|cadagua|amposta|andalusia",
'Portugal':r"portug|porto\b|corgo|ad[ãa]o da fonseca|tagus viaduct",
'Italie':r"ital(y|ian)|messina|polcevera",'Suisse':r"swiss|switzerland|tamina|lake geneva|\bchur\b|conzett",
'Allemagne':r"german|hamburg|berlin|dresden|saxony|kohlbrand|kehl|elbe|dietmar",'Autriche':r"austria|lavant",
'Pays-Bas':r"dutch|netherlands|holland|rotterdam|den haag|\bwaal|utrecht",'Belgique':r"belgi|bruges|laurent ney",
'Danemark':r"danish|denmark|storstr|copenhagen|storebaelt|lille langebro|oresund|øresund|öresund",
'Suède':r"swed|svinesund|oresund|øresund|öresund|smaalenene",'Norvège':r"norw|hardanger|halogaland|kafjord|oslo|sotra|bjorna|drammen|e39|smaalenene|svinesund",
'Finlande':r"finland|finnish|crown bridges|kruunu",'Islande':r"iceland",'Estonie':r"estonia",'Lettonie':r"latvia|\briga\b",
'Pologne':r"poland|polish|pomeranian",'République tchèque':r"czech|lochkov|ostrava|strasky explains",'Slovaquie':r"slovak",'Hongrie':r"hungar|budapest",'Slovénie':r"slovenia",
'Croatie':r"croatia|pelje",'Serbie':r"serbia|belgrade",'Roumanie':r"romania|\bvidin|agigea",'Bulgarie':r"bulgaria|\bvidin",'Albanie':r"albania",'Grèce':r"greece|venetikos",'Malte':r"malta",
'Turquie':r"turk|canakkale|çanakkale|izmit|bosphorus|halic|golden horn metro|istanbul",'Russie':r"russia|petersburg|vladivostok|russky|moscow|wolga|uljanovsk|serebryany|siberian",'Ukraine':r"kiev",
'Azerbaïdjan':r"azerbaijan",'Iran':r"tehran",'Irak':r"iraq",'Israël':r"israel",'Koweït':r"kuwait",'Bahreïn':r"bahrain|king fahd",'Arabie saoudite':r"king fahd",'Qatar':r"doha",'Émirats arabes unis':r"abu dhabi",
'Inde':r"\bindian?\b|mumbai|bihar|wazirabad|basohli|vivekananda|bandra|pamban|jammu",'Bangladesh':r"bangladesh|padma",
'Chine':r"china|chinese|hong kong|zhuhai|yangtze|nanjing|tianjin|ningbo|sichuan|zhengzhou|chongqing|stonecutters|sutong|nanning",
'Japon':r"japan|kobe|tokyo|akio kasuga",'Corée du Sud':r"korea|busan|geogum|sepoong|namhae|honam|dolsan",'Viêt Nam':r"vietnam|hanoi|ho chi minh|phu my",'Thaïlande':r"bangkok",'Malaisie':r"malaysia|penang|boon lay",
'Brunei':r"brunei",'Philippines':r"philippin|manila",'Indonésie':r"papua",
'Australie':r"austral(ia|asia)|sydney|anzac|melbourne|victorian|brisbane|canberra|perth|molonglo",'Nouvelle-Zélande':r"new zealand|auckland|whangerei|australasia|coromandel",
'Maroc':r"morocco|bouregreg",'Nigeria':r"nigeria|bonny",'Afrique du Sud':r"south africa|msikaba|mgeni",'Mozambique':r"maputo",'Tanzanie':r"tanzania",'Ouganda':r"uganda",'Éthiopie':r"ethiopia",'Ghana':r"ghana|adomi",'Gabon':r"gabon",'Lesotho':r"lesotho",
'Mexique':r"mexic",'Panama':r"panama",'Costa Rica':r"costa rica",'Venezuela':r"venezuela|orinoco",'Colombie':r"bogota",'Pérou':r"\bperu",'Bolivie':r"bolivia",'Paraguay':r"paraguay",'Brésil':r"brazil",'Chili':r"chile",'Argentine':r"argentin",'Uruguay':r"montevideo",'Guyana':r"guyana"}
R=lambda d:[(k,re.compile(v,re.I)) for k,v in d.items()]
PAYS=R(PAYS)
TYPE=R({'Haubané':r"cable[- ]?stay|stay[- ]cable|stay cables",'Suspendu':r"suspension|suspended (link|bridge)|bosphorus|canakkale|çanakkale|izmit|humber|hardanger|macdonald bridge|h[aå]logaland",'Arc':r"\barch(es)?\b|bowstring|constant stress",'Treillis':r"truss",'Extradossé':r"extradosed",'Mobile':r"mov(e)?able|swing (bridge|rail)|bascule|lift(ing)? (bridge|span)|vertical lift|transporter|scissor|lifting mechanism|tower bridge",'Flottant':r"floating (bridge|suspension)|cost-effective floating",'Ruban précontraint':r"stress ribbon",'Modulaire':r"modular|emergency bridge|detour bridge|prefabricated steel",'Viaduc':r"viaduct"})
USAGE=R({'Ferroviaire':r"\brail|metro\b|train|railroad",'Ferroviaire (LGV)':r"high[- ]speed (rail|link|repl)|high-speed$",'Piéton et cyclable':r"footbridge|pedestrian|cycl(e|ist)|footpath|passerelle|sidewalk|walkway",'Routier':r"highway|road bridge|motorway|overpass|traffic"})
MAT=R({'Acier':r"steel|orthotropic",'Béton':r"concrete|precast|formwork",'BFUP':r"uhp",'Bois':r"timber|wood",'Composite (PRF)':r"\bfrp|carbon hanger|flax|advanced composite|lightweight composite|high in fibre",'Aluminium':r"alumini",'Maçonnerie':r"masonry|brick|\bstone\b|granite",'Fonte ou fer':r"cast-iron|wrought-iron|iron bridge",'Mixte':r"composite (deck|bridge|action)|hybrid composite"})
METH=R({'Lançage':r"launch(ing|es)\b|launched (into|across|down)|bridge launch|incrementally",'Levage':r"lift(ing|ed)? (operation|gantr|frame|method|mechan)|heavy lift|floated|float(ing)? (in|and)|lift success|lift on",'Voussoirs':r"segment",'Coffrage':r"formwork|falsework|traveller",'Préfabrication':r"precast|prefab",'Construction accélérée':r"accelerated|rapid construction|\babc\b|overnight"})
THEME=R({'Réhabilitation':r"rehab|refurb|renovat|restor|revitali|repair|strengthen|repaint|recoat|replac(ing|ement) (of|the|33|34|stay|cable)|deck replacement|upgrad|retrofit|makeover|extend the lifespan",'Remplacement de câbles':r"(replac\w*|sever\w*|new cables).{0,50}(cable|stay)|cable.{0,14}replac",'Séisme':r"seismic|earthquake",'Vent et givre':r"aerodynam|wind\b|ice accretion|\bice\b",'Affouillement et inondation':r"scour|flood",'Défaillance':r"collaps|failure|forensic",'Inspection':r"inspect|drone|uav|uncrewed|unmanned|rope access|muon",'Surveillance structurale':r"health monitoring|\bshm\b|monitor|sensor",'BIM et numérique':r"\bbim\b|brim\b|digital|parametric|3d model|artificial intell|information modelling|software",'Carbone et durabilité':r"carbon|sustainab|circular|reus|green(er)? |environmental",'Appuis et joints':r"bearing|expansion joint",'Corrosion et peinture':r"paint|coating|corros|dehumid|wrapping|cable wrap",'Démolition':r"demoli|dismantl",'Éclairage':r"lighting|dynamic light",'Architecture et concours':r"competition|aesthetic",'Approvisionnement':r"procure|collaborative delivery|contractor engagement",'Géotechnique':r"foundation|geotech|deep piles|limpet",'Impression 3D':r"print(ed|ing works)"})
def tag(t):
    f=lambda L:[k for k,r in L if r.search(t)]
    p=f(PAYS)
    if 'La Réunion (France)' in p and 'France' in p:p.remove('France')
    u=f(USAGE)
    if 'Ferroviaire (LGV)' in u and 'Ferroviaire' in u:u.remove('Ferroviaire')
    return dict(pays=p,type=f(TYPE),usage=u,materiau=f(MAT),methode=f(METH),theme=f(THEME))
