# -*- coding: utf-8 -*-
"""All site content lives here. Every claim on the public site is sourced from documented studio records and listings."""
import json, os

EMAIL = "Desreinstudios@gmail.com"
# Google Search Console HTML tag token. Leave empty until the domain is live,
# then paste the token from Search Console (Settings → Ownership verification → HTML tag)
# as the content= value only, not the whole meta tag. Example: GSC_VERIFICATION = "abc123".
GSC_VERIFICATION = ""
LINKS = {
    "linkedin": "https://www.linkedin.com/in/DrAnujBudhwar",
    "github": "https://github.com/anujbudhwar455-png",
    "instagram": "https://www.instagram.com/dranujbudhwar/",
    "spotify": "https://open.spotify.com/artist/5glVTiE4VPHrj2q1RlDooQ",
    "orcid": "https://orcid.org/0009-0000-3639-3326",
}
LEGAL = [
    ("ClinCalc", "https://anujbudhwar455-png.github.io/clincalc-legal/", "Privacy, terms, medical disclaimer, grievance, account deletion"),
    ("Sagahearth", "https://anujbudhwar455-png.github.io/sagahearth-legal/", "Privacy policy, terms, account deletion"),
    ("Shadow Heist", "https://anujbudhwar455-png.github.io/shadow-heist/", "Privacy policy and terms of service"),
    ("PDF Merger", "https://anujbudhwar455-png.github.io/PDFMerger/", "Privacy policy and terms"),
]

def mail(subject):
    from urllib.parse import quote
    return "mailto:%s?subject=%s" % (EMAIL, quote(subject))

# status keys: test | dev | proto
STATUS = {
    "test": ("Closed testing", "b-test"),
    "dev": ("In development", "b-dev"),
    "proto": ("Prototype", "b-proto"),
}

APPS = [
 dict(id="clincalc", name="ClinCalc: Pharmacy & Med Study", status="test", sub="Android · Kotlin · Firebase", icon="clincalc-icon.webp",
  desc="A study and reference app for pharmacy, medical and nursing students, with clinical calculators, a pharmacy toolkit and an offline drug interaction checker that quotes US FDA label text.",
  facts=["Every calculator displays its formula and published source, so the result can be checked independently.",
         "Oncology tools include BSA dosing, Calvert carboplatin, dose banding, an anthracycline tracker, ANC, MASCC, Khorana, Cairo-Bishop TLS and CTCAE lab grading.",
         "Interaction findings quote the FDA label they come from. The checker works offline.",
         "Metric units by default, with a switch to US units. Free as a guest; signing in removes ads."],
  note="Clinical decision support. Always confirm with the full prescribing information.",
  shots=["clincalc-1.webp","clincalc-2.webp","clincalc-3.webp"],
  links=[("Request tester access", mail("Tester access: ClinCalc"), "btn primary sm"), ("Legal & privacy", LEGAL[0][1], "btn sm")]),
 dict(id="sagahearth", name="Sagahearth", status="test", sub="Android · formerly Loreloom", icon="sagahearth-icon.webp",
  desc="An Android novel-writing studio. Authors can plan a book, keep a Story Bible, draft chapters, run quality checks and export a manuscript. Optional AI assistance runs on the author's own API key.",
  facts=["A Story Bible of lore, world, timeline and characters keeps later chapters consistent.",
         "Novel Doctor flags continuity problems such as point-of-view drift, repeated phrases and broken world rules.",
         "Bring-your-own-key support for Gemini, OpenRouter, DeepSeek or OpenAI. The key stays on the device.",
         "Exports EPUB, DOCX and KDP-ready PDF. Writing stays on the device unless an AI feature is used."],
  shots=["sagahearth-1.webp","sagahearth-2.webp"],
  links=[("Request tester access", mail("Tester access: Sagahearth"), "btn primary sm"), ("Legal & privacy", LEGAL[1][1], "btn sm")]),
 dict(id="shadowheist", name="Shadow Heist", status="test", sub="Android game · Godot", icon="shadowheist-icon.webp",
  desc="A stealth heist game in short levels. Players slip past guards, dogs, cameras and laser grids, take guards down from behind, and crack the vault without being seen.",
  facts=["Sneak, hide and take down guards. Dodge dogs, cameras and lasers.",
         "Power-ups, thief skins and permanent upgrades. Plays offline.",
         "Designed around a large level set, ending in a final vault that is openly labelled impossible.",
         "Free to play, with ads and optional purchases."],
  shots=["shadowheist-1.webp","shadowheist-2.webp","shadowheist-3.webp"],
  links=[("Request tester access", mail("Tester access: Shadow Heist"), "btn primary sm"), ("Legal & privacy", LEGAL[2][1], "btn sm")]),
 dict(id="pdfmerger", name="PDF Merger", status="test", sub="Android utility", icon="pdfmerger-icon.webp",
  desc="Merge and split PDF files on the device. Document contents are not uploaded.",
  facts=["Merge several PDFs into one, or split by pages and ranges.",
         "Recent history, with share or save through the system file picker.",
         "Free with ads. An optional Premium upgrade removes them."],
  shots=["pdfmerger-1.webp"],
  links=[("Request tester access", mail("Tester access: PDF Merger"), "btn primary sm"), ("Legal & privacy", LEGAL[3][1], "btn sm")]),
 dict(id="picscale", name="PicScale: Resize & Compress", status="test", sub="Android utility", icon="picscale-icon.webp",
  desc="Resize, compress and convert photos in batches, and shrink videos. Processing runs on the device; nothing is uploaded.",
  facts=["Set an exact width or height, or keep the original size.",
         "Batch processing: select the photos, set a size, and process."],
  shots=[], links=[("Request tester access", mail("Tester access: PicScale"), "btn primary sm")]),

 dict(id="companion", name="Companion", status="dev", sub="Android · personal AI companion",
  desc="An AI companion for Android. Users choose the model behind it and, with permission, can give it tasks on the phone.",
  facts=["Supported brains include Gemini, OpenAI, Claude, DeepSeek, Groq, xAI, OpenRouter, a local server or an offline model.",
         "Offline speech recognition, a Hindi interface, and voices that work without a network connection.",
         "File creation and device tools such as location, calendar and notifications, always behind permissions."]),
 dict(id="pharmaq", name="PharmaQ", status="dev", sub="Android · GPAT pharmacology MCQs",
  desc="A fully offline MCQ practice app for GPAT pharmacology, with timed mocks, bookmarks, search and a Full Pack unlock through Google Play Billing.",
  facts=["Built in Kotlin and Jetpack Compose, with a local Room database.",
         "Not yet released. Quality-assurance rounds are complete; release is pending final store configuration."]),
 dict(id="pharmalearn", name="PharmaLearn", status="dev", sub="Study notes · B.Pharm to Pharm.D",
  desc="Exam-ready notes mapped to the PCI syllabus for B.Pharm, D.Pharm, M.Pharm and Pharm.D, including typed notes, handwritten-style pages, exam packs and slides for every unit.",
  facts=["References name standard textbooks with edition. Anything uncertain is marked for checking, never invented.",
         "Being produced unit by unit, beginning with B.Pharm."]),

 dict(id="sanviq", name="Sanviq", status="proto", sub="Pharmacy marketplace",
  desc="A multi-shop pharmacy platform: a customer app, a shop app and an admin panel. Prescription orders require approval from the shop's own pharmacist before dispatch."),
 dict(id="nightspire", name="Nightspire Clash", status="proto", sub="3D hero shooter · Godot",
  desc="A dark, rainy, neon hero shooter with AI bots and private room-code matches over a local network."),
 dict(id="gotcha", name="Gotcha Run", status="proto", sub="Platformer · Godot",
  desc="A platformer in which traps resemble safe tiles. Eight worlds and 75 levels, each proven solvable by an automated solver."),
 dict(id="mindforge", name="MindForge", status="proto", sub="Riddle and puzzle engine",
  desc="A modular riddle-game foundation, with core engine, ads and billing modules in place. Levels and content are next."),
]

HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.dirname(os.path.abspath(__file__))
CAT = json.load(open(os.path.join(_DIR, "catalog.json")))
SERIES = CAT["books"]["series"]
FEATURED_BOOKS = ["eternal-bloodline", "archmages-youngest-son", "revenant-knight", "blade-eternal-sky", "void-sovereign-saga"]
TRACKS = CAT["spotify"]["tracks"]
TOTAL_BOOKS = sum(len(s["volumes"]) for s in SERIES)
assert TOTAL_BOOKS == 117, TOTAL_BOOKS

WIDE = [
 dict(title="The Graveborn Emperor", sub="Volume One: A Crown in the Grave", img="graveborn-emperor.webp",
      quote="The flood took the hill first. It tore a century of dust and thorn off a hidden grave and threw a man into the water with the bones."),
 dict(title="The Last Heretic King", sub="Volume One: The Heretic's Reckoning", img="last-heretic-king.webp",
      quote="Cold finds Ilyan before he finds his hands. He is dead. He remembers the bell tower, the hood that smelled of rain, and the question of whether he wished to recant."),
]

# Studio milestones (sourced). Founder education lives in FOUNDER_TIMELINE.
STUDIO_TIMELINE = [
 ("2026", "Music catalogue on Spotify", "Twelve singles released under Anuj Budhwar, in Hindi and English."),
 ("Mar 2026", "Further Kindle titles", "Ascension: The Last Marked (13 March) and Perfect Stranger (18 March) published under the pen name Nyxar Black."),
 ("Oct 2026", "Shadow Heist enters closed testing", "Approved on Google Play for selected testers on 23 October, published under Desrein Studios."),
 ("Nov 2026", "ClinCalc and Sagahearth enter closed testing", "ClinCalc 1.3.9 reached closed testers on 11 November. Loreloom was renamed Sagahearth on 18 November; its closed test opened on 22 November."),
 ("Dec 2026", "Two series going wide", "The Graveborn Emperor and The Last Heretic King are the studio's first book series distributed beyond Kindle Unlimited."),
]

FOUNDER_TIMELINE = [
 ("2019 – 2023", "Bachelor of Pharmacy", "Baba Mastnath University, Rohtak, Haryana. First Division. Subsequently registered as a pharmacist with the Haryana State Pharmacy Council."),
 ("Jun 2026", "Hospital internship begins", "Pharm.D (Post Baccalaureate) internship at NIMS Hospital, Jaipur, running through May 2027."),
 ("Jun – Nov 2026", "Clinical rotations", "Two months each in the Medical Intensive Care Unit, Oncology, and Obstetrics and Gynaecology. Work included medication therapy review, drug utilization evaluation, adverse drug reaction monitoring and dosing verification."),
 ("Sep 2026", "National Pharmacovigilance Week", "Certificate from the 6th National Pharmacovigilance Week, organised by PvPI and the Indian Pharmacopoeia Commission."),
 ("Oct 2026", "ORCID and scoping review", "ORCID iD created on 3 October. Lead author of a scoping review on artificial intelligence in pharmacovigilance, currently in preparation."),
 ("May 2027", "Pharm.D completion (expected)", "Expected completion of the Pharm.D (Post Baccalaureate) and the hospital internship."),
]

CERTS = [
 ("6th National Pharmacovigilance Week", "National Coordination Centre, PvPI, Indian Pharmacopoeia Commission, MoHFW", "Sep 2026"),
 ("NABH Orientation for Aspiring Healthcare Professionals", "Quality Council of India / NABH", "Jul 2026"),
 ("Forensic 26 Workshop", "NIMS School of Forensic Sciences and NIMS Institute of Pharmacy", "Aug 2026"),
 ("PHARMA 360°: From Classroom to Career", "PharmaNexus E-Lecture Series, Sir Dr. M.S. Gosavi College, Nashik", "Sep 2026"),
 ("IPR Strategies for Pharmaceutical Technology Transfer", "NIMS Systems Innovation & Incubation Center", "Jan 2026"),
 ("IDEAthon 3.0 (certificate)", "NIMS Systems Innovation & Incubation Center", "2026"),
]

VALUES = [
 ("Evidence first", "Clinical calculators in ClinCalc show the formula and the published source they come from, so a result can be verified."),
 ("Honest status", "Every product is labelled by where it actually stands: closed testing, in development, or prototype. The studio does not present unreleased work as live."),
 ("On-device privacy", "Utilities such as PDF Merger and PicScale process files on the phone. Document and photo contents are not uploaded to Desrein Studios."),
 ("Decision support, not a substitute", "Medical and pharmacy tools are built for study and clinical decision support. They do not replace the full prescribing information or professional judgment."),
]
