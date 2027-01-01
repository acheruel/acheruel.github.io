// Contenu du site. Pour ajouter un outil : une entrée dans TOOLS (avec sa catégorie).
// Pour ouvrir une section : passer ready à true et créer la page indiquée par href.
window.SITE = {
  version: "0.8",
  date: "2026-12-31",
  github: "acheruel",
  pages: "https://acheruel.github.io"
};

// href : relatif à la racine du site.
window.SECTIONS = [
  { id: "accueil", href: "accueil/", ready: false, label: { fr: "Accueil", en: "Home" } },
  { id: "cv", href: "cv/", ready: false, label: { fr: "Curriculum Vitae", en: "Curriculum Vitae" } },
  { id: "outils", href: "./", ready: true, label: { fr: "Outils", en: "Tools" } },
  { id: "ressources", href: "ressources/", ready: true, label: { fr: "Ressources", en: "Resources" } }
];

// Catégories de la page Outils, dans l'ordre d'affichage.
window.CATEGORIES = [
  { id: "ingenierie", label: { fr: "Ingénierie", en: "Engineering" } },
  { id: "productivite", label: { fr: "Productivité", en: "Productivity" } }
];

// name : [préfixe en clair, nom en gras], ex. ["Quicker", "Bridge"] ; ["", "Nom"] pour un nom tout en gras.
// logo : le même que l'en-tête de l'outil.
// href, code : pour un outil hébergé dans ce site (sinon acheruel.github.io/<repo>/ et son dépôt).
window.TOOLS = [
  {
    repo: "QuickerBridge",
    category: "ingenierie",
    name: ["Quicker", "Bridge"],
    logo: "assets/logos/quickerbridge.svg",
    tagline: { fr: "Plus rapide et complet que QuickBridge", en: "Faster and more complete than QuickBridge" },
    desc: {
      fr: "Analyse de poutres continues par éléments finis (poutre d'Euler-Bernoulli, via PyCBA) : enveloppes CL-625, CL-750QC, piéton S7-23, lignes d'influence, facteur d'essieu S6-25 et bien plus !",
      en: "Continuous girder analysis with finite elements (Euler-Bernoulli beam, via PyCBA): CL-625, CL-750QC and S7-23 pedestrian envelopes, influence lines, S6-25 axle factor and much more!"
    }
  },
  {
    repo: "QuickerPile",
    category: "ingenierie",
    name: ["Quicker", "Pile"],
    logo: "assets/logos/quickerpile.svg",
    tagline: { fr: "Pieux sous charge latérale, par courbes p-y", en: "Laterally loaded piles with p-y curves" },
    desc: {
      fr: "Analyse latérale d'un pieu dans un sol multicouche avec des ressorts p-y non linéaires : argiles, sables, roche faible ou courbes personnalisées, effets P-Δ et mouvement du sol. Déplacement, moment, effort tranchant et réaction du sol en direct.",
      en: "Lateral analysis of a pile in layered soils with nonlinear p-y springs: clays, sands, weak rock or custom curves, P-Δ effects and soil movement. Displacement, moment, shear and soil reaction, live."
    }
  },
  {
    repo: "QuickerAtlas",
    category: "ingenierie",
    name: ["Quicker", "Atlas"],
    logo: "assets/logos/quickeratlas.svg",
    tagline: { fr: "Atlas d'ouvrages d'art au Québec (et ailleurs)", en: "Atlas of bridges and structures in Québec (and beyond)" },
    desc: {
      fr: "Visualisation moderne de l'inventaire des structures du MTMD au Québec, avec ma touche personnelle : profil LiDAR, données des cours d'eau, sismiques, etc. ! À partir de données publiques.",
      en: "A modern view of the MTMD's structure inventory in Québec, with my personal touch: LiDAR profile, watercourse and seismic data, and more! Built from public data."
    }
  },
  {
    repo: "BridgeCaseStudies",
    category: "ingenierie",
    name: ["Bridge", "CaseStudies"],
    logo: "assets/logos/bridgecasestudies.svg",
    href: "outils/bridgecasestudies/",
    code: "https://github.com/acheruel/acheruel.github.io/tree/main/outils/bridgecasestudies",
    tagline: { fr: "Moteur de recherche d'études de cas de ponts", en: "Search engine for bridge case studies" },
    desc: {
      fr: "Plus de 2 200 articles de revues spécialisées (e-mosty, BRIDGE, ASPIRE, Bulletin Ouvrages d'art, etc.) à chercher par mots, type de pont, portée, pays, matériau ou méthode de construction, avec carte et graphique des portées. Chaque fiche renvoie à l'article chez son éditeur.",
      en: "More than 2,200 articles from specialist magazines (e-mosty, BRIDGE, ASPIRE, Bulletin Ouvrages d'art, etc.) to search by words, bridge type, span, country, material or construction method, with a map and a span chart. Each entry links to the article on its publisher's website."
    }
  },
  {
    repo: "BridgeSketch-3D",
    category: "ingenierie",
    name: ["", "BridgeSketch 3D"],
    logo: "assets/logos/bridgesketch-3d.svg",
    tagline: { fr: "Modèle 3D de pont pour visualisation architecturale", en: "3D bridge model for architectural visualization" },
    desc: {
      fr: "Esquisse interactive de ponts standards en 3D : travées, profil en travers, superstructure, appuis et site.",
      en: "Interactive 3D sketch of standard bridges: spans, cross-section, superstructure, supports and site."
    }
  },
  {
    repo: "QuickerStrut-Tie",
    category: "ingenierie",
    name: ["Quicker", "Strut&Tie"],
    logo: "assets/logos/quickerstrut-tie.svg",
    tagline: { fr: "Modèles bielles-tirants selon CSA S6 et A23.3", en: "Strut-and-tie models to CSA S6 and A23.3" },
    desc: {
      fr: "Dessinez un modèle bielles-tirants 2D et déplacez ses nœuds : efforts, bielles, tirants, zones nodales et ancrages vérifiés en direct. Gabarits de ponts (about réduit, chevêtre, semelle sur pieux) et exemples publiés reproduits.",
      en: "Draw a 2D strut-and-tie model and drag its nodes: forces, struts, ties, nodal zones and anchorages checked live. Bridge templates (dapped end, bent cap, pile cap) and published examples reproduced."
    }
  },
  {
    repo: "QuickerUnits",
    category: "ingenierie",
    name: ["Quicker", "Units"],
    logo: "assets/logos/quickerunits.svg",
    tagline: { fr: "Convertisseur d'unités", en: "Unit converter" },
    desc: {
      fr: "Convertisseur d'unités fait sur mesure pour les ingénieurs en structure/civil.",
      en: "A unit converter tailor-made for structural and civil engineers."
    }
  },
  {
    repo: "Extracto-Commento",
    category: "productivite",
    name: ["", "Extracto Commento"],
    logo: "assets/logos/extracto-commento.svg",
    tagline: { fr: "Extraction de commentaires PDF", en: "PDF comment extraction" },
    desc: {
      fr: "Extrait les commentaires de vos PDF vers un fichier Excel, directement dans le navigateur. Les fichiers ne quittent pas votre poste.",
      en: "Extracts the comments from your PDFs into an Excel file, right in the browser. Your files never leave your computer."
    }
  },
  {
    repo: "Arborescento",
    category: "productivite",
    name: ["", "Arborescento"],
    logo: "assets/logos/arborescento.svg",
    tagline: { fr: "Arborescence de dossiers vers Excel", en: "Folder tree to Excel" },
    desc: {
      fr: "Liste l'arborescence d'un dossier, local ou réseau, avec filtres, carte mentale, statistiques et export Excel. Seuls les noms, tailles et dates sont lus, rien ne quitte votre poste.",
      en: "Lists the tree of a local or network folder, with filters, mind map, statistics and Excel export. Only names, sizes and dates are read; nothing leaves your computer."
    }
  },
  {
    repo: "PhotoRapporto",
    category: "productivite",
    name: ["", "Photo Rapporto"],
    logo: "assets/logos/photo-rapporto.svg",
    href: "outils/photo-rapporto/",
    code: "https://github.com/acheruel/acheruel.github.io/tree/main/outils/photo-rapporto",
    tagline: { fr: "Rapport photo PDF en quelques minutes", en: "A PDF photo report in minutes" },
    desc: {
      fr: "Téléversez vos photos de chantier, réordonnez-les, légendez-les et exportez un rapport PDF soigné : page de garde, numéros de projet et de contrat, date, 1 à 6 photos par page, mode compact pour l'envoi par courriel. Rien ne quitte votre appareil.",
      en: "Upload your site photos, reorder and caption them, then export a clean PDF report: cover page, project and contract numbers, date, 1 to 6 photos per page, compact mode for email. Nothing leaves your device."
    }
  },
  {
    repo: "PDFoComparo",
    category: "productivite",
    name: ["", "PDFo Comparo"],
    logo: "assets/logos/pdfo-comparo.svg",
    href: "outils/pdfo-comparo/",
    code: "https://github.com/acheruel/acheruel.github.io/tree/main/outils/pdfo-comparo",
    tagline: { fr: "Comparaison de deux versions d'un PDF", en: "Compare two versions of a PDF" },
    desc: {
      fr: "Superposez deux révisions d'un plan ou d'un document : changements en couleurs et numérotés, recalage automatique du décalage d'impression, pages insérées ou supprimées, comparaison du texte et PDF comparé à télécharger. Rien ne quitte votre appareil.",
      en: "Overlay two revisions of a drawing or document: colour-coded, numbered changes, automatic correction of print offsets, inserted or removed pages, text comparison and a downloadable compared PDF. Nothing leaves your device."
    }
  },
  {
    repo: "PDFoConverto",
    category: "productivite",
    name: ["", "PDFo Converto"],
    logo: "assets/logos/pdfo-converto.svg",
    href: "outils/pdfo-converto/",
    code: "https://github.com/acheruel/acheruel.github.io/tree/main/outils/pdfo-converto",
    tagline: { fr: "PDF vers Word, PowerPoint, images ou pages", en: "PDF to Word, PowerPoint, images or pages" },
    desc: {
      fr: "Convertissez un PDF en Word modifiable (titres, listes, tableaux, figures), en PowerPoint, en images JPG ou PNG ou en pages séparées, avec un aperçu avant de télécharger. Pour le Markdown, un bouton envoie le PDF à MarkDownO. Rien ne quitte votre appareil.",
      en: "Convert a PDF to editable Word (headings, lists, tables, figures), PowerPoint, JPG or PNG images or separate pages, with a preview before you download. For Markdown, a button sends the PDF to MarkDownO. Nothing leaves your device."
    }
  },
  {
    repo: "MarkDownO",
    category: "productivite",
    name: ["", "MarkDownO"],
    logo: "assets/logos/markdowno.svg",
    href: "outils/markdowno/",
    code: "https://github.com/acheruel/acheruel.github.io/tree/main/outils/markdowno",
    tagline: { fr: "PDF et documents en Markdown pour les IA", en: "PDFs and documents to Markdown for AI" },
    desc: {
      fr: "PDF de normes et de manuels convertis en Markdown utilisable par une IA : titres, tableaux à cellules fusionnées, tableaux insérés comme images lus par OCR (valeurs douteuses signalées), figures, chapitres et repères de page. Word, PowerPoint, Excel, pages web, EPUB ou courriels Outlook passent par MarkItDown. Tout tourne dans le navigateur ; vos fichiers restent sur votre appareil.",
      en: "PDFs of standards and manuals converted to Markdown an AI can use: headings, merged-cell tables, tables pasted as images read by OCR (doubtful values flagged), figures, chapters and page markers. Word, PowerPoint, Excel, web pages, EPUB or Outlook e-mails go through MarkItDown. Everything runs in the browser; your files stay on your device."
    }
  }
];

// toolsIntro : un paragraphe par entrée ; {github} devient le lien vers le compte GitHub.
// pageTitle : titre de l'onglet du navigateur, par page (attribut data-page de <body>).
window.I18N = {
  fr: {
    pageTitle: {
      outils: "Anthony Chéruel · Outils",
      ressources: "Anthony Chéruel · Ressources",
      "simon-willison": "Outils de Simon Willison · Anthony Chéruel",
      "aide-memoire": "Aide-mémoire de mathématiques · Anthony Chéruel",
      respiro: "Respiro · Anthony Chéruel",
      "photo-rapporto": "Photo Rapporto · Anthony Chéruel",
      "pdfo-comparo": "PDFo Comparo · Anthony Chéruel",
      "pdfo-converto": "PDFo Converto · Anthony Chéruel",
      markdowno: "MarkDownO · Anthony Chéruel"
    },
    skip: "Aller au contenu",
    navLabel: "Sections",
    soon: "bientôt",
    toolsTitle: "Outils",
    toolsIntro: [
      "Des outils que j'ai programmés de zéro avec l'aide de l'IA pour m'aider au quotidien dans des tâches d'ingénierie ou administratives. Ils s'ouvrent dans le navigateur, sans installation ni compte. Ce sont des outils open source hébergés sur {github}.",
      "J'ai développé ces outils par curiosité, pour mon apprentissage, et parfois pour répondre à un besoin précis que j'ai eu par le passé. J'ai pris soin de valider ces outils dans plusieurs cas, mais des bugs ont pu subsister. Ces outils sont donc à utiliser avec précaution et je conseille de toujours vérifier les résultats.",
      "N'hésitez pas à communiquer avec moi si vous avez des commentaires et suggestions !"
    ],
    toolCount: n => (n > 1 ? `${n} outils` : "1 outil"),
    code: "Code",
    open: "Ouvrir",
    newWindow: "(s'ouvre dans une nouvelle fenêtre)",
    codeOf: n => `Code source de ${n} sur GitHub`,
    locale: "fr-CA"
  },
  en: {
    pageTitle: {
      outils: "Anthony Chéruel · Tools",
      ressources: "Anthony Chéruel · Resources",
      "simon-willison": "Simon Willison's tools · Anthony Chéruel",
      "aide-memoire": "Math reference sheet · Anthony Chéruel",
      respiro: "Respiro · Anthony Chéruel",
      "photo-rapporto": "Photo Rapporto · Anthony Chéruel",
      "pdfo-comparo": "PDFo Comparo · Anthony Chéruel",
      "pdfo-converto": "PDFo Converto · Anthony Chéruel",
      markdowno: "MarkDownO · Anthony Chéruel"
    },
    skip: "Skip to content",
    navLabel: "Sections",
    soon: "soon",
    toolsTitle: "Tools",
    toolsIntro: [
      "Tools I programmed from scratch with the help of AI to support my day-to-day engineering and administrative work. They open in your browser, with nothing to install and no account. They are open source and hosted on {github}.",
      "I built these tools out of curiosity, to learn, and sometimes to meet a specific need I had in the past. I took care to validate them on several cases, but bugs may remain. Use them with caution, and I recommend always checking the results.",
      "Feel free to reach out if you have comments or suggestions!"
    ],
    toolCount: n => (n > 1 ? `${n} tools` : "1 tool"),
    code: "Code",
    open: "Open",
    newWindow: "(opens in a new window)",
    codeOf: n => `${n} source code on GitHub`,
    locale: "en-CA"
  }
};
