#!/usr/bin/env python3
"""Baut gassi-kompass.ch aus den Dateien in data/ (nur Python-Standardbibliothek).

    python3 build.py                      prüft die Daten und schreibt alle Seiten
    python3 build.py --check              prüft nur, schreibt nichts
    python3 build.py --fehlend            listet fehlende und veraltete Übersetzungen auf
    python3 build.py --pruefsumme DATEI   Prüfsumme einer Originalfassung für das Feld 'original'

Erzeugt werden: index.html, 404.html, sitemap.xml, robots.txt, ueber/, schweiz/,
assets/orte.json, thema/<name>/, <kanton>/ und <kanton>/<gemeinde>/, dazu die französischen Seiten
unter fr-ch/ und die italienischen unter it-ch/, jeweils mit eigener Startseite, schweiz/, thema/
und ueber/. Diese Ausgaben nie von Hand ändern:
Daten in data/ oder dieses Skript anpassen und neu bauen.

Sprachen: Deutsch liegt an der Wurzel (Daten in data/kantone/ und data/gemeinden/), Französisch
unter /fr-ch/ (data/fr-ch/), Italienisch unter /it-ch/ (data/it-ch/). Alle festen Texte stehen
in der Tabelle TEXTE je Sprache.

Originalfassung und Übersetzung: Eine Datei ohne das Feld 'uebersetzt_aus' ist eine Originalfassung,
ihre Texte stammen aus den amtlichen Quellen in ihrer Sprache. Eine Datei mit 'uebersetzt_aus' ist
die Übersetzung der Originalfassung in dieser Sprache. Sie hat denselben Aufbau, dieselben Quellen
und dieselben Zahlen, das prüft pruefe_uebersetzung(). Der Generator ändert nie selbst einen Text.
"""
import unicodedata
import hashlib
import html
import html.parser
import json
import os
import re
import shutil
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SITE = "https://gassi-kompass.ch"
MARKE = ".erzeugt"  # liegt in jedem erzeugten Ordner, damit er beim Neubau ersetzt werden darf

MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]
MON3 = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
TAGE = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
TOENE = {"must", "none", "note", "free"}
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MMTT = re.compile(r"^(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")
RESERVIERT = {"assets", "data", "tests", "tools", "ueber", "schweiz", "thema", "gemeinden", "quellen", "fr-ch", "it-ch", "en"}
RESERVIERT |= {"vergleich"}  # Zwei Kantone vergleichen (seite_vergleich)
RESERVIERT |= {"frage"}  # Frage stellen (seite_frage, Entwurf Chatbot)
VERGLEICH = [("wald", "Leine im Wald"), ("haft", "Haftpflicht"), ("kurs", "Kurs"),
             ("rassen", "Rassen"), ("steuer", "Hundesteuer"), ("anm", "Anmeldung")]
# Sprachen der Seite. Deutsch an der Wurzel, die anderen unter ihrem Präfix. Nicht /fr/: das ist Freiburg.
# Englisch (seit 11. Dezember 2026) ist nie eine Originalfassung: Jede englische Datei ist eine Übersetzung, und eine
# englische Seite entsteht nur, wenn ihre Datei da ist (siehe «Englisch» in handbuch/generator.md).
SPRACHEN = ["de", "fr", "it", "en"]
PRAEFIX = {"de": "", "fr": "/fr-ch", "it": "/it-ch", "en": "/en"}
HTMLLANG = {"de": "de-CH", "fr": "fr-CH", "it": "it-CH", "en": "en"}
OG_LOCALE = {"de": "de_CH", "fr": "fr_CH", "it": "it_CH", "en": "en_GB"}
NUR_UEBERSETZT = {"en"}  # Sprachen ohne Originalfassungen: Es gibt keine amtlichen Quellen in dieser Sprache
# Die sechs Karten jedes Kantons, in dieser Reihenfolge. Die Themenseiten greifen über die Position zu.
KARTEN_TITEL = {
    "de": ["Haftpflicht", "Kurs", "Anmeldung", "Hundesteuer", "Rassen", "Unterwegs"],
    "fr": ["Responsabilité civile", "Cours", "Annonce", "Impôt sur les chiens", "Races", "En promenade"],
    "it": ["Responsabilità civile", "Corso", "Notifica", "Imposta sui cani", "Razze", "A passeggio"],
    "en": ["Liability insurance", "Course", "Registration", "Dog tax", "Breeds", "Out and about"],
}
# Themenseiten unter /thema/<id>/ und in den anderen Sprachen unter /fr-ch/thema/<id>/ und /it-ch/thema/<id>/:
# Vergleich aller Kantone, die es in der Sprache der Seite gibt, erzeugt aus den Kantonsdateien.
# key: Schlüssel in 'vergleich'. karte: Position der Karte in 'karten' (None: Feld 'wald').
# zaehlt: Die Seite nennt, in wie vielen Kantonen ton == must gilt. Bei Hundesteuer und Anmeldung
# drückt 'ton' keine Pflicht aus, dort steht stattdessen der Satz 'sonst'.
# Name, Sätze und Beschreibung jedes Themas stehen je Sprache in TEXTE unter "themen".
# Ein Thema mit 'feld' statt 'key' und 'karte' hat keine Tabelle und zählt nicht: Zuoberst steht die Karte
# des Bundes mit derselben 'id' aus schweiz.json, darunter jeder Kanton, der das Feld hat.
THEMEN = [
    {"id": "leinenpflicht-wald", "key": "wald", "karte": None},
    {"id": "haftpflicht", "key": "haft", "karte": 0, "zaehlt": True},
    {"id": "hundekurs", "key": "kurs", "karte": 1, "zaehlt": True},
    {"id": "rassen", "key": "rassen", "karte": 4, "zaehlt": True},
    {"id": "hundesteuer", "key": "steuer", "karte": 3, "gemeinden": True},
    {"id": "anmeldung", "key": "anm", "karte": 2},
    # feld: Die Seite vergleicht nicht, sie führt je Kanton das wahlweise Feld dieses Namens auf (seite_thema_feld).
    {"id": "vermisst", "feld": "vermisst"},
    {"id": "gewerbe", "feld": "gewerbe"},
    # bund: Das Thema hat nur Karten des Bundes (Block 'themen.<bund>' in schweiz.json), keine Kantone (seite_thema_bund).
    # ruht: Das Thema darf ohne Daten sein und die Karte des Bundes ist wahlweise. Ohne Daten in einer Sprache gibt es dort
    # nichts davon (thema_da). Ein Thema mit 'bund' ruht immer, solange schweiz.json den Block nicht hat.
    {"id": "reisen", "bund": "reisen"},
    {"id": "wild", "feld": "wild", "ruht": True},
    {"id": "aufgabe", "feld": "aufgabe", "ruht": True},
]
# Wahlweise Felder der Kantone mit eigener Themenseite und eigenem Abschnitt auf der Kantonsseite.
FELDER = [t["feld"] for t in THEMEN if t.get("feld")]
# Themen nur des Bundes: Schlüssel unter 'themen' in schweiz.json
BUND_THEMEN = [t["bund"] for t in THEMEN if t.get("bund")]
# Feste Anker der sechs Karten auf der Kantonsseite, nach Position (nicht nach Titel), in jeder Sprache gleich.
# Der Kasten zur Leine im Wald heisst dort "wald". Nur auf der Kantonsseite, sonst stünden sie mehrfach.
KARTEN_ANKER = ["haftpflicht", "kurs", "anmeldung", "hundesteuer", "rassen", "unterwegs"]
# Abschnitt «Neu einen Hund» (#neuer-hund): die Schritte in dieser Reihenfolge, je (Position der Karte, Schlüssel
# in 'vergleich'). None: der Kasten zur Leine im Wald.
# Schlüssel in 'vergleich' je Kartenposition. «Unterwegs» hat keinen, dort steht der 'wert' der Karte.
VERGLEICH_POS = ["haft", "kurs", "anm", "steuer", "rassen", None]
AUFKLAPPEN = '<script src="/assets/aufklappen.js" defer></script>\n'  # Themenseiten: Zeile aus der Adresse aufklappen
MERKEN = '<script src="/assets/merken.js" defer></script>\n'  # Startseite, Kantons- und Gemeindeseiten: gemerkte Orte
FUSS_OFFEN = 6  # Hat eine Seite mehr Quellen, steht die Liste im Fuss zum Aufklappen (am Bildschirm öffnet sie das Skript)
WALD_KURZ = 300  # Gemeindeseite: längere Texte zur Leine im Wald (ohne feste Leinenzeit) stehen zum Aufklappen
NEU_SCHRITTE = [(4, "rassen"), (2, "anm"), (0, "haft"), (1, "kurs"), (3, "steuer"), (None, "wald")]
MIN_LOKAL = 3  # so viele belegte lokale Angaben braucht eine Gemeinde für eine eigene Seite
# Feste Dateien, die nie fehlen dürfen: Domain, Pages-Schalter, Bestätigung für die Google Search Console,
# Schlüssel für IndexNow (tools/indexnow.py) und die Vorschaubilder für geteilte Links (tools/teilbild.js)
FEST = ["CNAME", ".nojekyll", "google49e2be530ce3822a.html", "153c0b46fbcd82162492ea0b2d9f2b72.txt",
        "assets/teilen-de.png", "assets/teilen-fr.png", "assets/teilen-it.png", "assets/teilen-en.png"]
# Kontaktadresse des Projekts, von Joss freigegeben (siehe CLAUDE.md, «Freigaben»). Keine andere Adresse einsetzen.
KONTAKT = "kontakt@gassi-kompass.ch"
# Alle 26 Kantone. Für Kantone ohne Datei in data/kantone/ führt die Seite zu den Regeln des Bundes.
KANTONE_ALLE = [("ag", "Aargau"), ("ar", "Appenzell Ausserrhoden"), ("ai", "Appenzell Innerrhoden"),
                ("bl", "Basel-Landschaft"), ("bs", "Basel-Stadt"), ("be", "Bern"), ("fr", "Freiburg"),
                ("ge", "Genf"), ("gl", "Glarus"), ("gr", "Graubünden"), ("ju", "Jura"), ("lu", "Luzern"),
                ("ne", "Neuenburg"), ("nw", "Nidwalden"), ("ow", "Obwalden"), ("sh", "Schaffhausen"),
                ("sz", "Schwyz"), ("so", "Solothurn"), ("sg", "St. Gallen"), ("ti", "Tessin"),
                ("tg", "Thurgau"), ("ur", "Uri"), ("vd", "Waadt"), ("vs", "Wallis"), ("zg", "Zug"),
                ("zh", "Zürich")]
# Namen der Kantone auf Französisch und Italienisch, für Kantonsraster und Ortssuche dieser Sprachen.
KANTONSNAMEN = {
    "de": dict(KANTONE_ALLE),
    "fr": {"ag": "Argovie", "ar": "Appenzell Rhodes-Extérieures", "ai": "Appenzell Rhodes-Intérieures",
           "bl": "Bâle-Campagne", "bs": "Bâle-Ville", "be": "Berne", "fr": "Fribourg", "ge": "Genève",
           "gl": "Glaris", "gr": "Grisons", "ju": "Jura", "lu": "Lucerne", "ne": "Neuchâtel",
           "nw": "Nidwald", "ow": "Obwald", "sh": "Schaffhouse", "sz": "Schwytz", "so": "Soleure",
           "sg": "Saint-Gall", "ti": "Tessin", "tg": "Thurgovie", "ur": "Uri", "vd": "Vaud",
           "vs": "Valais", "zg": "Zoug", "zh": "Zurich"},
    "it": {"ag": "Argovia", "ar": "Appenzello Esterno", "ai": "Appenzello Interno",
           "bl": "Basilea Campagna", "bs": "Basilea Città", "be": "Berna", "fr": "Friburgo",
           "ge": "Ginevra", "gl": "Glarona", "gr": "Grigioni", "ju": "Giura", "lu": "Lucerna",
           "ne": "Neuchâtel", "nw": "Nidvaldo", "ow": "Obvaldo", "sh": "Sciaffusa", "sz": "Svitto",
           "so": "Soletta", "sg": "San Gallo", "ti": "Ticino", "tg": "Turgovia", "ur": "Uri",
           "vd": "Vaud", "vs": "Vallese", "zg": "Zugo", "zh": "Zurigo"},
    "en": {"ag": "Aargau", "ar": "Appenzell Ausserrhoden", "ai": "Appenzell Innerrhoden",
           "bl": "Basel-Landschaft", "bs": "Basel-Stadt", "be": "Bern", "fr": "Fribourg", "ge": "Geneva",
           "gl": "Glarus", "gr": "Graubünden", "ju": "Jura", "lu": "Lucerne", "ne": "Neuchâtel",
           "nw": "Nidwalden", "ow": "Obwalden", "sh": "Schaffhausen", "sz": "Schwyz", "so": "Solothurn",
           "sg": "St Gallen", "ti": "Ticino", "tg": "Thurgau", "ur": "Uri", "vd": "Vaud", "vs": "Valais",
           "zg": "Zug", "zh": "Zurich"},
}
# Die drei Formen des Kantonsnamens, die die Seiten brauchen. In Originalfassungen stehen sie in der
# Datei (name, im, des). Bei Übersetzungen setzt der Generator sie aus dieser Tabelle ein.
_FR_VOR = {"ag": "d'", "ar": "d'", "ai": "d'", "gr": "des ", "ju": "du ", "ow": "d'", "ti": "du ",
           "ur": "d'", "vs": "du "}
_IT_VOR = {"gr": "dei ", "ju": "del ", "vs": "del ", "ti": ""}


def kantonsformen(lang, kid):
    n = KANTONSNAMEN[lang][kid]
    if lang == "de":
        return {"name": f"Kanton {n}", "im": f"im Kanton {n}", "des": f"des Kantons {n}"}
    if lang == "en":
        return {"name": f"Canton of {n}", "im": f"in the canton of {n}", "des": f"of the canton of {n}"}
    if lang == "fr":
        v = _FR_VOR.get(kid, "de ")
        return {"name": f"Canton {v}{n}", "im": f"dans le canton {v}{n}", "des": f"du canton {v}{n}"}
    v = _IT_VOR.get(kid, "di ")
    return {"name": f"Cantone {v}{n}", "im": f"nel Cantone {v}{n}", "des": f"del Cantone {v}{n}"}


# Reihenfolge der Liste --fehlend: ungefähr nach Einwohnerzahl, damit grosse Kantone zuerst übersetzt werden.
KANTONE_GROESSE = ["zh", "be", "vd", "ag", "sg", "ge", "lu", "ti", "vs", "fr", "bl", "so", "tg", "gr",
                   "bs", "ne", "sz", "zg", "sh", "ju", "ar", "nw", "gl", "ow", "ur", "ai"]
# Übersetzungen: Diese Felder sind in jeder Sprache gleich, alle anderen Texte werden übersetzt.
GLEICH = {"id", "kanton", "kurz", "bfs", "ton", "saison", "ganzjaehrig", "von", "bis", "datum"}
TAUSENDER = re.compile(r"(?<=\d)['’\u00a0\u202f ](?=\d{3}(?!\d))")
# Andere Schreibweisen grosser Orte für die Suche: so getippt (klein, ohne Akzente) -> amtlicher Gemeindename
ANDERE_NAMEN = {
    "genf": "Genève", "geneva": "Genève", "ginevra": "Genève", "neuenburg": "Neuchâtel",
    "freiburg": "Fribourg", "friburgo": "Fribourg", "sitten": "Sion", "siders": "Sierre",
    "delsberg": "Delémont", "pruntrut": "Porrentruy", "martinach": "Martigny", "losanna": "Lausanne",
    "bale": "Basel", "basilea": "Basel", "berne": "Bern", "berna": "Bern", "lucerne": "Luzern",
    "lucerna": "Luzern", "zurigo": "Zürich", "coire": "Chur", "coira": "Chur", "soleure": "Solothurn",
    "soletta": "Solothurn", "saint gall": "St. Gallen", "sankt gallen": "St. Gallen",
    "san gallo": "St. Gallen", "schaffhouse": "Schaffhausen", "sciaffusa": "Schaffhausen",
    "thoune": "Thun", "bienne": "Biel/Bienne", "winterthour": "Winterthur", "bellenz": "Bellinzona",
}

e = html.escape


# ------------------------------------------------------------ Texte je Sprache

# Alle festen Texte der Seiten. Platzhalter in geschweiften Klammern setzt build.py ein.
# Die Texte unter "suche" und "heute" gehen als data-Attribute ins HTML: assets/suche.js und
# assets/heute.js kennen keine Sprache. Dort ersetzt das Skript {n}, {max}, {name} und {j}.
TEXTE = {
    "de": {
        "name": "Deutsch",
        "sprache": {"de": "deutsch", "fr": "französisch", "it": "italienisch", "en": "englisch"},
        "ueb": {"fr": "Übersetzung aus dem Französischen. Die amtlichen Quellen sind auf Französisch.",
                "it": "Übersetzung aus dem Italienischen. Die amtlichen Quellen sind auf Italienisch."},
        "ueb_link": {"fr": "Zur Originalfassung auf Französisch", "it": "Zur Originalfassung auf Italienisch"},
        "durchsicht": "Eine Zusammenfassung dieser Regeln wurde am {datum} {wer} durchgesehen. Spätere Ergänzungen sind nicht Teil dieser Durchsicht. Die Seite ist ein privates Angebot.",
        "ueb_alt": "Die Originalfassung wurde seither geändert und ist aktueller als diese Übersetzung.",
        "monate": MONATE, "mon3": MON3,
        "wochentage": ["Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag"],
        "start": "Start", "pfad": "Pfad", "sprachwahl": "Sprache",
        "teilbild": "Gassi-Kompass: Hunderegeln der Schweiz nach Kanton und Gemeinde",
        "stempel": "Angaben geprüft am {d}",
        "quelle": "Quelle:", "quellen": "Quellen:",
        "sprung": {"label": "Auf dieser Seite", "wald": "Wald", "leine": "Leine und Zutritt", "pflichten": "Pflichten",
                   "neuer-hund": "Neu einen Hund", "vermisst": "Vermisst", "gewerbe": "Beruf", "wild": "Wild und Weide", "aufgabe": "Besondere Aufgabe", "gemeinden": "Gemeinden", "themen": "Themen",
                   "kantone": "Kantone", "quellen": "Quellen"},
        "fuss_recht": "<strong>Keine Rechtsberatung.</strong> Massgebend sind Gesetz, Verordnung und die Schilder vor Ort. Gassi-Kompass ist ein privates Projekt und kein Angebot eines Kantons oder einer Gemeinde.",
        "fuss_fehler": "Stimmt etwas nicht oder fehlt etwas? Schreib an {mail}.",
        "betreff": "Hinweis zu ",
        "fuss_quellen": "Angaben auf dieser Seite geprüft am {d}. Quellen:",
        "fuss_alle": "Alle {n} Quellen anzeigen",
        "fussnav": "Fussnavigation",
        "nav_suche": "Ort oder Stichwort suchen", "nav_schweiz": "Ganze Schweiz", "nav_vergleich": "Kantone im Vergleich",
        "nav_ueber": "Über diese Seite",
        "nav_quellen": "Alle Quellen",
        "qv": {
            "titel": "Amtliche Quellen zu Hunderegeln in der Schweiz: Hundegesetze der Kantone",
            "beschr": "Alle amtlichen Quellen von Gassi-Kompass: Hundegesetze und Verordnungen der Kantone, Reglemente der Gemeinden und Seiten des Bundes, je mit Link und den Seiten, die sie zitieren.",
            "pfad": "Quellen", "h1": "Amtliche Quellen",
            "lede": "Hier stehen alle Quellen, auf die sich die Seiten von Gassi-Kompass stützen, mit Link zur Quelle und zu den Seiten, die sie zitieren. Massgebend ist immer die Quelle selbst.",
            "label": "Quelle suchen", "beispiel": "z. B. Hundegesetz, Winterthur",
            "wahl": "Geltungsbereich", "alle": "Alle", "sort": "Sortieren", "nach_kanton": "Nach Kanton", "nach_name": "Nach Name",
            "bund": "Bund", "kanton": "Kanton", "zitiert": "Zitiert auf", "abgeglichen": "Zuletzt abgeglichen am {d}",
            "s_alle": "{n} Quellen", "s_teil": "{n} von {m} Quellen", "s_eins": "1 von {m} Quellen",
            "g_eins": "1 Quelle", "g_viele": "{n} Quellen",
            "s_keine": "Keine Quelle gefunden. Prüfe die Schreibweise oder wähle «Alle».",
        },
        "kanton_kurz": "Kanton {kurz}",
        "n_gemeinden": ["1 Gemeinde", "{n} Gemeinden"],
        "fakten": ["Kantone", "Gemeinden mit lokalen Regeln", "verlinkte Quellen"],
        "wald_kopf": "Leine im Wald",
        "wald_band": "Leine",
        "wald_gross": "Leinenpflicht im Wald vom {von} bis {bis}",
        "wald_text": "Gilt jedes Jahr {wo}. Ausserhalb dieser Zeit muss dein Hund trotzdem unter Kontrolle bleiben, und Schilder vor Ort gehen vor.",
        "wald_unter": "Markiert: Leinenpflicht im Wald, {von} bis {bis}",
        "wald_aria": "Jahresbalken: Leinenpflicht im Wald vom {von} bis {bis}.",
        "wald_ohne_gross": "Keine feste Leinenzeit im Wald",
        "wald_immer_gross": "Leinenpflicht im Wald das ganze Jahr",
        "wald_immer_unter": "Markiert: Leinenpflicht im Wald, das ganze Jahr",
        "wald_immer_aria": "Jahresbalken: Leinenpflicht im Wald das ganze Jahr.",
        "wald_ohne_unter": "Keine saisonale Leinenpflicht {im}",
        "wald_ohne_aria": "Jahresbalken ohne saisonale Leinenpflicht.",
        "heute": {
            "heute": "heute", "datum": "{wt}, {t} {mon} {j}", "punkt": ".", "erster": "",
            "tage": ["1 Tag", "{n} Tage"], "tagen": ["1 Tag", "{n} Tagen"],
            "in_gross": "Heute Leinenpflicht im Wald",
            "in_text": "Bis {bis} gilt die Leinenpflicht {wo}. ",
            "letzter": "Heute ist der letzte Tag.", "noch": "Noch {n}.",
            "aus_gross": "Heute keine Leinenpflicht im Wald",
            "aus_text": "Die Leinenpflicht {wo} gilt wieder ab {von} {{j}}, also in {{n}}. Bis dahin muss dein Hund trotzdem unter Kontrolle bleiben, und Schilder vor Ort gehen vor.",
        },
        "regeln_h2": "Leine und Zutritt", "leine_chip": "Leine", "leine_h3": "Immer an die Leine",
        "verbot_chip": "Verbot", "verbot_h3": "Kein Zutritt für Hunde",
        "pflichten_h2": "Pflichten für Hundehaltende",
        "umzug": "Umzug in den {name}:",
        "vermisst_h2": "Hund vermisst oder gefunden {im}",
        "gewerbe_h2": "Hunde betreuen und ausbilden als Beruf {im}",
        "gewerbe_bund": "Ab wie vielen Tieren oder Plätzen ein Betreuungsdienst, ein Tierheim oder eine Zucht eine Bewilligung braucht, legt die Tierschutzverordnung des Bundes für die ganze Schweiz fest.",
        "gewerbe_bund_link": "Regeln des Bundes",
        "wild_h2": "Wild und Weidetiere {im}",
        "aufgabe_h2": "Hunde mit besonderer Aufgabe {im}",
        "neu_h2": "Neu einen Hund {im}: die Schritte",
        "neu_p": "Die Punkte dieser Seite in der Reihenfolge, in der sie für dich wichtig werden. Einzelheiten und Quellen öffnet der Link.",
        "neu_wald": "Leine im Wald",
        "blick_wald": "Was {im} im Wald gilt", "kt_alle": "Alle Einzelheiten und Quellen",
        "zum_inhalt": "Zum Inhalt",
        "lokal_h2": "Das gilt zusätzlich {in_ort}", "freilauf": "Freilaufzonen",
        "suche": {
            "lade": "Das Ortsverzeichnis wird geladen.",
            "fehler": "Die Ortssuche lässt sich gerade nicht laden. Wähle unten deinen Kanton.",
            "treffer": "{n} Treffer",
            "viele": "Die ersten {max} von {n} Treffern. Tippe weiter, um einzugrenzen.",
            "kt": "Kanton {name}",
            "gemeinde": "Gemeinde {name}",
            "lokal": "lokale Regeln",
            "kanton": "Regeln des Kantons",
            "bund": "Regeln des Bundes",
            "in-de": "auf Deutsch", "in-fr": "auf Französisch", "in-it": "auf Italienisch", "in-en": "auf Englisch",
            "seiten_h": "Auf den Seiten gefunden",
            "s_lade": "Die Seiten werden durchsucht.",
            "s_eins": "Auf 1 Seite gefunden.", "s_treffer": "Auf {n} Seiten gefunden.",
            "s_viele": "Auf {n} Seiten gefunden, hier die ersten {max}.",
            "nichts": "Nichts gefunden. Prüfe die Schreibweise, versuche ein anderes Wort oder wähle unten deinen Kanton.",
            "s_fehler": "Die Suche auf den Seiten lässt sich gerade nicht laden.",
            "s_kantone": "Steht bei {n} Kantonen",
            "s_ohne": "Zu den übrigen Wörtern steht nichts auf den Seiten.",
        },
        "standort": {"knopf": "Standort verwenden", "satz": "Dein Standort bleibt in deinem Browser.",
            "h": "In deiner Nähe",
            "p": "Die nächsten Orte zu deinem Standort. Der Standort ist ungefähr: Es gilt die Gemeinde, in der du stehst.",
            "lade": "Dein Standort wird bestimmt.", "ok": "Standort gefunden.",
            "weit": "Dein Standort liegt ausserhalb der Schweiz oder ist zu ungenau. Tippe deinen Ort ein.",
            "nein": "Der Standort ist nicht freigegeben. Tippe deinen Ort ein.",
            "fehler": "Der Standort liess sich nicht bestimmen. Tippe deinen Ort ein.", "km": "rund {km}\u00a0km",
            "komma": ","},
        "merken": {"aus": "Ort merken", "an": "Gemerkt", "h": "Meine Orte", "entfernen": "Entfernen",
                   "entfernen_label": "{name} entfernen"},
        "suche_label": "Ort, Postleitzahl oder Stichwort",
        "suche_beispiel": "z. B. Wettingen, 5430 oder Maulkorb",
        "suche_noscript": "Die Suche braucht JavaScript. Ohne JavaScript wählst du unten deinen Kanton.",
        "start_h1": "Was gilt für deinen Hund hier?",
        "start_lede": "Gib deine Gemeinde, deine Postleitzahl oder ein Stichwort wie Hundesteuer ein. Du siehst, was dort gilt: die Regeln des Bundes, deines Kantons und, wo es sie gibt, die lokalen Regeln deiner Gemeinde. Zu jeder Angabe findest du die amtliche Quelle.",
        "start_kt_h2": "Alle 26 Kantone",
        "start_kt_p": "Wähle deinen Kanton. Was der Bund für alle Hunde vorschreibt, steht unter <a href=\"{schweiz}\">Ganze Schweiz</a>{in_sprache}.",
        "start_gm_h2": "Gemeinden mit lokalen Regeln",
        "start_gm_p": "Für diese Gemeinden findest du zusätzlich lokale Angaben, zum Beispiel Hundetaxe, Leinenzonen oder Freilaufzonen. Für alle anderen gelten die Regeln des Kantons.",
        "start_vg_h2": "Kantone vergleichen",
        "start_vg_p": "Jedes Thema Kanton für Kanton, Reisen für die ganze Schweiz. Hilfreich, wenn du umziehst oder wissen willst, wie es anderswo geregelt ist.",
        "vg_kanton": "Kanton",
        "start_titel": "Hunde in der Schweiz: Leinenpflicht, Hundesteuer, Hundegesetze nach Kanton und Gemeinde | Gassi-Kompass",
        "start_beschr": "Gemeinde oder Postleitzahl eingeben und sehen, was für Hunde gilt: Leinenpflicht, Haftpflicht, Kurse und Hundesteuer. Mit amtlicher Quelle zu jeder Angabe.",
        "kt_h1": "Hunderegeln {im}",
        "kt_lede": "Diese Regeln gelten in allen Gemeinden {des}. Gemeinden können zusätzliche Orte mit Leinenpflicht oder Hundeverbot festlegen.",
        "kt_hinweis": "Für diesen Ort haben wir noch keine lokalen Angaben. Auf dieser Seite stehen die Regeln, die im ganzen {name} gelten. Die Gemeinde kann zusätzliche Regeln haben.",
        "kt_gm_h2": "Lokale Regeln {im}",
        "kt_gm_p": "Fehlt deine Gemeinde, gelten die Regeln auf dieser Seite und die Schilder vor Ort.",
        "link_schweiz": "Was zusätzlich in der ganzen Schweiz gilt",
        "kt_themen_h2": "Ein Thema, alle Kantone", "kt_themen_p": "So regeln es die anderen Kantone.",
        "gm_kanton": "Alle Regeln {des}", "gm_weiter_h2": "Weiterlesen",
        "link_suche": "Anderen Ort suchen",
        "kt_titel": "Hunde {im}: Leinenpflicht, Hundesteuer, Hundegesetz | Gassi-Kompass",
        "kt_titel_ohne": "Hunde {im}: Leinenpflicht, Hundesteuer, Kurs, Rassen | Gassi-Kompass",
        "beschr_kopf": "{name}: geprüft am {d}, mit amtlichen Quellen.",
        "gm_h1": "Hunderegeln {in_ort}",
        "gm_weitere": "Weitere Orte {im}", "gm_uebrige": "Übrige Gemeinden",
        "gm_titel": "Hunderegeln {in_ort}: Leinenpflicht, Hundesteuer, Freilauf | Gassi-Kompass",
        "bund": {
            "h1": "Das gilt in der ganzen Schweiz",
            "lede": "Diese Regeln des Bundes gelten in jedem Kanton und in jeder Gemeinde. Leinenpflicht, Haftpflichtversicherung, Rasselisten und Kurse sind je nach Kanton verschieden und stehen auf den Kantonsseiten.",
            "h2": "Pflichten für alle Hundehaltenden",
            "kt_h2": "Dazu kommt dein Kanton",
            "kt_p": "Leinenpflicht, Haftpflicht, Kurse und Rasselisten regelt dein Kanton. Wähle ihn aus.",
            "suche": "Gemeinde oder Postleitzahl suchen",
            "hinweis": "Der Kanton {kanton} hat noch keine eigene Seite. Auf dieser Seite steht, was in der ganzen Schweiz gilt. Kanton und Gemeinde können zusätzliche Regeln haben.",
            "titel": "Hundegesetze in der Schweiz: was der Bund für alle Hunde vorschreibt | Gassi-Kompass",
            "beschr": "Was der Bund für alle Hunde in der Schweiz vorschreibt: Mikrochip, AMICUS, Anmeldung, Hundesteuer, Haltung und verbotene Hilfsmittel. Mit amtlicher Quelle zu jeder Angabe."
        },
        "thema": {
            "h1": "{name}: alle Kantone im Vergleich",
            "titel": "{name}: alle Kantone im Vergleich | Gassi-Kompass",
            "teil": "Diese Seite vergleicht {n} Kantone. Die übrigen findest du weiter unten.",
            "bund": "Was der Bund für alle Hunde vorschreibt, steht unter <a href=\"{schweiz}\">Ganze Schweiz</a>{in_sprache}.",
            "uebersetzt": "Bei Kantonen, in denen Deutsch keine Amtssprache ist, sind die Texte übersetzt. Die amtlichen Quellen sind in der Sprache des Kantons.",
            "ueberblick_h2": "{spalte} nach Kanton",
            "blick": "Auf einen Blick",
            "andere": "Weitere Kantone, auf ihrer Seite in der Sprache des Kantons:",
            "liste_p": "Wähle einen Kanton für Einzelheiten und Quellen. Gemeinden können zusätzliche Regeln haben.",
            "zum_kanton": "Alle Regeln {im}",
            "uebrige": "Die übrigen Kantone, mit allen Regeln auf ihrer Seite:",
            "alle_kt": "Alle Regeln jedes Kantons stehen auf seiner Seite:",
            "weitere_h2": "Weitere Themen",
            "alle": "alle Kantone",
            "wald_zahl": "In {m} der {n} Kantone gilt im Wald eine Leinenpflicht zu festen Daten{zeit}.",
            "wald_zeit": ", überall vom {von} bis {bis}",
            "wald_immer_zahl": " Das ganze Jahr gilt sie in {g} der {n} Kantone.",
            "wald_immer_wert": "Das ganze Jahr",
            "wald_rest": " Bei den übrigen nennt das kantonale Recht keine feste Leinenzeit. Was dort gilt, zum Beispiel Regeln der Gemeinden, steht beim Kanton.",
            "wald_wert": "{von} bis {bis}",
            "wald_text": "Leinenpflicht jedes Jahr {wo}.",
            "wald_ohne": "keine feste Zeit"
        },
        "themen": {
            "leinenpflicht-wald": {
                "name": "Leinenpflicht im Wald",
                "titel": "Leinenpflicht im Wald: alle Kantone der Schweiz im Vergleich | Gassi-Kompass",
                "spalte": "Leine im Wald",
                "kurz": "Wo und von wann bis wann Hunde im Wald an die Leine müssen.",
                "beschr": "Leinenpflicht im Wald in der Schweiz: in welchen Kantonen sie gilt, von wann bis wann und wie weit ab Waldrand. Mit amtlicher Quelle zu jeder Angabe."
            },
            "haftpflicht": {
                "name": "Haftpflichtversicherung für Hunde",
                "titel": "Hundehaftpflicht in der Schweiz: wo sie Pflicht ist, nach Kanton | Gassi-Kompass",
                "spalte": "Haftpflicht",
                "kurz": "Wo die Versicherung Pflicht ist und welche Deckung verlangt wird.",
                "pflicht": "In {m} der {n} Kantone ist eine Haftpflichtversicherung für Hunde vorgeschrieben.",
                "beschr": "Haftpflichtversicherung für Hunde in der Schweiz: in welchen Kantonen sie Pflicht ist und welche Deckung verlangt wird. Mit amtlicher Quelle zu jeder Angabe."
            },
            "hundekurs": {
                "name": "Obligatorische Hundekurse",
                "titel": "Obligatorische Hundekurse in der Schweiz: Kurspflicht nach Kanton | Gassi-Kompass",
                "spalte": "Kurs",
                "kurz": "Wo ein Kurs Pflicht ist, für wen und in welcher Frist.",
                "pflicht": "In {m} der {n} Kantone ist ein Kurs für Hundehaltende vorgeschrieben. Bei den übrigen steht beim Kanton, ob ein Kurs für einzelne Hunde verlangt wird.",
                "beschr": "Hundekurs in der Schweiz: in welchen Kantonen ein Kurs Pflicht ist, für wen und in welcher Frist. Mit amtlicher Quelle zu jeder Angabe."
            },
            "rassen": {
                "name": "Listenhunde und verbotene Hunderassen",
                "titel": "Listenhunde in der Schweiz: verbotene Hunderassen nach Kanton | Gassi-Kompass",
                "spalte": "Rassen",
                "kurz": "Welche Kantone Rassen verbieten oder eine Bewilligung verlangen.",
                "pflicht": "In {m} der {n} Kantone gilt für bestimmte Rassen eine Bewilligungspflicht oder ein Verbot.",
                "beschr": "Listenhunde in der Schweiz: welche Kantone Rassen verbieten oder eine Bewilligung verlangen und welche Rassen betroffen sind. Mit amtlicher Quelle zu jeder Angabe."
            },
            "hundesteuer": {
                "name": "Hundesteuer",
                "titel": "Hundesteuer in der Schweiz: alle Kantone im Vergleich | Gassi-Kompass",
                "spalte": "Hundesteuer",
                "kurz": "Was ein Hund pro Jahr kostet und wer den Betrag festlegt.",
                "sonst": "Je nach Kanton legt der Kanton oder die Gemeinde den Betrag fest.",
                "gem_h2": "Hundesteuer nach Gemeinde",
                "gem_p": "Die Beträge sind nicht direkt vergleichbar: Manche Gemeinden rechnen den Anteil des Kantons ein, andere nicht. Ausnahmen und die Quelle stehen auf der Seite der Gemeinde. Die Liste nennt nur Gemeinden, die hier eine Seite haben.",
                "gem_n": "{n} Gemeinden",
                "beschr": "Hundesteuer in der Schweiz: was ein Hund pro Jahr kostet und wer den Betrag festlegt, Kanton für Kanton. Mit amtlicher Quelle zu jeder Angabe."
            },
            "gewerbe": {
                "name": "Hunde betreuen und ausbilden als Beruf",
                "kurz": "Wann Hundepension, Hundesitting oder Zucht eine Bewilligung brauchen und wo du sie beantragst.",
                "unter": "nach Kanton",
                "h1": "Hunde betreuen und ausbilden als Beruf: Bewilligungen",
                "titel": "Hundepension, Hundesitter, Hundeschule: Bewilligung nach Kanton | Gassi-Kompass",
                "lede": "Was gilt, wenn du gegen Entgelt fremde Hunde betreust, ausführst, ausbildest oder Hunde züchtest: wann es eine Bewilligung braucht und bei welcher Stelle du sie beantragst.",
                "bund_h2": "In der ganzen Schweiz",
                "kt_h2": "Nach Kanton",
                "kt_p": "Wähle einen Kanton für Einzelheiten und Quellen.",
                "beschr": "Hundepension, Hundetagesstätte, Hundesitter und Hundeschule in der Schweiz: wann es eine Bewilligung braucht und wo du sie beantragst. Mit amtlicher Quelle zu jeder Angabe."
            },
            "reisen": {
                "name": "Reisen und Einreise mit Hund",
                "kurz": "Was der Bund für die Einreise in die Schweiz und für Reisen ins Ausland verlangt.",
                "unter": "ganze Schweiz",
                "h1": "Reisen und Einreise mit Hund: was der Bund verlangt",
                "titel": "Mit Hund reisen: Einreise in die Schweiz und Reisen ins Ausland | Gassi-Kompass",
                "lede": "Mit dem Hund über die Grenze: was der Bund für die Einreise in die Schweiz und für Reisen ins Ausland verlangt.",
                "bund_h2": "Regeln des Bundes",
                "ort_p": "Die Einreise regelt der Bund. Bist du mit deinem Hund in der Schweiz unterwegs, gelten dazu die Regeln des Kantons und der Gemeinde, in der du gerade bist, zum Beispiel zur Leine oder zu Hunderassen, die ein Kanton verbietet.",
                "ort_link": "Regeln eines Orts suchen",
                "beschr": "Mit dem Hund über die Grenze: was der Bund für die Einreise in die Schweiz und für Reisen ins Ausland verlangt. Mit amtlichen Quellen."
            },
            "wild": {
                "name": "Hund, Wild und Weidetiere",
                "kurz": "Was gilt, wenn dein Hund Wild begegnet oder ihr an Weiden mit Vieh vorbeikommt.",
                "unter": "nach Kanton",
                "h1": "Hund, Wild und Weidetiere: Regeln nach Kanton",
                "titel": "Hund und Wild, Weiden und Herdenschutzhunde: Regeln nach Kanton | Gassi-Kompass",
                "lede": "Was gilt, wenn dein Hund Wild begegnet oder ihr an Weiden mit Vieh und Herdenschutzhunden vorbeikommt: Schutzgebiete, Wildruhezonen und die Regeln der Kantone.",
                "bund_h2": "In der ganzen Schweiz",
                "kt_h2": "Nach Kanton",
                "kt_p": "Wähle einen Kanton für Einzelheiten und Quellen.",
                "beschr": "Was gilt, wenn dein Hund Wild begegnet oder ihr an Weiden mit Vieh und Herdenschutzhunden vorbeikommt: Schutzgebiete, Wildruhezonen und die Regeln der Kantone. Mit amtlichen Quellen."
            },
            "aufgabe": {
                "name": "Hunde mit besonderer Aufgabe",
                "kurz": "Assistenz-, Dienst-, Rettungs-, Jagd- und Herdenschutzhunde und Hundesport: Ausnahmen und Vorgaben.",
                "unter": "nach Kanton",
                "h1": "Hunde mit besonderer Aufgabe: Ausnahmen und Vorgaben nach Kanton",
                "titel": "Assistenzhund, Diensthund, Jagdhund: Regeln nach Kanton | Gassi-Kompass",
                "lede": "Assistenzhunde, Dienst- und Rettungshunde, Jagdhunde, Herdenschutzhunde und Hundesport: welche Ausnahmen und Vorgaben die Kantone und der Bund kennen.",
                "bund_h2": "In der ganzen Schweiz",
                "kt_h2": "Nach Kanton",
                "kt_p": "Wähle einen Kanton für Einzelheiten und Quellen.",
                "beschr": "Assistenzhunde, Dienst- und Rettungshunde, Jagdhunde, Herdenschutzhunde und Hundesport: welche Ausnahmen und Vorgaben die Kantone und der Bund kennen. Mit amtlichen Quellen."
            },
            "vermisst": {
                "name": "Hund vermisst oder gefunden",
                "kurz": "Wo du einen entlaufenen oder einen gefundenen Hund meldest.",
                "unter": "nach Kanton",
                "h1": "Hund vermisst oder gefunden: wo du es meldest",
                "titel": "Hund vermisst oder gefunden: Meldestellen nach Kanton | Gassi-Kompass",
                "lede": "Wo du einen entlaufenen Hund als vermisst meldest und wem du einen gefundenen Hund melden musst. Die Meldestelle ist je nach Kanton verschieden.",
                "bund_h2": "In der ganzen Schweiz",
                "kt_h2": "Nach Kanton",
                "kt_p": "Wähle einen Kanton für Einzelheiten und Quellen.",
                "beschr": "Hund entlaufen oder gefunden: wo du es in der Schweiz meldest, Kanton für Kanton. Mit amtlicher Quelle zu jeder Angabe."
            },
            "anmeldung": {
                "name": "Hund anmelden",
                "titel": "Hund anmelden: Gemeinde, AMICUS und Fristen in allen Kantonen | Gassi-Kompass",
                "spalte": "Anmeldung",
                "kurz": "Bei welcher Stelle und in welcher Frist du deinen Hund meldest.",
                "sonst": "Wo und in welcher Frist du deinen Hund melden musst, ist je nach Kanton verschieden.",
                "beschr": "Hund anmelden in der Schweiz: bei welcher Stelle und in welcher Frist, Kanton für Kanton. Mit amtlicher Quelle zu jeder Angabe."
            }
        },
        "nf": {
            "h1": "Diese Seite gibt es nicht",
            "lede": "Vielleicht wurde die Adresse geändert. Such deinen Ort gleich hier oder geh zur Startseite.",
            "start": "Zur Startseite",
            "kurz": "Diese Seite gibt es nicht.",
            "titel": "Seite nicht gefunden | Gassi-Kompass"
        },
        "ueber": {
            "h1": "Über Gassi-Kompass",
            "lede": "Gassi-Kompass sammelt die Regeln für Hunde in der Schweiz an einem Ort: pro Kanton und pro Gemeinde, mit der amtlichen Quelle zu jeder Angabe.",
            "teile": [
                ("Woher die Angaben stammen", "Alle Angaben kommen aus amtlichen Quellen: Informationen des Bundes, Gesetze und Verordnungen der Kantone, Merkblätter der Veterinärdienste, Websites und offene Daten der Gemeinden. Wo ein politischer Entscheid nur in den Medien dokumentiert ist, steht das bei der Quelle."),
                ("In welcher Sprache", "Jede Seite ist aus den amtlichen Quellen in einer Amtssprache des Ortes zusammengestellt. In den anderen Sprachen ist sie eine Übersetzung. Das steht oben auf der Seite, mit einem Link zur Originalfassung. Die Namen der Quellen bleiben in der Originalsprache. Auch die Übersetzungen entstehen automatisiert mit KI-Unterstützung, dabei wird jede Zahl mit der Originalfassung verglichen."),
                ("Wie die Ortssuche funktioniert", "Die Suche kennt alle Gemeinden, Ortschaften und Postleitzahlen der Schweiz und ordnet sie dem Kanton zu. Sie zeigt dir die genaueste Seite, die es für deinen Ort schon gibt: die Gemeinde, sonst den Kanton, sonst die Regeln des Bundes. Grundlage ist das {swisstopo}Amtliche Ortschaftenverzeichnis</a>. Quelle: Bundesamt für Landestopografie swisstopo."),
                ("Wie geprüft wird", "Die Angaben werden automatisiert mit KI-Unterstützung zusammengestellt und regelmässig mit den Quellen abgeglichen. Auf jeder Seite steht, wann sie zuletzt geprüft wurde. Eine Gemeinde bekommt erst dann eine eigene Seite, wenn mindestens drei lokale Angaben amtlich belegt sind."),
                ("Gemerkte Orte und Standort", "Gemerkte Orte speichert nur dein Browser auf deinem Gerät, und der Standort wird nur im Browser mit dem Ortsverzeichnis verglichen. Beides sendet die Seite nirgends hin."),
                ("Fehler melden", "Stimmt eine Angabe nicht mehr oder fehlt etwas? Schreib an {mail}. Nenn bitte den Ort und, wenn du sie hast, die amtliche Quelle."),
                ("Was die Seite nicht ist", "Gassi-Kompass ist keine Rechtsberatung und kein Angebot eines Kantons oder einer Gemeinde. Massgebend sind Gesetz, Verordnung und die Schilder vor Ort. Regeln können sich ändern, und Fehler sind möglich. Im Zweifel gilt die verlinkte Quelle."),
            ],
            "schluss": "Gassi-Kompass ist ein privates Projekt aus der Schweiz.",
            "titel": "Über Gassi-Kompass: Quellen und Prüfung",
            "beschr": "Woher die Angaben auf Gassi-Kompass stammen, wie sie geprüft werden und was die Seite nicht ist.",
        },
    },
    "fr": {
        "name": "Français",
        "sprache": {"de": "en allemand", "fr": "en français", "it": "en italien", "en": "en anglais"},
        "ueb": {"de": "Traduction de l'allemand. Les sources officielles sont en allemand.",
                "it": "Traduction de l'italien. Les sources officielles sont en italien."},
        "ueb_link": {"de": "Version originale en allemand", "it": "Version originale en italien"},
        "durchsicht": "Un résumé de ces règles a été relu le {datum} {wer}. Les ajouts ultérieurs ne font pas partie de cette relecture. Ce site est une offre privée.",
        "ueb_alt": "La version originale a été modifiée depuis et est plus récente que cette traduction.",
        "monate": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
                   "septembre", "octobre", "novembre", "décembre"],
        "mon3": ["janv", "févr", "mars", "avr", "mai", "juin", "juil", "août", "sept", "oct", "nov", "déc"],
        "wochentage": ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"],
        "start": "Accueil", "pfad": "Fil d'Ariane", "sprachwahl": "Langue",
        "teilbild": "Gassi-Kompass : les règles pour les chiens en Suisse, par canton et par commune",
        "stempel": "Vérifié le {d}",
        "quelle": "Source :", "quellen": "Sources :",
        "sprung": {"label": "Sur cette page", "wald": "Forêt", "leine": "Laisse et accès", "pflichten": "Obligations",
                   "neuer-hund": "Nouveau chien", "vermisst": "Chien perdu", "gewerbe": "Métier", "wild": "Faune et pâturages", "aufgabe": "Chiens de travail", "gemeinden": "Communes", "themen": "Thèmes",
                   "kantone": "Cantons", "quellen": "Sources"},
        "fuss_recht": "<strong>Pas un conseil juridique.</strong> Font foi la loi, l'ordonnance et la signalisation sur place. Gassi-Kompass est un projet privé et non une offre d'un canton ou d'une commune.",
        "fuss_fehler": "Une erreur ou un oubli ? Écrivez à {mail}.",
        "betreff": "Remarque sur ",
        "fuss_quellen": "Indications de cette page vérifiées le {d}. Sources :",
        "fuss_alle": "Afficher les {n} sources",
        "fussnav": "Navigation de pied de page",
        "nav_suche": "Chercher un lieu ou un mot", "nav_schweiz": "Toute la Suisse",
        "nav_vergleich": "Les cantons en comparaison", "nav_ueber": "À propos",
        "nav_quellen": "Toutes les sources",
        "qv": {
            "titel": "Sources officielles des règles sur les chiens en Suisse : lois cantonales sur les chiens",
            "beschr": "Toutes les sources officielles de Gassi-Kompass : lois et ordonnances cantonales sur les chiens, règlements communaux et pages de la Confédération, avec lien et pages qui les citent.",
            "pfad": "Sources", "h1": "Sources officielles",
            "lede": "Voici toutes les sources sur lesquelles s'appuient les pages de Gassi-Kompass, avec un lien vers la source et vers les pages qui la citent. Seule la source fait foi.",
            "label": "Chercher une source", "beispiel": "p. ex. loi sur les chiens, Sion",
            "wahl": "Champ d'application", "alle": "Toutes", "sort": "Trier", "nach_kanton": "Par canton", "nach_name": "Par nom",
            "bund": "Confédération", "kanton": "Canton", "zitiert": "Citée sur", "abgeglichen": "Dernière vérification le {d}",
            "s_alle": "{n} sources", "s_teil": "{n} sources sur {m}", "s_eins": "1 source sur {m}",
            "g_eins": "1 source", "g_viele": "{n} sources",
            "s_keine": "Aucune source trouvée. Vérifiez l'orthographe ou choisissez « Toutes ».",
        },
        "kanton_kurz": "Canton {kurz}",
        "n_gemeinden": ["1 commune", "{n} communes"],
        "fakten": ["cantons", "communes avec règles locales", "sources citées"],
        "wald_kopf": "Laisse en forêt",
        "wald_band": "Laisse",
        "wald_gross": "Laisse obligatoire en forêt du {von} au {bis}",
        "wald_text": "S'applique chaque année {wo}. En dehors de cette période, votre chien doit tout de même rester sous contrôle, et la signalisation sur place prime.",
        "wald_unter": "En couleur : laisse obligatoire en forêt, du {von} au {bis}",
        "wald_aria": "Barre annuelle : laisse obligatoire en forêt du {von} au {bis}.",
        "wald_ohne_gross": "Pas de période fixe en forêt",
        "wald_immer_gross": "Laisse obligatoire en forêt toute l'année",
        "wald_immer_unter": "En couleur : laisse obligatoire en forêt, toute l'année",
        "wald_immer_aria": "Barre annuelle : laisse obligatoire en forêt toute l'année.",
        "wald_ohne_unter": "Pas de laisse obligatoire saisonnière {im}",
        "wald_ohne_aria": "Barre annuelle sans laisse obligatoire saisonnière.",
        "heute": {
            "heute": "aujourd'hui", "datum": "{wt} {t} {mon} {j}", "punkt": "", "erster": "1er",
            "tage": ["1 jour", "{n} jours"], "tagen": ["1 jour", "{n} jours"],
            "in_gross": "Aujourd'hui, laisse obligatoire en forêt",
            "in_text": "Jusqu'au {bis}, la laisse est obligatoire {wo}. ",
            "letzter": "C'est le dernier jour.", "noch": "Encore {n}.",
            "aus_gross": "Aujourd'hui, pas de laisse obligatoire en forêt",
            "aus_text": "La laisse redevient obligatoire {wo} dès le {von} {{j}}, soit dans {{n}}. D'ici là, votre chien doit tout de même rester sous contrôle, et la signalisation sur place prime.",
        },
        "regeln_h2": "Laisse et accès", "leine_chip": "Laisse", "leine_h3": "Toujours en laisse",
        "verbot_chip": "Interdit", "verbot_h3": "Accès interdit aux chiens",
        "pflichten_h2": "Obligations des détenteurs de chiens",
        "umzug": "Déménagement {im} :",
        "vermisst_h2": "Chien perdu ou trouvé {im}",
        "gewerbe_h2": "Garder et éduquer des chiens à titre professionnel {im}",
        "gewerbe_bund": "C'est l'ordonnance fédérale sur la protection des animaux qui fixe, pour toute la Suisse, à partir de combien d'animaux ou de places un service de garde, un refuge ou un élevage a besoin d'une autorisation.",
        "gewerbe_bund_link": "Règles de la Confédération",
        "wild_h2": "Faune sauvage et pâturages {im}",
        "aufgabe_h2": "Chiens d'assistance, de service et de travail {im}",
        "neu_h2": "Nouveau chien {im} : les étapes",
        "neu_p": "Les points de cette page dans l'ordre où ils deviennent importants pour vous. Le lien ouvre les détails et les sources.",
        "neu_wald": "Laisse en forêt",
        "blick_wald": "Ce qui s'applique en forêt {im}", "kt_alle": "Tous les détails et les sources",
        "zum_inhalt": "Aller au contenu",
        "lokal_h2": "Règles supplémentaires {in_ort}", "freilauf": "Espaces de liberté pour chiens",
        "suche": {
            "lade": "Le répertoire des localités se charge.",
            "fehler": "La recherche ne peut pas être chargée pour l'instant. Choisissez votre canton ci-dessous.",
            "treffer": "Résultats : {n}",
            "viele": "Les {max} premiers résultats sur {n}. Continuez à taper pour préciser.",
            "kt": "{name} (canton)",
            "gemeinde": "commune : {name}",
            "lokal": "règles locales",
            "kanton": "règles du canton",
            "bund": "règles fédérales",
            "in-de": "en allemand", "in-fr": "en français", "in-it": "en italien", "in-en": "en anglais",
            "seiten_h": "Trouvé dans les pages",
            "s_lade": "Recherche dans les pages en cours.",
            "s_eins": "Trouvé sur 1 page.", "s_treffer": "Trouvé sur {n} pages.",
            "s_viele": "Trouvé sur {n} pages, voici les {max} premières.",
            "nichts": "Aucun résultat. Vérifiez l'orthographe, essayez un autre mot ou choisissez votre canton ci-dessous.",
            "s_fehler": "La recherche dans les pages ne peut pas être chargée pour l'instant.",
            "s_kantone": "Mentionné pour {n} cantons",
            "s_ohne": "Rien dans les pages pour les autres mots.",
        },
        "standort": {"knopf": "Utiliser ma position", "satz": "Votre position reste dans votre navigateur.",
            "h": "Près de vous",
            "p": "Les localités les plus proches de votre position. La position est approximative : ce sont les règles de la commune où vous vous trouvez qui s'appliquent.",
            "lade": "Votre position est en cours de détermination.", "ok": "Position trouvée.",
            "weit": "Votre position se trouve hors de Suisse ou est trop imprécise. Saisissez votre localité.",
            "nein": "La position n'est pas autorisée. Saisissez votre localité.",
            "fehler": "La position n'a pas pu être déterminée. Saisissez votre localité.",
            "km": "à environ {km}\u00a0km", "komma": ","},
        "merken": {"aus": "Mémoriser ce lieu", "an": "Mémorisé", "h": "Mes lieux", "entfernen": "Retirer",
                   "entfernen_label": "Retirer {name}"},
        "suche_label": "Localité, code postal ou mot-clé",
        "suche_beispiel": "p. ex. Montreux, 1820 ou muselière",
        "suche_noscript": "La recherche a besoin de JavaScript. Sans JavaScript, choisissez votre canton ci-dessous.",
        "start_h1": "Quelles règles pour votre chien ici ?",
        "start_lede": "Saisissez votre commune, votre code postal ou un mot-clé comme impôt. Vous voyez ce qui s'y applique : les règles fédérales, celles de votre canton et, lorsqu'elles existent, les règles locales de votre commune. Chaque indication renvoie à sa source officielle.",
        "start_kt_h2": "Les 26 cantons",
        "start_kt_p": "Choisissez votre canton. Ce que la Confédération prescrit pour tous les chiens figure sur la page <a href=\"{schweiz}\">Toute la Suisse</a>{in_sprache}.",
        "start_gm_h2": "Communes avec règles locales",
        "start_gm_p": "Pour ces communes, vous trouvez en plus des indications locales, par exemple l'impôt sur les chiens, les lieux où la laisse est obligatoire ou les espaces de liberté. Pour toutes les autres, les règles du canton s'appliquent.",
        "start_vg_h2": "Comparer les cantons",
        "start_vg_p": "Chaque thème, canton par canton, les voyages pour toute la Suisse. Utile si vous déménagez ou si vous voulez savoir comment c'est réglé ailleurs.",
        "vg_kanton": "Canton",
        "start_titel": "Règles pour les chiens en Suisse par canton et par commune | Gassi-Kompass",
        "start_beschr": "Saisissez une commune ou un code postal et voyez ce qui vaut pour les chiens : laisse obligatoire, assurance responsabilité civile, cours et impôt sur les chiens. Avec la source officielle de chaque indication.",
        "kt_h1": "Règles pour les chiens {im}",
        "kt_lede": "Ces règles valent dans toutes les communes {des}. Les communes peuvent désigner d'autres lieux où la laisse est obligatoire ou les chiens interdits.",
        "kt_hinweis": "Nous n'avons pas encore d'indications locales pour ce lieu. Cette page présente les règles valables partout {im}. La commune peut avoir des règles supplémentaires.",
        "kt_gm_h2": "Règles locales {im}",
        "kt_gm_p": "Si votre commune manque, les règles de cette page et la signalisation sur place s'appliquent.",
        "link_schweiz": "Ce qui vaut en plus dans toute la Suisse",
        "kt_themen_h2": "Un thème, tous les cantons", "kt_themen_p": "Voici comment les autres cantons règlent la question.",
        "gm_kanton": "Toutes les règles {des}", "gm_weiter_h2": "Pour aller plus loin",
        "link_suche": "Chercher un autre lieu",
        "kt_titel": "Chiens {im} : laisse obligatoire, impôt, cours, races | Gassi-Kompass",
        "beschr_kopf": "{name} : vérifié le {d}, avec des sources officielles.",
        "gm_h1": "Règles pour les chiens {in_ort}",
        "gm_weitere": "Autres lieux {im}", "gm_uebrige": "Autres communes",
        "gm_titel": "Règles pour les chiens {in_ort} : laisse obligatoire, impôt, espaces de liberté | Gassi-Kompass",
        "bund": {
            "h1": "Ce qui vaut dans toute la Suisse",
            "lede": "Ces règles fédérales valent dans chaque canton et dans chaque commune. La laisse obligatoire, l'assurance responsabilité civile, les listes de races et les cours varient selon le canton et figurent sur les pages des cantons.",
            "h2": "Obligations de tous les détenteurs de chiens",
            "kt_h2": "S'y ajoutent les règles de votre canton",
            "kt_p": "La laisse, l'assurance responsabilité civile, les cours et les listes de races relèvent de votre canton. Choisissez-le.",
            "suche": "Chercher une commune ou un code postal",
            "hinweis": "Le canton {kanton} n'a pas encore sa propre page. Cette page présente ce qui vaut dans toute la Suisse. Le canton et la commune peuvent avoir des règles supplémentaires.",
            "titel": "Règles pour les chiens en Suisse : ce qui vaut dans tous les cantons | Gassi-Kompass",
            "beschr": "Ce que la Confédération prescrit pour tous les chiens en Suisse : puce électronique, AMICUS, annonce, taxe sur les chiens, détention et moyens auxiliaires interdits. Avec la source officielle de chaque indication."
        },
        "thema": {
            "h1": "{name} : tous les cantons en comparaison",
            "titel": "{name} : tous les cantons en comparaison | Gassi-Kompass",
            "teil": "Cette page compare {n} cantons. Les autres figurent plus bas.",
            "bund": "Ce que la Confédération prescrit pour tous les chiens figure sur la page <a href=\"{schweiz}\">Toute la Suisse</a>{in_sprache}.",
            "uebersetzt": "Pour les cantons où le français n'est pas une langue officielle, les textes sont traduits. Les sources officielles sont dans la langue du canton.",
            "ueberblick_h2": "{spalte} par canton",
            "blick": "En bref",
            "andere": "Autres cantons, sur leur page dans la langue du canton :",
            "liste_p": "Choisissez un canton pour les détails et les sources. Les communes peuvent avoir des règles supplémentaires.",
            "zum_kanton": "Toutes les règles {im}",
            "uebrige": "Les autres cantons, avec toutes leurs règles sur leur page :",
            "alle_kt": "Toutes les règles de chaque canton figurent sur sa page :",
            "weitere_h2": "Autres thèmes",
            "alle": "tous les cantons",
            "wald_zahl": "Dans {m} des {n} cantons, la laisse est obligatoire en forêt à des dates fixes{zeit}.",
            "wald_zeit": ", partout du {von} au {bis}",
            "wald_immer_zahl": " Elle vaut toute l'année dans {g} des {n} cantons.",
            "wald_immer_wert": "Toute l'année",
            "wald_rest": " Dans les autres, le droit cantonal ne fixe pas de période. Ce qui s'y applique, par exemple des règles communales, figure sur la page du canton.",
            "wald_wert": "du {von} au {bis}",
            "wald_text": "Laisse obligatoire chaque année {wo}.",
            "wald_ohne": "pas de période"
        },
        "themen": {
            "leinenpflicht-wald": {
                "name": "Laisse obligatoire en forêt",
                "spalte": "Laisse en forêt",
                "kurz": "Où et de quand à quand les chiens doivent être tenus en laisse en forêt.",
                "beschr": "Laisse obligatoire en forêt en Suisse : dans quels cantons elle s'applique, de quand à quand et jusqu'à quelle distance de la lisière. Avec la source officielle de chaque indication."
            },
            "haftpflicht": {
                "name": "Assurance responsabilité civile pour chiens",
                "spalte": "Responsabilité civile",
                "kurz": "Où l'assurance est obligatoire et quelle couverture est exigée.",
                "pflicht": "Dans {m} des {n} cantons, une assurance responsabilité civile pour chiens est obligatoire.",
                "beschr": "Assurance responsabilité civile pour chiens en Suisse : dans quels cantons elle est obligatoire et quelle couverture est exigée. Avec la source officielle de chaque indication."
            },
            "hundekurs": {
                "name": "Cours obligatoires pour détenteurs de chiens",
                "spalte": "Cours",
                "kurz": "Où un cours est obligatoire, pour qui et dans quel délai.",
                "pflicht": "Dans {m} des {n} cantons, un cours est obligatoire pour les détenteurs de chiens. Pour les autres, la page du canton indique si un cours est exigé pour certains chiens.",
                "beschr": "Cours pour chiens en Suisse : dans quels cantons un cours est obligatoire, pour qui et dans quel délai. Avec la source officielle de chaque indication."
            },
            "rassen": {
                "name": "Listes de races et chiens interdits",
                "spalte": "Races",
                "kurz": "Quels cantons interdisent des races ou exigent une autorisation.",
                "pflicht": "Dans {m} des {n} cantons, certaines races sont soumises à autorisation ou interdites.",
                "beschr": "Chiens de races listées en Suisse : quels cantons interdisent des races ou exigent une autorisation, et quelles races sont concernées. Avec la source officielle de chaque indication."
            },
            "hundesteuer": {
                "name": "Impôt sur les chiens",
                "spalte": "Impôt sur les chiens",
                "kurz": "Ce que coûte un chien par an et qui fixe le montant.",
                "sonst": "Selon le canton, le montant est fixé par le canton ou par la commune.",
                "gem_h2": "Impôt sur les chiens par commune",
                "gem_p": "Les montants ne sont pas directement comparables : certaines communes y incluent la part du canton, d'autres non. Les exceptions et la source figurent sur la page de la commune. La liste ne nomme que les communes qui ont une page ici.",
                "gem_n": "{n} communes",
                "beschr": "Impôt sur les chiens en Suisse : ce que coûte un chien par an et qui fixe le montant, canton par canton. Avec la source officielle de chaque indication."
            },
            "gewerbe": {
                "name": "Garder et éduquer des chiens à titre professionnel",
                "kurz": "Quand une pension, la garde de chiens ou l'élevage demandent une autorisation et où la demander.",
                "unter": "par canton",
                "h1": "Garder et éduquer des chiens à titre professionnel : autorisations",
                "titel": "Pension pour chiens, garde, éducation canine : autorisation par canton | Gassi-Kompass",
                "lede": "Ce qui s'applique si vous gardez, promenez ou éduquez des chiens de tiers contre rémunération, ou si vous élevez des chiens : quand il faut une autorisation et à quel service la demander.",
                "bund_h2": "Dans toute la Suisse",
                "kt_h2": "Par canton",
                "kt_p": "Choisissez un canton pour les détails et les sources.",
                "beschr": "Pension pour chiens, garderie, garde de chiens et éducation canine en Suisse : quand il faut une autorisation et où la demander. Avec la source officielle de chaque indication."
            },
            "reisen": {
                "name": "Voyager et entrer en Suisse avec un chien",
                "kurz": "Ce que la Confédération exige pour entrer en Suisse et pour voyager à l'étranger.",
                "unter": "toute la Suisse",
                "h1": "Voyager et entrer en Suisse avec un chien : ce qu'exige la Confédération",
                "titel": "Voyager avec un chien : entrée en Suisse et voyages à l'étranger | Gassi-Kompass",
                "lede": "Passer la frontière avec votre chien : ce que la Confédération exige pour entrer en Suisse et pour voyager à l'étranger.",
                "bund_h2": "Règles de la Confédération",
                "ort_p": "L'entrée en Suisse relève de la Confédération. Pendant votre séjour avec votre chien s'appliquent en plus les règles du canton et de la commune où vous vous trouvez, par exemple sur la laisse ou sur les races de chiens qu'un canton interdit.",
                "ort_link": "Chercher les règles d'un lieu",
                "beschr": "Passer la frontière avec votre chien : ce que la Confédération exige pour entrer en Suisse et pour voyager à l'étranger. Avec des sources officielles."
            },
            "wild": {
                "name": "Chiens, faune sauvage et pâturages",
                "kurz": "Ce qui s'applique si votre chien croise du gibier ou si vous longez des pâturages avec du bétail.",
                "unter": "par canton",
                "h1": "Chiens, faune sauvage et pâturages : règles par canton",
                "titel": "Chien, faune sauvage, pâturages et chiens de protection : règles par canton | Gassi-Kompass",
                "lede": "Ce qui s'applique si votre chien croise du gibier ou si vous longez des pâturages avec du bétail et des chiens de protection des troupeaux : zones protégées, zones de tranquillité pour la faune et règles des cantons.",
                "bund_h2": "Dans toute la Suisse",
                "kt_h2": "Par canton",
                "kt_p": "Choisissez un canton pour les détails et les sources.",
                "beschr": "Ce qui s'applique si votre chien croise du gibier ou si vous longez des pâturages avec du bétail et des chiens de protection des troupeaux : zones protégées, zones de tranquillité pour la faune et règles des cantons. Avec des sources officielles."
            },
            "aufgabe": {
                "name": "Chiens d'assistance, de service et de travail",
                "kurz": "Chiens d'assistance, de service, de sauvetage, de chasse et de protection, sport canin : exceptions et exigences.",
                "unter": "par canton",
                "h1": "Chiens d'assistance, de service et de travail : exceptions et exigences par canton",
                "titel": "Chien d'assistance, chien de service, chien de chasse : règles par canton | Gassi-Kompass",
                "lede": "Chiens d'assistance, chiens de service et de sauvetage, chiens de chasse, chiens de protection des troupeaux et sport canin : les exceptions et exigences que connaissent les cantons et la Confédération.",
                "bund_h2": "Dans toute la Suisse",
                "kt_h2": "Par canton",
                "kt_p": "Choisissez un canton pour les détails et les sources.",
                "beschr": "Chiens d'assistance, chiens de service et de sauvetage, chiens de chasse, chiens de protection des troupeaux et sport canin : les exceptions et exigences que connaissent les cantons et la Confédération. Avec des sources officielles."
            },
            "vermisst": {
                "name": "Chien perdu ou trouvé",
                "kurz": "Où annoncer un chien qui s'est échappé ou un chien trouvé.",
                "unter": "par canton",
                "h1": "Chien perdu ou trouvé : où l'annoncer",
                "titel": "Chien perdu ou trouvé : où l'annoncer, canton par canton | Gassi-Kompass",
                "lede": "Où annoncer la disparition de votre chien et à qui annoncer un chien trouvé. Le service compétent varie selon le canton.",
                "bund_h2": "Dans toute la Suisse",
                "kt_h2": "Par canton",
                "kt_p": "Choisissez un canton pour les détails et les sources.",
                "beschr": "Chien perdu ou trouvé : où l'annoncer en Suisse, canton par canton. Avec la source officielle de chaque indication."
            },
            "anmeldung": {
                "name": "Annoncer son chien",
                "spalte": "Annonce",
                "kurz": "Auprès de quel service et dans quel délai annoncer votre chien.",
                "sonst": "Le service auquel annoncer votre chien et le délai varient selon le canton.",
                "beschr": "Annoncer son chien en Suisse : auprès de quel service et dans quel délai, canton par canton. Avec la source officielle de chaque indication."
            }
        },
        "nf": {
            "h1": "Cette page n'existe pas",
            "lede": "L'adresse a peut-être changé. Cherchez votre lieu ici ou retournez à l'accueil.",
            "start": "Vers l'accueil en français",
            "kurz": "Cette page n'existe pas.",
            "titel": "Page introuvable | Gassi-Kompass"
        },
        "ueber": {
            "h1": "À propos de Gassi-Kompass",
            "lede": "Gassi-Kompass réunit les règles pour les chiens en Suisse en un seul endroit : par canton et par commune, avec la source officielle de chaque indication.",
            "teile": [
                ("D'où viennent les indications", "Toutes les indications proviennent de sources officielles : informations de la Confédération, lois et ordonnances des cantons, aide-mémoire des services vétérinaires, sites et données ouvertes des communes. Lorsqu'une décision politique n'est documentée que dans les médias, la source le précise."),
                ("Dans quelle langue", "Chaque page est rédigée à partir des sources officielles dans une langue officielle du lieu. Dans les autres langues, la page est une traduction. C'est indiqué en haut de la page, avec un lien vers la version originale. Les noms des sources restent dans la langue d'origine. Les traductions sont elles aussi réalisées de manière automatisée avec l'aide de l'IA, et chaque chiffre est comparé à la version originale."),
                ("Comment fonctionne la recherche", "La recherche connaît toutes les communes, localités et codes postaux de Suisse et les rattache au canton. Elle vous montre la page la plus précise qui existe déjà pour votre lieu : la commune, sinon le canton, sinon les règles fédérales. Elle s'appuie sur le {swisstopo}Répertoire officiel des localités</a>. Source : Office fédéral de topographie swisstopo."),
                ("Comment les indications sont vérifiées", "Les indications sont réunies de manière automatisée avec l'aide de l'IA et comparées régulièrement aux sources. Chaque page indique la date de la dernière vérification. Une commune n'obtient sa propre page que si au moins trois indications locales sont attestées par une source officielle."),
                ("Lieux mémorisés et position", "Les lieux mémorisés sont enregistrés uniquement par votre navigateur, sur votre appareil, et votre position est comparée au répertoire des localités uniquement dans le navigateur. Le site n'envoie ni l'un ni l'autre nulle part."),
                ("Signaler une erreur", "Une indication n'est plus exacte ou il manque quelque chose ? Écrivez à {mail}. Indiquez le lieu et, si vous l'avez, la source officielle."),
                ("Ce que le site n'est pas", "Gassi-Kompass n'est ni un conseil juridique ni une offre d'un canton ou d'une commune. Font foi la loi, l'ordonnance et la signalisation sur place. Les règles peuvent changer et des erreurs sont possibles. En cas de doute, la source indiquée fait foi."),
            ],
            "schluss": "Gassi-Kompass est un projet privé de Suisse.",
            "titel": "À propos de Gassi-Kompass : sources et vérification",
            "beschr": "D'où viennent les indications de Gassi-Kompass, comment elles sont vérifiées et ce que le site n'est pas.",
        },
    },
    "it": {
        "name": "Italiano",
        "sprache": {"de": "in tedesco", "fr": "in francese", "it": "in italiano", "en": "in inglese"},
        "ueb": {"de": "Traduzione dal tedesco. Le fonti ufficiali sono in tedesco.",
                "fr": "Traduzione dal francese. Le fonti ufficiali sono in francese."},
        "ueb_link": {"de": "Versione originale in tedesco", "fr": "Versione originale in francese"},
        "durchsicht": "Un riassunto di queste regole è stato esaminato il {datum} {wer}. Le aggiunte successive non fanno parte di questo esame. Questo sito è un'offerta privata.",
        "ueb_alt": "La versione originale è stata modificata nel frattempo ed è più recente di questa traduzione.",
        "monate": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
                   "settembre", "ottobre", "novembre", "dicembre"],
        "mon3": ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"],
        "wochentage": ["domenica", "lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato"],
        "start": "Inizio", "pfad": "Percorso", "sprachwahl": "Lingua",
        "teilbild": "Gassi-Kompass: le regole per i cani in Svizzera, per Cantone e Comune",
        "stempel": "Verificato il {d}",
        "quelle": "Fonte:", "quellen": "Fonti:",
        "sprung": {"label": "In questa pagina", "wald": "Bosco", "leine": "Guinzaglio e accesso", "pflichten": "Obblighi",
                   "neuer-hund": "Nuovo cane", "vermisst": "Cane smarrito", "gewerbe": "Professione", "wild": "Selvaggina e pascoli", "aufgabe": "Cani da lavoro", "gemeinden": "Comuni", "themen": "Temi",
                   "kantone": "Cantoni", "quellen": "Fonti"},
        "fuss_recht": "<strong>Nessuna consulenza legale.</strong> Fanno stato la legge, l'ordinanza e la segnaletica sul posto. Gassi-Kompass è un progetto privato e non un'offerta di un Cantone o di un Comune.",
        "fuss_fehler": "Qualcosa non è corretto o manca? Scrivi a {mail}.",
        "betreff": "Segnalazione su ",
        "fuss_quellen": "Indicazioni di questa pagina verificate il {d}. Fonti:",
        "fuss_alle": "Mostra le {n} fonti",
        "fussnav": "Navigazione a piè di pagina",
        "nav_suche": "Cerca un luogo o una parola", "nav_schweiz": "Tutta la Svizzera",
        "nav_vergleich": "Cantoni a confronto", "nav_ueber": "Informazioni",
        "nav_quellen": "Tutte le fonti",
        "qv": {
            "titel": "Fonti ufficiali sulle regole per i cani in Svizzera: leggi cantonali sui cani",
            "beschr": "Tutte le fonti ufficiali di Gassi-Kompass: leggi e ordinanze cantonali sui cani, regolamenti comunali e pagine della Confederazione, con link e pagine che le citano.",
            "pfad": "Fonti", "h1": "Fonti ufficiali",
            "lede": "Qui trovi tutte le fonti su cui si basano le pagine di Gassi-Kompass, con un link alla fonte e alle pagine che la citano. Fa stato solo la fonte.",
            "label": "Cerca una fonte", "beispiel": "p. es. legge sui cani, Lugano",
            "wahl": "Ambito", "alle": "Tutte", "sort": "Ordina", "nach_kanton": "Per cantone", "nach_name": "Per nome",
            "bund": "Confederazione", "kanton": "Cantone", "zitiert": "Citata in", "abgeglichen": "Ultima verifica il {d}",
            "s_alle": "{n} fonti", "s_teil": "{n} fonti su {m}", "s_eins": "1 fonte su {m}",
            "g_eins": "1 fonte", "g_viele": "{n} fonti",
            "s_keine": "Nessuna fonte trovata. Controlla l'ortografia o scegli «Tutte».",
        },
        "kanton_kurz": "Cantone {kurz}",
        "n_gemeinden": ["1 Comune", "{n} Comuni"],
        "fakten": ["Cantoni", "Comuni con regole locali", "fonti citate"],
        "wald_kopf": "Guinzaglio nel bosco",
        "wald_band": "Guinzaglio",
        "wald_gross": "Obbligo di guinzaglio nel bosco {dal_von} {al_bis}",
        "wald_text": "Vale ogni anno {wo}. Fuori da questo periodo il tuo cane deve comunque restare sotto controllo, e la segnaletica sul posto ha la precedenza.",
        "wald_unter": "Evidenziato: obbligo di guinzaglio nel bosco, {dal_von} {al_bis}",
        "wald_aria": "Barra annuale: obbligo di guinzaglio nel bosco {dal_von} {al_bis}.",
        "wald_ohne_gross": "Nessun periodo fisso nel bosco",
        "wald_immer_gross": "Obbligo di guinzaglio nel bosco tutto l'anno",
        "wald_immer_unter": "Evidenziato: obbligo di guinzaglio nel bosco, tutto l'anno",
        "wald_immer_aria": "Barra annuale: obbligo di guinzaglio nel bosco tutto l'anno.",
        "wald_ohne_unter": "Nessun obbligo stagionale di guinzaglio {im}",
        "wald_ohne_aria": "Barra annuale senza obbligo stagionale di guinzaglio.",
        "heute": {
            "heute": "oggi", "datum": "{wt} {t} {mon} {j}", "punkt": "", "erster": "1°",
            "tage": ["1 giorno", "{n} giorni"], "tagen": ["1 giorno", "{n} giorni"],
            "in_gross": "Oggi obbligo di guinzaglio nel bosco",
            "in_text": "Fino {al_bis} vale l'obbligo di guinzaglio {wo}. ",
            "letzter": "Oggi è l'ultimo giorno.", "noch": "Ancora {n}.",
            "aus_gross": "Oggi nessun obbligo di guinzaglio nel bosco",
            "aus_text": "L'obbligo di guinzaglio {wo} torna a valere {dal_von} {{j}}, cioè tra {{n}}. Fino ad allora il tuo cane deve comunque restare sotto controllo, e la segnaletica sul posto ha la precedenza.",
        },
        "regeln_h2": "Guinzaglio e accesso", "leine_chip": "Guinzaglio", "leine_h3": "Sempre al guinzaglio",
        "verbot_chip": "Divieto", "verbot_h3": "Accesso vietato ai cani",
        "pflichten_h2": "Obblighi per chi detiene un cane",
        "umzug": "Trasloco {im}:",
        "vermisst_h2": "Cane smarrito o trovato {im}",
        "gewerbe_h2": "Custodire ed educare cani per professione {im}",
        "gewerbe_bund": "È l'ordinanza federale sulla protezione degli animali a stabilire, per tutta la Svizzera, da quanti animali o posti un servizio di accudimento, un rifugio o un allevamento ha bisogno di un'autorizzazione.",
        "gewerbe_bund_link": "Regole della Confederazione",
        "wild_h2": "Selvaggina e animali al pascolo {im}",
        "aufgabe_h2": "Cani d'assistenza, di servizio e da lavoro {im}",
        "neu_h2": "Un nuovo cane {im}: i passi",
        "neu_p": "I punti di questa pagina nell'ordine in cui diventano importanti per te. Il link apre dettagli e fonti.",
        "neu_wald": "Guinzaglio nel bosco",
        "blick_wald": "Cosa vale nel bosco {im}", "kt_alle": "Tutti i dettagli e le fonti",
        "zum_inhalt": "Vai al contenuto",
        "lokal_h2": "Regole supplementari {in_ort}", "freilauf": "Aree di svago per cani",
        "suche": {
            "lade": "L'elenco delle località è in caricamento.",
            "fehler": "La ricerca non può essere caricata in questo momento. Scegli il tuo Cantone qui sotto.",
            "treffer": "Risultati: {n}",
            "viele": "I primi {max} risultati su {n}. Continua a scrivere per restringere.",
            "kt": "{name} (Cantone)",
            "gemeinde": "Comune di {name}",
            "lokal": "regole locali",
            "kanton": "regole del Cantone",
            "bund": "regole federali",
            "in-de": "in tedesco", "in-fr": "in francese", "in-it": "in italiano", "in-en": "in inglese",
            "seiten_h": "Trovato nelle pagine",
            "s_lade": "Ricerca nelle pagine in corso.",
            "s_eins": "Trovato in 1 pagina.", "s_treffer": "Trovato in {n} pagine.",
            "s_viele": "Trovato in {n} pagine, ecco le prime {max}.",
            "nichts": "Nessun risultato. Controlla l'ortografia, prova un'altra parola o scegli il tuo Cantone qui sotto.",
            "s_fehler": "La ricerca nelle pagine non può essere caricata in questo momento.",
            "s_kantone": "Citato per {n} Cantoni",
            "s_ohne": "Nulla nelle pagine per le altre parole.",
        },
        "standort": {"knopf": "Usa la mia posizione", "satz": "La tua posizione resta nel tuo browser.",
            "h": "Vicino a te",
            "p": "I luoghi più vicini alla tua posizione. La posizione è approssimativa: valgono le regole del Comune in cui ti trovi.",
            "lade": "Sto determinando la tua posizione.", "ok": "Posizione trovata.",
            "weit": "La tua posizione è fuori dalla Svizzera o troppo imprecisa. Digita il tuo luogo.",
            "nein": "La posizione non è autorizzata. Digita il tuo luogo.",
            "fehler": "Non è stato possibile determinare la posizione. Digita il tuo luogo.",
            "km": "a circa {km}\u00a0km", "komma": ","},
        "merken": {"aus": "Salva questo luogo", "an": "Salvato", "h": "I miei luoghi", "entfernen": "Rimuovi",
                   "entfernen_label": "Rimuovi {name}"},
        "suche_label": "Luogo, numero postale o parola chiave",
        "suche_beispiel": "p. es. Mendrisio, 6850 o museruola",
        "suche_noscript": "La ricerca ha bisogno di JavaScript. Senza JavaScript scegli il tuo Cantone qui sotto.",
        "start_h1": "Cosa vale qui per il tuo cane?",
        "start_lede": "Inserisci il tuo Comune, il numero postale di avviamento o una parola chiave come imposta. Vedi cosa vale lì: le regole federali, quelle del tuo Cantone e, dove esistono, le regole locali del tuo Comune. Per ogni indicazione trovi la fonte ufficiale.",
        "start_kt_h2": "Tutti i 26 Cantoni",
        "start_kt_p": "Scegli il tuo Cantone. Cosa prescrive la Confederazione per tutti i cani si trova sulla pagina <a href=\"{schweiz}\">Tutta la Svizzera</a>{in_sprache}.",
        "start_gm_h2": "Comuni con regole locali",
        "start_gm_p": "Per questi Comuni trovi anche indicazioni locali, per esempio l'imposta sui cani, i luoghi con obbligo di guinzaglio o le aree di svago per cani. Per tutti gli altri valgono le regole del Cantone.",
        "start_vg_h2": "Confrontare i Cantoni",
        "start_vg_p": "Ogni tema, Cantone per Cantone, i viaggi per tutta la Svizzera. Utile se ti trasferisci o vuoi sapere com'è regolato altrove.",
        "vg_kanton": "Cantone",
        "start_titel": "Regole per i cani in Svizzera per Cantone e Comune | Gassi-Kompass",
        "start_beschr": "Inserisci un Comune o un numero postale di avviamento e vedi cosa vale per i cani: obbligo di guinzaglio, responsabilità civile, corsi e imposta sui cani. Con la fonte ufficiale per ogni indicazione.",
        "kt_h1": "Regole per i cani {im}",
        "kt_lede": "Queste regole valgono in tutti i Comuni {des}. I Comuni possono stabilire altri luoghi con obbligo di guinzaglio o divieto per i cani.",
        "kt_hinweis": "Per questo luogo non abbiamo ancora indicazioni locali. Questa pagina riporta le regole che valgono ovunque {im}. Il Comune può avere regole supplementari.",
        "kt_gm_h2": "Regole locali {im}",
        "kt_gm_p": "Se il tuo Comune manca, valgono le regole di questa pagina e la segnaletica sul posto.",
        "link_schweiz": "Cosa vale in più in tutta la Svizzera",
        "kt_themen_h2": "Un tema, tutti i Cantoni", "kt_themen_p": "Ecco come lo regolano gli altri Cantoni.",
        "gm_kanton": "Tutte le regole {des}", "gm_weiter_h2": "Per saperne di più",
        "link_suche": "Cerca un altro luogo",
        "kt_titel": "Cani {im}: obbligo di guinzaglio, imposta, corsi, razze | Gassi-Kompass",
        "beschr_kopf": "{name}: verificato il {d}, con fonti ufficiali.",
        "gm_h1": "Regole per i cani {in_ort}",
        "gm_weitere": "Altri luoghi {im}", "gm_uebrige": "Altri Comuni",
        "gm_titel": "Regole per i cani {in_ort}: obbligo di guinzaglio, imposta, aree per cani | Gassi-Kompass",
        "bund": {
            "h1": "Cosa vale in tutta la Svizzera",
            "lede": "Queste regole federali valgono in ogni Cantone e in ogni Comune. L'obbligo di guinzaglio, l'assicurazione di responsabilità civile, gli elenchi di razze e i corsi cambiano da Cantone a Cantone e si trovano sulle pagine dei Cantoni.",
            "h2": "Obblighi per tutti i detentori di cani",
            "kt_h2": "Si aggiungono le regole del tuo Cantone",
            "kt_p": "Guinzaglio, responsabilità civile, corsi ed elenchi di razze sono regolati dal tuo Cantone. Sceglilo.",
            "suche": "Cerca un Comune o un numero postale di avviamento",
            "hinweis": "Il Cantone {kanton} non ha ancora una pagina propria. Questa pagina riporta ciò che vale in tutta la Svizzera. Il Cantone e il Comune possono avere regole supplementari.",
            "titel": "Regole per i cani in Svizzera: cosa vale in tutti i Cantoni | Gassi-Kompass",
            "beschr": "Cosa prescrive la Confederazione per tutti i cani in Svizzera: microchip, AMICUS, notifica, imposta sui cani, detenzione e mezzi ausiliari vietati. Con la fonte ufficiale per ogni indicazione."
        },
        "thema": {
            "h1": "{name}: tutti i Cantoni a confronto",
            "titel": "{name}: tutti i Cantoni a confronto | Gassi-Kompass",
            "teil": "Questa pagina confronta {n} Cantoni. Gli altri si trovano più in basso.",
            "bund": "Cosa prescrive la Confederazione per tutti i cani si trova sulla pagina <a href=\"{schweiz}\">Tutta la Svizzera</a>{in_sprache}.",
            "uebersetzt": "Per i Cantoni in cui l'italiano non è lingua ufficiale, i testi sono tradotti. Le fonti ufficiali sono nella lingua del Cantone.",
            "ueberblick_h2": "{spalte} per Cantone",
            "blick": "In breve",
            "andere": "Altri Cantoni, sulla loro pagina nella lingua del Cantone:",
            "liste_p": "Scegli un Cantone per i dettagli e le fonti. I Comuni possono avere regole supplementari.",
            "zum_kanton": "Tutte le regole {im}",
            "uebrige": "Gli altri Cantoni, con tutte le regole sulla loro pagina:",
            "alle_kt": "Tutte le regole di ogni Cantone sono sulla sua pagina:",
            "weitere_h2": "Altri temi",
            "alle": "tutti i Cantoni",
            "wald_zahl": "In {m} dei {n} Cantoni vale nel bosco un obbligo di guinzaglio a date fisse{zeit}.",
            "wald_zeit": ", ovunque {dal_von} {al_bis}",
            "wald_immer_zahl": " Vale tutto l'anno in {g} dei {n} Cantoni.",
            "wald_immer_wert": "Tutto l'anno",
            "wald_rest": " Negli altri il diritto cantonale non fissa un periodo. Ciò che vale lì, per esempio regole comunali, si trova sulla pagina del Cantone.",
            "wald_wert": "{dal_von} {al_bis}",
            "wald_text": "Obbligo di guinzaglio ogni anno {wo}.",
            "wald_ohne": "nessun periodo"
        },
        "themen": {
            "leinenpflicht-wald": {
                "name": "Obbligo di guinzaglio nel bosco",
                "spalte": "Guinzaglio nel bosco",
                "kurz": "Dove e da quando a quando i cani vanno tenuti al guinzaglio nel bosco.",
                "beschr": "Obbligo di guinzaglio nel bosco in Svizzera: in quali Cantoni vale, da quando a quando e fino a che distanza dal margine del bosco. Con la fonte ufficiale per ogni indicazione."
            },
            "haftpflicht": {
                "name": "Assicurazione di responsabilità civile per cani",
                "spalte": "Responsabilità civile",
                "kurz": "Dove l'assicurazione è obbligatoria e quale copertura è richiesta.",
                "pflicht": "In {m} dei {n} Cantoni è obbligatoria un'assicurazione di responsabilità civile per i cani.",
                "beschr": "Assicurazione di responsabilità civile per cani in Svizzera: in quali Cantoni è obbligatoria e quale copertura è richiesta. Con la fonte ufficiale per ogni indicazione."
            },
            "hundekurs": {
                "name": "Corsi obbligatori per chi detiene un cane",
                "spalte": "Corso",
                "kurz": "Dove un corso è obbligatorio, per chi ed entro quale termine.",
                "pflicht": "In {m} dei {n} Cantoni è obbligatorio un corso per chi detiene un cane. Per gli altri, la pagina del Cantone indica se un corso è richiesto per singoli cani.",
                "beschr": "Corsi per cani in Svizzera: in quali Cantoni un corso è obbligatorio, per chi ed entro quale termine. Con la fonte ufficiale per ogni indicazione."
            },
            "rassen": {
                "name": "Elenchi di razze e cani vietati",
                "spalte": "Razze",
                "kurz": "Quali Cantoni vietano alcune razze o richiedono un'autorizzazione.",
                "pflicht": "In {m} dei {n} Cantoni alcune razze sono soggette ad autorizzazione o vietate.",
                "beschr": "Razze soggette a restrizioni in Svizzera: quali Cantoni vietano alcune razze o richiedono un'autorizzazione e quali razze sono interessate. Con la fonte ufficiale per ogni indicazione."
            },
            "hundesteuer": {
                "name": "Imposta sui cani",
                "spalte": "Imposta sui cani",
                "kurz": "Quanto costa un cane all'anno e chi fissa l'importo.",
                "sonst": "A seconda del Cantone, l'importo è fissato dal Cantone o dal Comune.",
                "gem_h2": "Imposta sui cani per Comune",
                "gem_p": "Gli importi non sono direttamente confrontabili: alcuni Comuni includono la quota del Cantone, altri no. Le eccezioni e la fonte si trovano nella pagina del Comune. L'elenco cita solo i Comuni che hanno una pagina qui.",
                "gem_n": "{n} Comuni",
                "beschr": "Imposta sui cani in Svizzera: quanto costa un cane all'anno e chi fissa l'importo, Cantone per Cantone. Con la fonte ufficiale per ogni indicazione."
            },
            "gewerbe": {
                "name": "Custodire ed educare cani per professione",
                "kurz": "Quando pensione, custodia di cani o allevamento richiedono un'autorizzazione e dove chiederla.",
                "unter": "per Cantone",
                "h1": "Custodire ed educare cani per professione: autorizzazioni",
                "titel": "Pensione per cani, dog sitter, educazione cinofila: autorizzazione per Cantone | Gassi-Kompass",
                "lede": "Cosa vale se custodisci, porti a passeggio o educhi cani di terzi dietro compenso, o se allevi cani: quando serve un'autorizzazione e a quale servizio chiederla.",
                "bund_h2": "In tutta la Svizzera",
                "kt_h2": "Per Cantone",
                "kt_p": "Scegli un Cantone per i dettagli e le fonti.",
                "beschr": "Pensione per cani, asilo, dog sitter ed educazione cinofila in Svizzera: quando serve un'autorizzazione e dove chiederla. Con la fonte ufficiale per ogni indicazione."
            },
            "reisen": {
                "name": "Viaggiare ed entrare in Svizzera con il cane",
                "kurz": "Cosa chiede la Confederazione per entrare in Svizzera e per viaggiare all'estero.",
                "unter": "tutta la Svizzera",
                "h1": "Viaggiare ed entrare in Svizzera con il cane: cosa chiede la Confederazione",
                "titel": "Viaggiare con il cane: entrata in Svizzera e viaggi all'estero | Gassi-Kompass",
                "lede": "Attraversare il confine con il cane: cosa chiede la Confederazione per entrare in Svizzera e per viaggiare all'estero.",
                "bund_h2": "Regole della Confederazione",
                "ort_p": "L'entrata in Svizzera è regolata dalla Confederazione. Durante il soggiorno con il tuo cane valgono inoltre le regole del Cantone e del Comune in cui ti trovi, per esempio sul guinzaglio o sulle razze di cani che un Cantone vieta.",
                "ort_link": "Cerca le regole di un luogo",
                "beschr": "Attraversare il confine con il cane: cosa chiede la Confederazione per entrare in Svizzera e per viaggiare all'estero. Con fonti ufficiali."
            },
            "wild": {
                "name": "Cani, selvaggina e pascoli",
                "kurz": "Cosa vale se il tuo cane incontra selvaggina o se passate vicino a pascoli con bestiame.",
                "unter": "per Cantone",
                "h1": "Cani, selvaggina e pascoli: regole per Cantone",
                "titel": "Cane, selvaggina, pascoli e cani da protezione: regole per Cantone | Gassi-Kompass",
                "lede": "Cosa vale se il tuo cane incontra selvaggina o se passate vicino a pascoli con bestiame e cani da protezione del bestiame: zone protette, zone di tranquillità per la fauna e regole dei Cantoni.",
                "bund_h2": "In tutta la Svizzera",
                "kt_h2": "Per Cantone",
                "kt_p": "Scegli un Cantone per i dettagli e le fonti.",
                "beschr": "Cosa vale se il tuo cane incontra selvaggina o se passate vicino a pascoli con bestiame e cani da protezione del bestiame: zone protette, zone di tranquillità per la fauna e regole dei Cantoni. Con fonti ufficiali."
            },
            "aufgabe": {
                "name": "Cani d'assistenza, di servizio e da lavoro",
                "kurz": "Cani d'assistenza, di servizio, di salvataggio, da caccia e da protezione, sport cinofilo: eccezioni e requisiti.",
                "unter": "per Cantone",
                "h1": "Cani d'assistenza, di servizio e da lavoro: eccezioni e requisiti per Cantone",
                "titel": "Cane d'assistenza, cane di servizio, cane da caccia: regole per Cantone | Gassi-Kompass",
                "lede": "Cani d'assistenza, cani di servizio e di salvataggio, cani da caccia, cani da protezione del bestiame e sport cinofilo: quali eccezioni e requisiti prevedono i Cantoni e la Confederazione.",
                "bund_h2": "In tutta la Svizzera",
                "kt_h2": "Per Cantone",
                "kt_p": "Scegli un Cantone per i dettagli e le fonti.",
                "beschr": "Cani d'assistenza, cani di servizio e di salvataggio, cani da caccia, cani da protezione del bestiame e sport cinofilo: quali eccezioni e requisiti prevedono i Cantoni e la Confederazione. Con fonti ufficiali."
            },
            "vermisst": {
                "name": "Cane smarrito o trovato",
                "kurz": "Dove segnalare un cane scappato o un cane trovato.",
                "unter": "per Cantone",
                "h1": "Cane smarrito o trovato: dove segnalarlo",
                "titel": "Cane smarrito o trovato: dove segnalarlo, Cantone per Cantone | Gassi-Kompass",
                "lede": "Dove segnalare la scomparsa del tuo cane e a chi annunciare un cane trovato. Il servizio competente cambia da Cantone a Cantone.",
                "bund_h2": "In tutta la Svizzera",
                "kt_h2": "Per Cantone",
                "kt_p": "Scegli un Cantone per i dettagli e le fonti.",
                "beschr": "Cane smarrito o trovato: dove segnalarlo in Svizzera, Cantone per Cantone. Con la fonte ufficiale per ogni indicazione."
            },
            "anmeldung": {
                "name": "Notificare il cane",
                "spalte": "Notifica",
                "kurz": "Presso quale ufficio ed entro quale termine notificare il tuo cane.",
                "sonst": "L'ufficio a cui notificare il cane e il termine variano a seconda del Cantone.",
                "beschr": "Notificare il cane in Svizzera: presso quale ufficio ed entro quale termine, Cantone per Cantone. Con la fonte ufficiale per ogni indicazione."
            }
        },
        "nf": {
            "h1": "Questa pagina non esiste",
            "lede": "Forse l'indirizzo è cambiato. Cerca il tuo luogo qui o torna alla pagina iniziale.",
            "start": "Alla pagina iniziale in italiano",
            "kurz": "Questa pagina non esiste.",
            "titel": "Pagina non trovata | Gassi-Kompass"
        },
        "ueber": {
            "h1": "Informazioni su Gassi-Kompass",
            "lede": "Gassi-Kompass raccoglie in un unico posto le regole per i cani in Svizzera: per Cantone e per Comune, con la fonte ufficiale per ogni indicazione.",
            "teile": [
                ("Da dove vengono le indicazioni", "Tutte le indicazioni provengono da fonti ufficiali: informazioni della Confederazione, leggi e ordinanze dei Cantoni, promemoria dei servizi veterinari, siti e dati aperti dei Comuni. Se una decisione politica è documentata solo dai media, la fonte lo indica."),
                ("In quale lingua", "Ogni pagina è redatta a partire dalle fonti ufficiali in una lingua ufficiale del luogo. Nelle altre lingue la pagina è una traduzione. È indicato in cima alla pagina, con un link alla versione originale. I nomi delle fonti restano nella lingua d'origine. Anche le traduzioni sono realizzate in modo automatizzato con il supporto dell'IA, e ogni cifra viene confrontata con la versione originale."),
                ("Come funziona la ricerca", "La ricerca conosce tutti i Comuni, le località e i numeri postali di avviamento della Svizzera e li attribuisce al Cantone. Ti mostra la pagina più precisa che esiste già per il tuo luogo: il Comune, altrimenti il Cantone, altrimenti le regole federali. Si basa sull'{swisstopo}Elenco ufficiale delle località</a>. Fonte: Ufficio federale di topografia swisstopo."),
                ("Come si verifica", "Le indicazioni sono raccolte in modo automatizzato con il supporto dell'IA e confrontate regolarmente con le fonti. Su ogni pagina trovi la data dell'ultima verifica. Un Comune riceve una pagina propria solo se almeno tre indicazioni locali sono attestate da una fonte ufficiale."),
                ("Luoghi salvati e posizione", "I luoghi salvati li conserva solo il tuo browser, sul tuo dispositivo, e la posizione viene confrontata con l'elenco delle località solo nel browser. Il sito non invia né gli uni né l'altra da nessuna parte."),
                ("Segnalare un errore", "Un'indicazione non è più corretta o manca qualcosa? Scrivi a {mail}. Indica il luogo e, se l'hai, la fonte ufficiale."),
                ("Cosa non è questo sito", "Gassi-Kompass non è una consulenza legale né un'offerta di un Cantone o di un Comune. Fanno stato la legge, l'ordinanza e la segnaletica sul posto. Le regole possono cambiare e gli errori sono possibili. In caso di dubbio vale la fonte indicata."),
            ],
            "schluss": "Gassi-Kompass è un progetto privato dalla Svizzera.",
            "titel": "Informazioni su Gassi-Kompass: fonti e verifica",
            "beschr": "Da dove vengono le indicazioni di Gassi-Kompass, come sono verificate e cosa non è questo sito.",
        },
    },
}

# Karte der Hundezonen (seit 27. November 2026): Flächen aus einem amtlichen Geodatensatz, eine Datei je Gemeinde
# unter data/geo/<kt>-<gemeinde>.json. Sie entsteht mit tools/hundezonen.py. ZONEN_ART sagt, was die Zonennummern
# des Datensatzes bedeuten (Stadt Zürich: 1 Hundeverbot, 3 Leinenpflicht, 7 Freilaufzone, 8 Leinenpflicht 10 bis 22 Uhr,
# 9 Leinenpflicht 1. April bis 30. September, 12 beides zusammen). Die Texte der Seite gehören zur Tabelle TEXTE.
ZONEN_ART = {7: "frei", 3: "leine", 8: "leine", 9: "leine", 12: "leine", 1: "verbot"}
GEO = {}  # {"zh-zuerich": Daten der Datei}, gesetzt in main()

TEXTE["de"]["karte"] = {
    "pfad": "Karte",
    "h1": "Karte der Hundezonen {in_ort}",
    "titel": "Karte der Hundezonen {in_ort}: Freilaufzonen, Leinenpflicht, Hundeverbot | Gassi-Kompass",
    "beschr": "Wo Hunde {in_ort} frei laufen dürfen, wo Leinenpflicht gilt und wo sie keinen Zutritt haben: {n} Flächen aus dem amtlichen Datensatz auf der Karte, auf Wunsch mit deinem Standort.",
    "lede": "Wo dein Hund frei laufen darf, wo er an die Leine muss und wo er keinen Zutritt hat. Die Karte zeigt die {n} Flächen aus dem Datensatz der Stadt, Stand {stand}.",
    "h2": "Hundezonen auf der Karte",
    "wahl": "Auf der Karte zeigen",
    "anzahl": {"frei": "{n} Freilaufzonen", "leine": "{n} Flächen mit Leinenpflicht", "verbot": "{n} Flächen mit Hundeverbot"},
    "einwilligung": "Die Karte lädt Kartenbilder vom Bundesamt für Landestopografie swisstopo. Dessen Server erfährt dabei deine IP-Adresse. Bis du die Karte lädst, ruft diese Seite nichts von fremden Servern ab.",
    "laden": "Karte laden",
    "ohne_js": "Die Karte braucht JavaScript. Die Freilaufzonen und die Orte mit Leinenpflicht stehen als Liste auf der Seite «{seite}».",
    "standort_hinweis": "Dein Standort bleibt in deinem Browser. Die Seite speichert und sendet ihn nicht.",
    "nachweis": "Kartenbild: © swisstopo. Hundezonen: Datensatz der Stadt, Stand {stand}.",
    "h2_frei": "Freilaufzonen {in_ort}",
    "frei_p": "Tippe auf einen Namen, und die Karte zeigt die Zone.",
    "h2_lesen": "So liest du die Karte",
    "h3_farben": "Farben und Linien",
    "farben": [("frei", "Grün: Freilaufzone. Hunde dürfen hier frei laufen."),
               ("leine", "Rost mit durchgezogener Linie: Leinenpflicht das ganze Jahr."),
               ("zeit", "Rost mit gestrichelter Linie: Leinenpflicht zu bestimmten Zeiten. Welche, steht beim Antippen."),
               ("verbot", "Dunkel: Hundeverbot. Hunde haben hier keinen Zutritt.")],
    "h3_grenzen": "Was die Karte nicht zeigt",
    "grenzen": ["Die Leinenpflicht im Wald und die übrigen Regeln des Kantons. Sie gelten zusätzlich.",
                "Verfügungen, die neuer sind als der Datensatz (Stand {stand}).",
                "Den genauen Verlauf: Die Umrisse sind auf rund 1 Meter vereinfacht. Vor Ort gelten die Tafeln an den Zugängen."],
    "zurueck": "Alle Hunderegeln {in_ort}",
    "link": "Karte der Hundezonen {in_ort}",
    "liste": {
        "h2": "Alle Hundezonen {in_ort} als Liste",
        "p": "Die Liste zeigt nur die {n} Flächen aus dem Datensatz der Stadt und braucht die Karte nicht. Die Leinenpflicht im Wald und die übrigen Regeln {des} gelten zusätzlich. Vor Ort gelten die Tafeln.",
        "deutsch": "",
        "nachweis": "Hundezonen: Datensatz der Stadt, Stand {stand}.",
        "label": "Fläche suchen", "beispiel": "Name der Fläche", "wahl": "Art der Fläche", "alle": "Alle",
        "arten": {"frei": "Freilauf", "leine": "Leinenpflicht", "verbot": "Hundeverbot"},
        "marke": {"7": "Freilauf", "3": "Leinenpflicht", "8": "Leinenpflicht 10 bis 22 Uhr",
                  "9": "Leinenpflicht 1. April bis 30. September",
                  "12": "Leinenpflicht 1. April bis 30. September, 10 bis 22 Uhr", "1": "Hundeverbot"},
        "ohne_name": "ohne Namen",
        "teil": {"frei": "{n} von {m} Freilaufzonen", "leine": "{n} von {m} Flächen mit Leinenpflicht", "verbot": "{n} von {m} Flächen mit Hundeverbot"},
        "s_alle": "{m} Flächen", "s_teil": "{n} von {m} Flächen", "s_eins": "1 von {m} Flächen",
        "s_keine": "Keine Fläche gefunden.", "zeigen": "Auf der Karte zeigen",
    },
    "js": {
        "blatt": "Karte der Hundezonen",
        "laedt": "Die Karte wird geladen.",
        "fehler": "Die Karte liess sich nicht laden. Versuch es später noch einmal.",
        "bereit": "Tippe auf eine Fläche, um Name und Regel zu sehen.",
        "standort": "Meinen Standort zeigen", "standort_aus": "Standort ausblenden",
        "standort_da": "Dein Standort ist eingezeichnet.",
        "standort_aussen": "Dein Standort liegt ausserhalb der Karte.",
        "standort_fehlt": "Der Standort ist nicht freigegeben oder nicht verfügbar.",
        "schliessen": "Schliessen", "bemerkung": "Bemerkung der Stadt",
        "zone": {"7": "Freilaufzone: Hunde dürfen hier frei laufen.",
                 "3": "Leinenpflicht das ganze Jahr.",
                 "8": "Leinenpflicht das ganze Jahr von 10 bis 22 Uhr.",
                 "9": "Leinenpflicht vom 1. April bis 30. September.",
                 "12": "Leinenpflicht vom 1. April bis 30. September von 10 bis 22 Uhr.",
                 "1": "Hundeverbot: Hunde haben hier keinen Zutritt."},
    },
}
TEXTE["fr"]["karte"] = {
    "pfad": "Carte",
    "h1": "Carte des zones pour chiens {in_ort}",
    "titel": "Carte des zones pour chiens {in_ort} : espaces de liberté, laisse obligatoire, chiens interdits | Gassi-Kompass",
    "beschr": "Où les chiens peuvent courir librement {in_ort}, où la laisse est obligatoire et où ils n'ont pas accès : {n} surfaces du jeu de données officiel sur la carte, avec votre position si vous le souhaitez.",
    "lede": "Où votre chien peut courir librement, où il doit être tenu en laisse et où il n'a pas accès. La carte montre les {n} surfaces du jeu de données de la Ville, état au {stand}.",
    "h2": "Les zones pour chiens sur la carte",
    "wahl": "Afficher sur la carte",
    "anzahl": {"frei": "{n} espaces de liberté", "leine": "{n} surfaces avec laisse obligatoire", "verbot": "{n} surfaces interdites aux chiens"},
    "einwilligung": "La carte charge des images de carte de l'Office fédéral de topographie swisstopo. Son serveur apprend alors votre adresse IP. Tant que vous ne chargez pas la carte, cette page ne demande rien à des serveurs tiers.",
    "laden": "Charger la carte",
    "ohne_js": "La carte a besoin de JavaScript. Les espaces de liberté et les lieux avec laisse obligatoire figurent en liste sur la page «{seite}».",
    "standort_hinweis": "Votre position reste dans votre navigateur. Le site ne l'enregistre pas et ne l'envoie pas.",
    "nachweis": "Image de carte : © swisstopo. Zones pour chiens : jeu de données de la Ville, état au {stand}.",
    "h2_frei": "Espaces de liberté pour chiens {in_ort}",
    "frei_p": "Touchez un nom, et la carte montre la zone.",
    "h2_lesen": "Comment lire la carte",
    "h3_farben": "Couleurs et lignes",
    "farben": [("frei", "Vert : espace de liberté. Les chiens peuvent y courir librement."),
               ("leine", "Rouille avec ligne continue : laisse obligatoire toute l'année."),
               ("zeit", "Rouille avec ligne en traitillé : laisse obligatoire à certaines périodes. Lesquelles, vous le voyez en touchant la surface."),
               ("verbot", "Foncé : chiens interdits. Les chiens n'y ont pas accès.")],
    "h3_grenzen": "Ce que la carte ne montre pas",
    "grenzen": ["La laisse obligatoire en forêt et les autres règles du canton. Elles s'appliquent en plus.",
                "Les décisions plus récentes que le jeu de données (état au {stand}).",
                "Le tracé exact : les contours sont simplifiés à environ 1 mètre. Sur place, les panneaux aux accès font foi."],
    "zurueck": "Toutes les règles pour les chiens {in_ort}",
    "link": "Carte des zones pour chiens {in_ort}",
    "liste": {
        "h2": "Toutes les zones pour chiens {in_ort} en liste",
        "p": "La liste montre seulement les {n} surfaces du jeu de données de la Ville et n'a pas besoin de la carte. La laisse obligatoire en forêt et les autres règles {des} s'appliquent en plus. Sur place, les panneaux font foi.",
        "deutsch": "Les noms et les remarques proviennent du jeu de données de la Ville et sont en allemand.",
        "nachweis": "Zones pour chiens : jeu de données de la Ville, état au {stand}.",
        "label": "Chercher une surface", "beispiel": "Nom de la surface", "wahl": "Type de surface", "alle": "Toutes",
        "arten": {"frei": "Espace de liberté", "leine": "Laisse obligatoire", "verbot": "Chiens interdits"},
        "marke": {"7": "Espace de liberté", "3": "Laisse obligatoire", "8": "Laisse obligatoire de 10 h à 22 h",
                  "9": "Laisse obligatoire du 1er avril au 30 septembre",
                  "12": "Laisse obligatoire du 1er avril au 30 septembre, de 10 h à 22 h", "1": "Chiens interdits"},
        "ohne_name": "sans nom",
        "teil": {"frei": "{n} espaces de liberté sur {m}", "leine": "{n} surfaces avec laisse obligatoire sur {m}", "verbot": "{n} surfaces interdites aux chiens sur {m}"},
        "s_alle": "{m} surfaces", "s_teil": "{n} surfaces sur {m}", "s_eins": "1 surface sur {m}",
        "s_keine": "Aucune surface trouvée.", "zeigen": "Afficher sur la carte",
    },
    "js": {
        "blatt": "Carte des zones pour chiens",
        "laedt": "La carte se charge.",
        "fehler": "La carte n'a pas pu être chargée. Réessayez plus tard.",
        "bereit": "Touchez une surface pour voir son nom et la règle.",
        "standort": "Afficher ma position", "standort_aus": "Masquer ma position",
        "standort_da": "Votre position est indiquée.",
        "standort_aussen": "Votre position se trouve en dehors de la carte.",
        "standort_fehlt": "La position n'est pas autorisée ou pas disponible.",
        "schliessen": "Fermer", "bemerkung": "Remarque de la Ville (en allemand)",
        "zone": {"7": "Espace de liberté : les chiens peuvent y courir librement.",
                 "3": "Laisse obligatoire toute l'année.",
                 "8": "Laisse obligatoire toute l'année de 10 h à 22 h.",
                 "9": "Laisse obligatoire du 1er avril au 30 septembre.",
                 "12": "Laisse obligatoire du 1er avril au 30 septembre de 10 h à 22 h.",
                 "1": "Chiens interdits : les chiens n'y ont pas accès."},
    },
}
TEXTE["it"]["karte"] = {
    "pfad": "Mappa",
    "h1": "Mappa delle zone per cani {in_ort}",
    "titel": "Mappa delle zone per cani {in_ort}: aree di svago, obbligo di guinzaglio, divieto per i cani | Gassi-Kompass",
    "beschr": "Dove i cani possono correre liberi {in_ort}, dove vale l'obbligo di guinzaglio e dove non hanno accesso: {n} superfici del set di dati ufficiale sulla mappa, se vuoi con la tua posizione.",
    "lede": "Dove il tuo cane può correre libero, dove va tenuto al guinzaglio e dove non ha accesso. La mappa mostra le {n} superfici del set di dati della Città, stato al {stand}.",
    "h2": "Le zone per cani sulla mappa",
    "wahl": "Mostra sulla mappa",
    "anzahl": {"frei": "{n} aree di svago", "leine": "{n} superfici con obbligo di guinzaglio", "verbot": "{n} superfici vietate ai cani"},
    "einwilligung": "La mappa carica immagini cartografiche dell'Ufficio federale di topografia swisstopo. Il suo server viene così a conoscere il tuo indirizzo IP. Finché non carichi la mappa, questa pagina non richiede nulla a server di terzi.",
    "laden": "Carica la mappa",
    "ohne_js": "La mappa ha bisogno di JavaScript. Le aree di svago e i luoghi con obbligo di guinzaglio figurano in elenco nella pagina «{seite}».",
    "standort_hinweis": "La tua posizione resta nel tuo browser. Il sito non la salva e non la invia.",
    "nachweis": "Immagine cartografica: © swisstopo. Zone per cani: set di dati della Città, stato al {stand}.",
    "h2_frei": "Aree di svago per cani {in_ort}",
    "frei_p": "Tocca un nome e la mappa mostra la zona.",
    "h2_lesen": "Come leggere la mappa",
    "h3_farben": "Colori e linee",
    "farben": [("frei", "Verde: area di svago. Qui i cani possono correre liberi."),
               ("leine", "Ruggine con linea continua: obbligo di guinzaglio tutto l'anno."),
               ("zeit", "Ruggine con linea tratteggiata: obbligo di guinzaglio in determinati periodi. Quali, lo vedi toccando la superficie."),
               ("verbot", "Scuro: divieto per i cani. Qui i cani non hanno accesso.")],
    "h3_grenzen": "Cosa la mappa non mostra",
    "grenzen": ["L'obbligo di guinzaglio nel bosco e le altre regole del Cantone. Valgono in aggiunta.",
                "Le decisioni più recenti del set di dati (stato al {stand}).",
                "Il tracciato esatto: i contorni sono semplificati a circa 1 metro. Sul posto fanno stato i cartelli agli accessi."],
    "zurueck": "Tutte le regole per i cani {in_ort}",
    "link": "Mappa delle zone per cani {in_ort}",
    "liste": {
        "h2": "Tutte le zone per cani {in_ort} in elenco",
        "p": "L'elenco mostra solo le {n} superfici del set di dati della Città e non ha bisogno della mappa. L'obbligo di guinzaglio nel bosco e le altre regole {des} valgono in aggiunta. Sul posto fanno stato i cartelli.",
        "deutsch": "I nomi e le osservazioni provengono dal set di dati della Città e sono in tedesco.",
        "nachweis": "Zone per cani: set di dati della Città, stato al {stand}.",
        "label": "Cerca una superficie", "beispiel": "Nome della superficie", "wahl": "Tipo di superficie", "alle": "Tutte",
        "arten": {"frei": "Area di svago", "leine": "Obbligo di guinzaglio", "verbot": "Divieto per i cani"},
        "marke": {"7": "Area di svago", "3": "Obbligo di guinzaglio", "8": "Obbligo di guinzaglio dalle 10 alle 22",
                  "9": "Obbligo di guinzaglio dal 1° aprile al 30 settembre",
                  "12": "Obbligo di guinzaglio dal 1° aprile al 30 settembre, dalle 10 alle 22", "1": "Divieto per i cani"},
        "ohne_name": "senza nome",
        "teil": {"frei": "{n} di {m} aree di svago", "leine": "{n} di {m} superfici con obbligo di guinzaglio", "verbot": "{n} di {m} superfici vietate ai cani"},
        "s_alle": "{m} superfici", "s_teil": "{n} di {m} superfici", "s_eins": "1 di {m} superfici",
        "s_keine": "Nessuna superficie trovata.", "zeigen": "Mostra sulla mappa",
    },
    "js": {
        "blatt": "Mappa delle zone per cani",
        "laedt": "La mappa si sta caricando.",
        "fehler": "Non è stato possibile caricare la mappa. Riprova più tardi.",
        "bereit": "Tocca una superficie per vedere il nome e la regola.",
        "standort": "Mostra la mia posizione", "standort_aus": "Nascondi la mia posizione",
        "standort_da": "La tua posizione è indicata.",
        "standort_aussen": "La tua posizione è fuori dalla mappa.",
        "standort_fehlt": "La posizione non è autorizzata o non è disponibile.",
        "schliessen": "Chiudi", "bemerkung": "Osservazione della Città (in tedesco)",
        "zone": {"7": "Area di svago: qui i cani possono correre liberi.",
                 "3": "Obbligo di guinzaglio tutto l'anno.",
                 "8": "Obbligo di guinzaglio tutto l'anno dalle 10 alle 22.",
                 "9": "Obbligo di guinzaglio dal 1° aprile al 30 settembre.",
                 "12": "Obbligo di guinzaglio dal 1° aprile al 30 settembre dalle 10 alle 22.",
                 "1": "Divieto per i cani: qui i cani non hanno accesso."},
    },
}

# Englisch (seit 11. Dezember 2026, Vorgabe backlog/vorgabe-englisch.md): jede Seite eine gekennzeichnete Übersetzung.
# Britische Rechtschreibung, «leash» als Hauptwort, Beträge «CHF 120», Daten «1 April».
TEXTE["en"] = {
    "name": "English",
    "sprache": {"de": "in German", "fr": "in French", "it": "in Italian", "en": "in English"},
    "ueb": {l: "This page is a translation. The official sources are in German, French or Italian. If in doubt, the original version applies."
            for l in ("de", "fr", "it")},
    "ueb_link": {"de": "Original version in German", "fr": "Original version in French", "it": "Original version in Italian"},
    # Hinweis auf den englischen Seiten ohne eigene Datei (Startseite, Themen, Quellen, «About», Karte, Fehlerseite)
    "ueb_seite": "The pages in English are translations. The official sources are in German, French or Italian. If in doubt, the original version applies.",
    "durchsicht": "A summary of these rules was reviewed {wer} on {datum}. Later additions are not part of this review. This site is a private service.",
    "ueb_alt": "The original version has been changed since and is more recent than this translation.",
    "monate": ["January", "February", "March", "April", "May", "June", "July", "August",
               "September", "October", "November", "December"],
    "mon3": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "wochentage": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    "start": "Home", "pfad": "Breadcrumb", "sprachwahl": "Language",
    "teilbild": "Gassi-Kompass: dog rules in Switzerland by canton and municipality",
    "stempel": "Checked on {d}",
    "quelle": "Source:", "quellen": "Sources:",
    "sprung": {"label": "On this page", "wald": "Forest", "leine": "Leash and access", "pflichten": "Obligations",
               "neuer-hund": "New dog", "vermisst": "Lost dog", "gewerbe": "Professional", "wild": "Wildlife and grazing", "aufgabe": "Working dogs", "gemeinden": "Municipalities",
               "themen": "Topics", "kantone": "Cantons", "quellen": "Sources"},
    "fuss_recht": "<strong>Not legal advice.</strong> The law, the ordinance and the signs on site are binding. Gassi-Kompass is a private project and not a service of a canton or a municipality.",
    "fuss_fehler": "Is something wrong or missing? Write to {mail}.",
    "betreff": "Note on ",
    "fuss_quellen": "Information on this page checked on {d}. Sources:",
    "fuss_alle": "Show all {n} sources",
    "fussnav": "Footer navigation",
    "nav_suche": "Search a place or keyword", "nav_schweiz": "All of Switzerland", "nav_vergleich": "Cantons compared",
    "nav_ueber": "About this site",
    "nav_quellen": "All sources",
    "qv": {
        "titel": "Official sources on dog rules in Switzerland: cantonal dog laws",
        "beschr": "All official sources used by Gassi-Kompass: cantonal dog laws and ordinances, municipal regulations and federal pages, each with a link and the pages that cite it.",
        "pfad": "Sources", "h1": "Official sources",
        "lede": "Here you will find all the sources the pages of Gassi-Kompass are based on, with a link to the source and to the pages that cite it. The source itself is always what counts. The sources are in German, French or Italian.",
        "label": "Search a source", "beispiel": "e.g. Hundegesetz, Winterthur",
        "wahl": "Scope", "alle": "All", "sort": "Sort", "nach_kanton": "By canton", "nach_name": "By name",
        "bund": "Confederation", "kanton": "Canton", "zitiert": "Cited on", "abgeglichen": "Last checked on {d}",
        "s_alle": "{n} sources", "s_teil": "{n} of {m} sources", "s_eins": "1 of {m} sources",
        "g_eins": "1 source", "g_viele": "{n} sources",
        "s_keine": "No source found. Check the spelling or choose “All”.",
    },
    "kanton_kurz": "Canton {kurz}",
    "n_gemeinden": ["1 municipality", "{n} municipalities"],
    "fakten": ["cantons", "municipalities with local rules", "linked sources"],
    "wald_kopf": "Leash in the forest",
    "wald_band": "Leash",
    "wald_gross": "Leash requirement in the forest from {von} to {bis}",
    "wald_text": "Applies every year {wo}. Outside this period your dog must still stay under control, and signs on site take precedence.",
    "wald_unter": "Marked: leash requirement in the forest, {von} to {bis}",
    "wald_aria": "Year bar: leash requirement in the forest from {von} to {bis}.",
    "wald_ohne_gross": "No fixed leash period in the forest",
    "wald_immer_gross": "Leash requirement in the forest all year",
    "wald_immer_unter": "Marked: leash requirement in the forest, all year",
    "wald_immer_aria": "Year bar: leash requirement in the forest all year.",
    "wald_ohne_unter": "No seasonal leash requirement {im}",
    "wald_ohne_aria": "Year bar without a seasonal leash requirement.",
    "heute": {
        "heute": "today", "datum": "{wt} {t} {mon} {j}", "punkt": "", "erster": "",
        "tage": ["1 day", "{n} days"], "tagen": ["1 day", "{n} days"],
        "in_gross": "Leash requirement in the forest today",
        "in_text": "Until {bis}, dogs must be kept on a leash {wo}. ",
        "letzter": "Today is the last day.", "noch": "{n} to go.",
        "aus_gross": "No leash requirement in the forest today",
        "aus_text": "The leash requirement {wo} applies again from {von} {{j}}, in {{n}}. Until then your dog must still stay under control, and signs on site take precedence.",
    },
    "regeln_h2": "Leash and access", "leine_chip": "Leash", "leine_h3": "Always on a leash",
    "verbot_chip": "Ban", "verbot_h3": "No dogs allowed",
    "pflichten_h2": "Obligations for dog owners",
    "umzug": "Moving to the {name}:",
    "vermisst_h2": "Dog lost or found {im}",
    "gewerbe_h2": "Caring for and training dogs professionally {im}",
    "gewerbe_bund": "From how many animals or places a care service, an animal shelter or a breeder needs a permit is set for all of Switzerland by the federal Animal Welfare Ordinance.",
    "gewerbe_bund_link": "Federal rules",
    "wild_h2": "Wildlife and grazing animals {im}",
    "aufgabe_h2": "Assistance, service and working dogs {im}",
    "neu_h2": "A new dog {im}: the steps",
    "neu_p": "The points on this page in the order in which they become important for you. The link opens details and sources.",
    "neu_wald": "Leash in the forest",
    "blick_wald": "What applies in the forest {im}", "kt_alle": "All details and sources",
    "zum_inhalt": "Skip to content",
    "lokal_h2": "Additional rules {in_ort}", "freilauf": "Off-leash areas",
    "suche": {
        "lade": "Loading the list of places.",
        "fehler": "The place search cannot be loaded right now. Choose your canton below.",
        "treffer": "{n} results",
        "viele": "The first {max} of {n} results. Keep typing to narrow it down.",
        "kt": "Canton of {name}",
        "gemeinde": "Municipality of {name}",
        "lokal": "local rules",
        "kanton": "rules of the canton",
        "bund": "federal rules",
        "in-de": "in German", "in-fr": "in French", "in-it": "in Italian", "in-en": "in English",
        "seiten_h": "Found on the pages",
        "s_lade": "Searching the pages.",
        "s_eins": "Found on 1 page.", "s_treffer": "Found on {n} pages.",
        "s_viele": "Found on {n} pages, here are the first {max}.",
        "nichts": "Nothing found. Check the spelling, try another word or choose your canton below.",
        "s_fehler": "The search of the pages cannot be loaded right now.",
        "s_kantone": "Mentioned for {n} cantons",
        "s_ohne": "Nothing on the pages for the other words.",
    },
    "standort": {"knopf": "Use my location", "satz": "Your location stays in your browser.", "h": "Near you",
        "p": "The places closest to your location. The location is approximate: the rules of the municipality you are standing in apply.",
        "lade": "Finding your location.", "ok": "Location found.",
        "weit": "Your location is outside Switzerland or too imprecise. Type in your place.",
        "nein": "Location access is not allowed. Type in your place.",
        "fehler": "Your location could not be determined. Type in your place.", "km": "about {km}\u00a0km",
        "komma": "."},
    "merken": {"aus": "Save this place", "an": "Saved", "h": "My places", "entfernen": "Remove",
               "entfernen_label": "Remove {name}"},
    "suche_label": "Place, postcode or keyword",
    "suche_beispiel": "e.g. Wettingen, 5430 or muzzle",
    "suche_noscript": "The search needs JavaScript. Without JavaScript, choose your canton below.",
    "start_h1": "What applies to your dog here?",
    "start_lede": "Enter your municipality, your postcode or a keyword such as dog tax. You will see what applies there: the federal rules, the rules of your canton and, where they exist, the local rules of your municipality. Every piece of information comes with its official source.",
    "start_kt_h2": "All 26 cantons",
    "start_kt_p": "Choose your canton. What federal law requires for all dogs is under <a href=\"{schweiz}\">All of Switzerland</a>{in_sprache}.",
    "start_gm_h2": "Municipalities with local rules",
    "start_gm_p": "For these municipalities you will also find local information, for example dog tax, leash zones or off-leash areas. Everywhere else the rules of the canton apply.",
    "start_vg_h2": "Compare cantons",
    "start_vg_p": "Each topic canton by canton, travel for all of Switzerland. Useful if you are moving or want to know how it is regulated elsewhere.",
    "vg_kanton": "Canton",
    "start_titel": "Dog rules in Switzerland by canton and municipality | Gassi-Kompass",
    "start_beschr": "Enter a municipality or postcode and see what applies to dogs: leash rules, liability insurance, courses and dog tax. With the official source for every piece of information.",
    "kt_h1": "Dog rules {im}",
    "kt_lede": "These rules apply in all municipalities {des}. Municipalities can set additional places where dogs must be on a leash or are not allowed.",
    "kt_hinweis": "We do not have local information for this place yet. This page shows the rules that apply everywhere {im}. The municipality may have additional rules.",
    "kt_gm_h2": "Local rules {im}",
    "kt_gm_p": "If your municipality is missing, the rules on this page and the signs on site apply.",
    "link_schweiz": "What also applies throughout Switzerland",
    "kt_themen_h2": "One topic, all cantons", "kt_themen_p": "How the other cantons regulate it.",
    "gm_kanton": "All rules {des}", "gm_weiter_h2": "Read on",
    "link_suche": "Search another place",
    "kt_titel": "Dog rules {im}: leash, dog tax, courses, breeds | Gassi-Kompass",
    "beschr_kopf": "{name}: checked on {d}, with official sources.",
    "gm_h1": "Dog rules {in_ort}",
    "gm_weitere": "Other places {im}", "gm_uebrige": "Other municipalities",
    "gm_titel": "Dog rules {in_ort}: dog tax, leash, off-limits areas | Gassi-Kompass",
    "bund": {
        "h1": "What applies throughout Switzerland",
        "lede": "These federal rules apply in every canton and every municipality. Leash rules, liability insurance, breed lists and courses differ from canton to canton and are on the canton pages.",
        "h2": "Obligations for all dog owners",
        "kt_h2": "Plus your canton",
        "kt_p": "Leash rules, liability insurance, courses and breed lists are set by your canton. Choose it.",
        "suche": "Search a municipality or postcode",
        "hinweis": "The canton of {kanton} does not have its own page yet. This page shows what applies throughout Switzerland. The canton and the municipality may have additional rules.",
        "titel": "Dog rules in Switzerland: what applies in all cantons | Gassi-Kompass",
        "beschr": "What federal law requires for all dogs in Switzerland: microchip, AMICUS, registration, dog tax, keeping and banned aids. With the official source for every piece of information."
    },
    "thema": {
        "h1": "{name}: all cantons compared",
        "titel": "{name}: all cantons compared | Gassi-Kompass",
        "teil": "Cantons compared on this page: {n}. You will find the others further down.",
        "bund": "What federal law requires for all dogs is under <a href=\"{schweiz}\">All of Switzerland</a>{in_sprache}.",
        "uebersetzt": "",
        "ueberblick_h2": "{spalte} by canton",
        "blick": "At a glance",
        "andere": "Other cantons, on their page in the language of the canton:",
        "liste_p": "Choose a canton for details and sources. Municipalities may have additional rules.",
        "zum_kanton": "All rules {im}",
        "uebrige": "The other cantons, with all rules on their page:",
        "alle_kt": "All rules of each canton are on its page:",
        "weitere_h2": "More topics",
        "alle": "all cantons",
        "wald_zahl": "In {m} of the {n} cantons dogs must be kept on a leash in the forest on fixed dates{zeit}.",
        "wald_zeit": ", everywhere from {von} to {bis}",
        "wald_immer_zahl": " In {g} of the {n} cantons this applies all year.",
        "wald_immer_wert": "All year",
        "wald_rest": " For the others, cantonal law sets no fixed leash period. What applies there, for example municipal rules, is on the canton page.",
        "wald_wert": "{von} to {bis}",
        "wald_text": "Leash requirement every year {wo}.",
        "wald_ohne": "no fixed period"
    },
    "themen": {
        "leinenpflicht-wald": {
            "name": "Leash requirement in the forest",
            "spalte": "Leash in the forest",
            "kurz": "Where and from when to when dogs must be on a leash in the forest.",
            "beschr": "Leash requirement in the forest in Switzerland: in which cantons it applies, from when to when and how far from the forest edge. With the official source for every piece of information."
        },
        "haftpflicht": {
            "name": "Liability insurance for dogs",
            "spalte": "Liability insurance",
            "kurz": "Where insurance is compulsory and what cover is required.",
            "pflicht": "In {m} of the {n} cantons liability insurance for dogs is compulsory.",
            "beschr": "Liability insurance for dogs in Switzerland: in which cantons it is compulsory and what cover is required. With the official source for every piece of information."
        },
        "hundekurs": {
            "name": "Compulsory courses for dog owners",
            "spalte": "Course",
            "kurz": "Where a course is compulsory, for whom and by when.",
            "pflicht": "In {m} of the {n} cantons a course for dog owners is compulsory. For the others, the canton page says whether a course is required for certain dogs.",
            "beschr": "Dog training courses in Switzerland: in which cantons a course is compulsory, for whom and by when. With the official source for every piece of information."
        },
        "rassen": {
            "name": "Breed lists and dog bans",
            "spalte": "Breeds",
            "kurz": "Which cantons ban breeds or require a permit.",
            "pflicht": "In {m} of the {n} cantons certain breeds require a permit or are banned.",
            "beschr": "Listed dogs in Switzerland: which cantons ban breeds or require a permit and which breeds are affected. With the official source for every piece of information."
        },
        "hundesteuer": {
            "name": "Dog tax",
            "spalte": "Dog tax",
            "kurz": "What a dog costs per year and who sets the amount.",
            "sonst": "Depending on the canton, the canton or the municipality sets the amount.",
            "gem_h2": "Dog tax by municipality",
            "gem_p": "Amounts are not directly comparable: some municipalities include the canton's share, others do not. Exceptions and the source are on the municipality's page. The list names only municipalities that have a page here.",
            "gem_n": "{n} municipalities",
            "beschr": "Dog tax in Switzerland: what a dog costs per year and who sets the amount, canton by canton. With the official source for every piece of information."
        },
        "gewerbe": {
            "name": "Caring for and training dogs professionally",
            "kurz": "When dog boarding, dog sitting or breeding needs a permit and where you apply for it.",
            "unter": "by canton",
            "h1": "Caring for and training dogs professionally: permits",
            "titel": "Dog boarding, dog sitter, dog school: permits by canton | Gassi-Kompass",
            "lede": "What applies if you care for, walk or train other people's dogs for payment or breed dogs: when a permit is needed and where you apply for it.",
            "bund_h2": "Throughout Switzerland",
            "kt_h2": "By canton",
            "kt_p": "Choose a canton for details and sources.",
            "beschr": "Dog boarding, dog day care, dog sitters and dog schools in Switzerland: when a permit is needed and where you apply for it. With the official source for every piece of information."
        },
        "reisen": {
            "name": "Travelling and entering Switzerland with a dog",
            "kurz": "What the Confederation requires for entering Switzerland and for travelling abroad.",
            "unter": "all of Switzerland",
            "h1": "Travelling and entering Switzerland with a dog: federal requirements",
            "titel": "Travelling with a dog: entering Switzerland and travelling abroad | Gassi-Kompass",
            "lede": "Crossing the border with your dog: what the Confederation requires for entering Switzerland and for travelling abroad.",
            "bund_h2": "Federal rules",
            "ort_p": "Entry into Switzerland is regulated by the Confederation. During your stay with your dog, the rules of the canton and the municipality where you are also apply, for example on leashes or on dog breeds that a canton bans.",
            "ort_link": "Find the rules for a place",
            "beschr": "Crossing the border with your dog: what the Confederation requires for entering Switzerland and for travelling abroad. With official sources."
        },
        "wild": {
            "name": "Dogs, wildlife and grazing animals",
            "kurz": "What applies if your dog meets wildlife or you pass pastures with livestock.",
            "unter": "by canton",
            "h1": "Dogs, wildlife and grazing animals: rules by canton",
            "titel": "Dogs and wildlife, pastures and livestock guardian dogs: rules by canton | Gassi-Kompass",
            "lede": "What applies if your dog meets wildlife or you pass pastures with livestock and livestock guardian dogs: protected areas, wildlife quiet zones and the rules of the cantons.",
            "bund_h2": "Throughout Switzerland",
            "kt_h2": "By canton",
            "kt_p": "Choose a canton for details and sources.",
            "beschr": "What applies if your dog meets wildlife or you pass pastures with livestock and livestock guardian dogs: protected areas, wildlife quiet zones and the rules of the cantons. With official sources."
        },
        "aufgabe": {
            "name": "Assistance, service and working dogs",
            "kurz": "Assistance, service, rescue, hunting and livestock guardian dogs and dog sports: exceptions and requirements.",
            "unter": "by canton",
            "h1": "Assistance, service and working dogs: exceptions and requirements by canton",
            "titel": "Assistance dog, service dog, hunting dog: rules by canton | Gassi-Kompass",
            "lede": "Assistance dogs, service and rescue dogs, hunting dogs, livestock guardian dogs and dog sports: which exceptions and requirements the cantons and the Confederation have.",
            "bund_h2": "Throughout Switzerland",
            "kt_h2": "By canton",
            "kt_p": "Choose a canton for details and sources.",
            "beschr": "Assistance dogs, service and rescue dogs, hunting dogs, livestock guardian dogs and dog sports: which exceptions and requirements the cantons and the Confederation have. With official sources."
        },
        "vermisst": {
            "name": "Dog lost or found",
            "kurz": "Where you report a runaway or a found dog.",
            "unter": "by canton",
            "h1": "Dog lost or found: where to report it",
            "titel": "Dog lost or found: where to report it by canton | Gassi-Kompass",
            "lede": "Where you report a runaway dog as missing and whom you must tell about a dog you have found. The reporting office differs from canton to canton.",
            "bund_h2": "Throughout Switzerland",
            "kt_h2": "By canton",
            "kt_p": "Choose a canton for details and sources.",
            "beschr": "Dog run away or found: where to report it in Switzerland, canton by canton. With the official source for every piece of information."
        },
        "anmeldung": {
            "name": "Registering a dog",
            "spalte": "Registration",
            "kurz": "Where and by when you register your dog.",
            "sonst": "Where and by when you must register your dog differs from canton to canton.",
            "beschr": "Registering a dog in Switzerland: where and by when, canton by canton. With the official source for every piece of information."
        }
    },
    "nf": {
        "h1": "This page does not exist",
        "lede": "The address may have changed. Search for your place right here or go to the home page.",
        "start": "Go to the home page",
        "kurz": "This page does not exist.",
        "titel": "Page not found | Gassi-Kompass"
    },
    "ueber": {
        "h1": "About Gassi-Kompass",
        "lede": "Gassi-Kompass brings together the rules for dogs in Switzerland in one place: by canton and by municipality, with the official source for every piece of information.",
        "teile": [
            ("Where the information comes from", "All information comes from official sources: federal information, cantonal laws and ordinances, information sheets from the veterinary offices, websites and open data of the municipalities. Where a political decision is documented only in the media, this is stated with the source."),
            ("In which language", "Each page is compiled from the official sources in an official language of the place: German, French or Italian. The pages in English are translations. This is stated at the top of each page, with a link to the original version. The names of the sources stay in the original language. The translations are made automatically with the help of AI, and every number is compared with the original version. If in doubt, the original version applies."),
            ("How the place search works", "The search knows all municipalities, localities and postcodes in Switzerland and assigns them to their canton. It shows you the most precise page that already exists for your place: the municipality, otherwise the canton, otherwise the federal rules. It is based on the {swisstopo}official directory of localities</a>. Source: Federal Office of Topography swisstopo."),
            ("How it is checked", "The information is compiled automatically with the help of AI and regularly compared with the sources. Every page shows when it was last checked. A municipality only gets its own page if at least three pieces of local information are backed by an official source."),
            ("Saved places and location", "Saved places are stored only by your browser, on your device, and your location is compared with the directory of localities only in the browser. The site does not send either of them anywhere."),
            ("Reporting errors", "Is a piece of information no longer correct, or is something missing? Write to {mail}. Please name the place and, if you have it, the official source."),
            ("What this site is not", "Gassi-Kompass is not legal advice and not a service of a canton or a municipality. The law, the ordinance and the signs on site are binding. Rules can change, and mistakes are possible. If in doubt, the linked source applies."),
        ],
        "schluss": "Gassi-Kompass is a private project from Switzerland.",
        "titel": "About Gassi-Kompass: sources and checks",
        "beschr": "Where the information on Gassi-Kompass comes from, how it is checked and what the site is not.",
    },
}
TEXTE["en"]["karte"] = {
    "pfad": "Map",
    "h1": "Map of dog zones {in_ort}",
    "titel": "Map of dog zones {in_ort}: off-leash areas, leash requirement, dog bans | Gassi-Kompass",
    "beschr": "Where dogs may run free {in_ort}, where they must be on a leash and where they are not allowed: {n} areas from the official dataset on the map, with your location if you wish.",
    "lede": "Where your dog may run free, where it must be on a leash and where it is not allowed. The map shows the {n} areas from the city's dataset, as of {stand}.",
    "h2": "Dog zones on the map",
    "wahl": "Show on the map",
    "anzahl": {"frei": "{n} off-leash areas", "leine": "{n} areas with leash requirement", "verbot": "{n} areas where dogs are banned"},
    "einwilligung": "The map loads map images from the Federal Office of Topography swisstopo. Its server learns your IP address in the process. Until you load the map, this page requests nothing from other servers.",
    "laden": "Load map",
    "ohne_js": "The map needs JavaScript. The off-leash areas and the places with a leash requirement are listed on the page “{seite}”.",
    "standort_hinweis": "Your location stays in your browser. The site does not store or send it.",
    "nachweis": "Map image: © swisstopo. Dog zones: the city's dataset, as of {stand}.",
    "h2_frei": "Off-leash areas {in_ort}",
    "frei_p": "Tap a name and the map shows the zone.",
    "h2_lesen": "How to read the map",
    "h3_farben": "Colours and lines",
    "farben": [("frei", "Green: off-leash area. Dogs may run free here."),
               ("leine", "Rust with a solid line: leash requirement all year."),
               ("zeit", "Rust with a dashed line: leash requirement at certain times. Which ones is shown when you tap."),
               ("verbot", "Dark: dog ban. Dogs are not allowed here.")],
    "h3_grenzen": "What the map does not show",
    "grenzen": ["The leash requirement in the forest and the other rules of the canton. They apply in addition.",
                "Decisions more recent than the dataset (as of {stand}).",
                "The exact boundaries: the outlines are simplified to about 1 metre. On site, the signs at the entrances apply."],
    "zurueck": "All dog rules {in_ort}",
    "link": "Map of dog zones {in_ort}",
    "liste": {
        "h2": "All dog zones {in_ort} as a list",
        "p": "The list shows only the {n} areas from the city's dataset and does not need the map. The leash requirement in the forest and the other rules {des} apply in addition. On site, the signs apply.",
        "deutsch": "Names and notes come from the city's dataset and are in German.",
        "nachweis": "Dog zones: the city's dataset, as of {stand}.",
        "label": "Search for an area", "beispiel": "Name of the area", "wahl": "Type of area", "alle": "All",
        "arten": {"frei": "Off-leash", "leine": "Leash requirement", "verbot": "Dog ban"},
        "marke": {"7": "Off-leash area", "3": "Leash requirement", "8": "Leash requirement 10 am to 10 pm",
                  "9": "Leash requirement 1 April to 30 September",
                  "12": "Leash requirement 1 April to 30 September, 10 am to 10 pm", "1": "Dog ban"},
        "ohne_name": "no name",
        "teil": {"frei": "{n} of {m} off-leash areas", "leine": "{n} of {m} areas with leash requirement", "verbot": "{n} of {m} areas where dogs are banned"},
        "s_alle": "{m} areas", "s_teil": "{n} of {m} areas", "s_eins": "1 of {m} areas",
        "s_keine": "No area found.", "zeigen": "Show on the map",
    },
    "js": {
        "blatt": "Map of dog zones",
        "laedt": "Loading the map.",
        "fehler": "The map could not be loaded. Please try again later.",
        "bereit": "Tap an area to see its name and rule.",
        "standort": "Show my location", "standort_aus": "Hide my location",
        "standort_da": "Your location is shown.",
        "standort_aussen": "Your location is outside the map.",
        "standort_fehlt": "Location is not permitted or not available.",
        "schliessen": "Close", "bemerkung": "Note from the city (in German)",
        "zone": {"7": "Off-leash area: dogs may run free here.",
                 "3": "Leash requirement all year.",
                 "8": "Leash requirement all year from 10 am to 10 pm.",
                 "9": "Leash requirement from 1 April to 30 September.",
                 "12": "Leash requirement from 1 April to 30 September from 10 am to 10 pm.",
                 "1": "Dog ban: dogs are not allowed here."},
    },
}

ZAHLEN = {}       # Umfang der Seite für die Startseite, gesetzt in main(): {"quellen": Zahl der verlinkten Quellen}
LANG = "de"       # Sprache der Seite, die gerade entsteht. Wird mit sprache() gesetzt.
S = TEXTE["de"]   # Texte dieser Sprache
W = {}            # Daten je Sprache: {"de": {"k": [Kantone], "g": [Gemeinden]}, ...}
ZITIERT = {}      # {Sprache: {Quelle: [(Adresse, Name der Seite), ...]}}, gefüllt von seite(), gelesen von seite_quellen()
SUMMEN = {}       # {Adresse: Prüfsumme über das, was an der Seite zählt}, gefüllt von seite(), gelesen von lastmod_stand()
LASTMOD = DATA / "lastmod.json"  # je Adresse Prüfsumme und Tag der letzten Änderung, für <lastmod> der Sitemap


def sprache(lang):
    global LANG, S
    LANG, S = lang, TEXTE[lang]


# ---------------------------------------------------------------- Daten laden

def lies(pfad):
    daten = json.loads(pfad.read_text("utf-8"))
    daten["_datei"] = str(pfad.relative_to(ROOT))
    return daten


def heute():
    """Heutiges Datum in der Schweiz. Die Läufe rechnen in UTC und lehnten sonst
    zwischen Mitternacht und 01:00 Uhr das neue Datum als Zukunft ab."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Europe/Zurich")).date()
    except Exception:
        return date.today()


LADEFEHLER = []


def datenordner(lang):
    return DATA if lang == "de" else DATA / PRAEFIX[lang].strip("/")


def pruefsumme(d):
    """Prüfsumme über den Inhalt einer Datei, ohne das Prüfdatum. Eine Übersetzung trägt im Feld
    'original' die Prüfsumme ihrer Originalfassung. Ändert sich die Originalfassung, gilt die
    Übersetzung als veraltet."""
    kern = {k: v for k, v in d.items() if not k.startswith("_") and k != "geprueft"}
    text = json.dumps(kern, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def schluessel(art, d):
    """Woran man dieselbe Seite in einer anderen Sprache erkennt. art: 'k' Kanton, 'g' Gemeinde, 'b' Bund."""
    if art == "b":
        return "schweiz"
    return d.get("id") if art == "k" else (d.get("kanton"), d.get("id"))


def dateien_von(welt, lang, art):
    """Dateien einer Art in einer Sprache als Liste. Beim Bund ('b') ist es höchstens eine (schweiz.json)."""
    if art == "b":
        return [welt[lang]["b"]] if welt[lang].get("b") else []
    return welt[lang][art]


def verbinde(welt):
    """Verbindet jede Übersetzung mit ihrer Originalfassung ('_original'). Die Übersetzung übernimmt
    das Prüfdatum der Originalfassung und, bei Kantonen, die Namensformen aus kantonsformen().
    '_veraltet' ist gesetzt, wenn sich die Originalfassung seit der Übersetzung geändert hat."""
    for art in ("k", "g", "b"):
        originale = {l: {schluessel(art, d): d for d in dateien_von(welt, l, art) if "uebersetzt_aus" not in d}
                     for l in SPRACHEN}
        for lang in SPRACHEN:
            for d in dateien_von(welt, lang, art):
                if "uebersetzt_aus" not in d:
                    continue
                if art == "k" and d.get("id") in KANTONSNAMEN[lang]:
                    d.update(kantonsformen(lang, d["id"]))
                aus = d["uebersetzt_aus"]
                o = originale[aus].get(schluessel(art, d)) if isinstance(aus, str) and aus in originale else None
                d["_original"] = o
                if o:
                    d["geprueft"] = o.get("geprueft")
                    d["_veraltet"] = d.get("original") != pruefsumme(o)


def fehlende(welt):
    """Fehlende und veraltete Übersetzungen als Liste von
    (Stand, Art, Zielsprache, Zieldatei, Sprache der Originalfassung, Originaldatei, Prüfsumme).
    Veraltete zuerst, Kantone vor Gemeinden, grosse Kantone zuerst."""
    rang = {kid: i for i, kid in enumerate(KANTONE_GROESSE)}
    zeilen = []
    for art in ("k", "g", "b"):
        da = {}
        for l in SPRACHEN:
            for d in dateien_von(welt, l, art):
                da.setdefault(schluessel(art, d), {})[l] = d
        for key in sorted(da, key=lambda x: (rang.get(x if art == "k" else x[0], 99), str(x))):
            fassungen = da[key]
            orig = [l for l in SPRACHEN if l in fassungen and "uebersetzt_aus" not in fassungen[l]]
            if not orig:
                continue
            o = fassungen[orig[0]]
            rel = (ROOT / o["_datei"]).relative_to(datenordner(orig[0]))
            for l in SPRACHEN:
                ziel = str((datenordner(l) / rel).relative_to(ROOT))
                if art == "b" and l not in NUR_UEBERSETZT:
                    continue  # Der Bund hat in Deutsch, Französisch und Italienisch je eine Originalfassung
                if l not in fassungen:
                    zeilen.append(("fehlt", art, l, ziel, orig[0], o["_datei"], pruefsumme(o)))
                elif fassungen[l].get("_veraltet"):
                    zeilen.append(("veraltet", art, l, ziel, orig[0], o["_datei"], pruefsumme(o)))
    zeilen.sort(key=lambda z: (z[0] != "veraltet", {"b": 0, "k": 1}.get(z[1], 2)))
    return zeilen


def lade():
    quellen = json.loads((DATA / "quellen.json").read_text("utf-8"))
    # Parallel-Läufe legen ihre Quellen in eigene Dateien, damit sich zwei Läufe nie dieselbe Datei teilen.
    for pfad in sorted((DATA / "quellen").glob("*.json")):
        wo = str(pfad.relative_to(ROOT))
        try:
            mehr = json.loads(pfad.read_text("utf-8"))
        except ValueError as e:
            LADEFEHLER.append(f"{wo}: kein gültiges JSON ({e})")
            continue
        if not isinstance(mehr, dict):
            LADEFEHLER.append(f"{wo}: muss wie data/quellen.json ein Objekt mit Schlüsseln sein")
            continue
        for key, q in mehr.items():
            if key in quellen:
                LADEFEHLER.append(f"{wo}: Quelle '{key}' gibt es schon in einer anderen Quellendatei")
            elif not isinstance(q, dict):
                LADEFEHLER.append(f"{wo}: Quelle '{key}' muss ein Objekt mit kurz, lang und url sein")
            else:
                quellen[key] = q
    welt = {}
    for lang in SPRACHEN:
        ordner = datenordner(lang)
        kantone = [lies(p) for p in sorted((ordner / "kantone").glob("*.json"))]
        gemeinden = [lies(p) for p in sorted((ordner / "gemeinden").glob("*/*.json"))]
        pfad = ordner / "schweiz.json"  # Regeln des Bundes, wenn es die Datei in dieser Sprache gibt
        welt[lang] = {"k": kantone, "g": gemeinden, "b": lies(pfad) if pfad.is_file() else None}
    verbinde(welt)
    for lang in SPRACHEN:  # alphabetisch nach dem Namen in der Sprache der Seite, ohne Akzente
        welt[lang]["k"].sort(key=lambda k: ohne_akzent(KANTONSNAMEN[lang].get(k.get("id"), str(k.get("name", "")))))
        welt[lang]["g"].sort(key=lambda g: ohne_akzent(str(g.get("ort", ""))))
    orte = json.loads((DATA / "orte.json").read_text("utf-8"))
    return quellen, welt, welt["de"]["b"], orte


def lade_geo(quellen, welt, fehler):
    """Geodaten für die Karten der Hundezonen: data/geo/<kt>-<gemeinde>.json, erzeugt von tools/hundezonen.py.
    Hängt Fehler an die Liste und gibt {Name: Daten} zurück."""
    geo, ordner = {}, DATA / "geo"
    for pfad in (sorted(ordner.glob("*.json")) if ordner.is_dir() else []):
        wo = f"data/geo/{pfad.name}"
        try:
            d = json.loads(pfad.read_text("utf-8"))
        except ValueError as fehl:
            fehler.append(f"{wo}: kein gültiges JSON ({fehl})")
            continue
        if not any(f'{g["kanton"]}-{g["id"]}' == pfad.stem for l in SPRACHEN for g in welt[l]["g"]):
            fehler.append(f"{wo}: Es gibt keine Gemeinde dazu. Der Dateiname ist <kt>-<gemeinde>.json.")
        if d.get("quelle") not in quellen:
            fehler.append(f"{wo}: Quelle {d.get('quelle')!r} fehlt in den Quellendateien")
        if not d.get("stand"):
            fehler.append(f"{wo}: Stand der Daten fehlt")
        try:
            date.fromisoformat(str(d.get("abgerufen")))
        except ValueError:
            fehler.append(f"{wo}: abgerufen ist kein Datum JJJJ-MM-TT")
        zonen = d.get("zonen") or []
        if not zonen:
            fehler.append(f"{wo}: keine Flächen")
        for z in zonen:
            if z.get("z") not in ZONEN_ART or not z.get("n") or not z.get("g"):
                fehler.append(f"{wo}: Fläche ohne Namen, ohne Umriss oder mit unbekannter Zone: {str(z)[:80]}")
                break
        geo[pfad.stem] = d
    return geo


# ------------------------------------------------------------------- Prüfung

def ziffern(text):
    """Alle Zahlen eines Textes, sortiert. 20'000, 20 000 und 20000 gelten als dieselbe Zahl."""
    return sorted(int(z) for z in re.findall(r"\d+", TAUSENDER.sub("", text)))


def pruefe_uebersetzung(d, art, lang, welt, fehler):
    """Eine Übersetzung muss denselben Aufbau, dieselben Quellen und in jedem Text dieselben Zahlen
    haben wie ihre Originalfassung. Eine veraltete Übersetzung (Prüfsumme stimmt nicht mehr) wird
    nicht verglichen: Sie bekommt auf der Seite den Hinweis und steht in der Liste --fehlend."""
    wo, aus = d["_datei"], d["uebersetzt_aus"]
    andere = [l for l in SPRACHEN if l != lang]
    if aus not in andere:
        fehler.append(f"{wo}: 'uebersetzt_aus' nennt die Sprache der Originalfassung ({' oder '.join(andere)})")
        return
    key = schluessel(art, d)
    originale = [l for l in SPRACHEN
                 if any(schluessel(art, x) == key and "uebersetzt_aus" not in x for x in dateien_von(welt, l, art))]
    o = d.get("_original")
    if not o:
        fehler.append(f"{wo}: keine Originalfassung in der Sprache '{aus}' gefunden")
        return
    if originale[0] != aus:
        fehler.append(f"{wo}: übersetzt wird aus der Originalfassung '{originale[0]}', nicht aus '{aus}'")
    if not isinstance(d.get("original"), str):
        fehler.append(f"{wo}: Feld 'original' fehlt. Die Prüfsumme nennt: python3 build.py --pruefsumme {o['_datei']}")
        return
    if d.get("_veraltet"):
        return
    ohne = {"uebersetzt_aus", "original", "geprueft"} | ({"name", "im", "des"} if art == "k" else set())

    def felder(x):
        return {k for k in x if not k.startswith("_") and k not in ohne}

    def gleich_wie(a, pfad):
        fehler.append(f"{wo}, {pfad}: muss gleich sein wie in der Originalfassung: {json.dumps(a, ensure_ascii=False)}")

    def vergleiche(a, b, pfad):
        if isinstance(a, dict) and isinstance(b, dict):
            fehlt, zuviel = felder(a) - felder(b), felder(b) - felder(a)
            if fehlt:
                fehler.append(f"{wo}, {pfad or 'Datei'}: Felder der Originalfassung fehlen: {', '.join(sorted(fehlt))}")
            if zuviel:
                fehler.append(f"{wo}, {pfad or 'Datei'}: Felder, die die Originalfassung nicht hat: {', '.join(sorted(zuviel))}")
            for k in sorted(felder(a) & felder(b)):
                unter = f"{pfad}.{k}" if pfad else k
                if k in GLEICH or k.endswith("quellen"):
                    if a[k] != b[k] or type(a[k]) is not type(b[k]):
                        gleich_wie(a[k], unter)
                else:
                    vergleiche(a[k], b[k], unter)
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                fehler.append(f"{wo}, {pfad}: {len(b)} Einträge, die Originalfassung hat {len(a)}")
            else:
                for i, (x, y) in enumerate(zip(a, b)):
                    vergleiche(x, y, f"{pfad}[{i + 1}]")
        elif isinstance(a, str) and isinstance(b, str):
            if ziffern(a) != ziffern(b):
                fehler.append(f"{wo}, {pfad}: Zahlen weichen ab. Originalfassung {ziffern(a)}: «{a[:90]}». "
                              f"Übersetzung {ziffern(b)}: «{b[:90]}»")
            elif a.strip() and not b.strip():
                fehler.append(f"{wo}, {pfad}: Text fehlt")
            elif a == b and pfad.rsplit(".", 1)[-1] == "text" and len(a) >= 40:
                fehler.append(f"{wo}, {pfad}: Text ist nicht übersetzt")
        elif a != b or type(a) is not type(b):
            gleich_wie(a, pfad)

    vergleiche(o, d, "")


def pruefe(quellen, welt, bund, orte):
    fehler = list(LADEFEHLER)
    alle = {kid for kid, _ in KANTONE_ALLE}
    verzeichnis = {x[0]: x for x in orte.get("gemeinden", [])}

    def qs(keys, wo):
        if not keys:
            fehler.append(f"{wo}: keine Quelle angegeben")
            return
        for key in keys:
            if key not in quellen:
                fehler.append(f"{wo}: Quelle '{key}' fehlt in data/quellen.json und data/quellen/")

    def datum(wert, wo):
        try:
            d = date.fromisoformat(str(wert))
        except ValueError:
            fehler.append(f"{wo}: 'geprueft' ist kein Datum im Format JJJJ-MM-TT")
            return
        if d > heute():
            fehler.append(f"{wo}: 'geprueft' liegt in der Zukunft")

    def karte(k, wo, marke_pflicht):
        name = k.get("titel", "?")
        for feld in ("titel", "wert", "text"):
            if not str(k.get(feld, "")).strip():
                fehler.append(f"{wo}: Karte '{name}' ohne '{feld}'")
        if marke_pflicht or "marke" in k:
            if not k.get("marke"):
                fehler.append(f"{wo}: Karte '{name}' ohne 'marke'")
            if k.get("ton") not in TOENE:
                fehler.append(f"{wo}: Karte '{name}' hat keinen gültigen 'ton' {sorted(TOENE)}")
        if "mehr" in k and not (k["mehr"].get("titel") and k["mehr"].get("punkte")):
            fehler.append(f"{wo}: Karte '{name}': 'mehr' braucht 'titel' und 'punkte'")
        qs(k.get("quellen"), f"{wo}, Karte '{name}'")

    for key, q in quellen.items():
        for feld in ("kurz", "lang", "url"):
            if not str(q.get(feld, "")).strip():
                fehler.append(f"Quelle '{key}' ohne '{feld}'")
        if not str(q.get("url", "")).startswith("https://"):
            fehler.append(f"Quelle '{key}': URL muss mit https:// beginnen")
        if "uebersicht" in q and not str(q["uebersicht"]).startswith("https://"):
            # Seite, die das Dokument verlinkt. Liest nur der Änderungswächter (tools/wandel.py).
            fehler.append(f"Quelle '{key}': 'uebersicht' muss eine Adresse mit https:// sein")

    for lang in SPRACHEN:
        kantone, gemeinden = welt[lang]["k"], welt[lang]["g"]
        ordner = str(datenordner(lang).relative_to(ROOT))
        ids = set()
        for k in kantone:
            wo = k["_datei"]
            fehlt = [f for f in ("id", "name", "kurz", "im", "des", "geprueft", "wald", "leine",
                                 "verbot", "karten", "vergleich") if f not in k]
            if fehlt:
                fehler.append(f"{wo}: Felder fehlen: {', '.join(fehlt)}")
                continue
            kid = k["id"]
            if not SLUG.match(kid) or kid in RESERVIERT:
                fehler.append(f"{wo}: id '{kid}' ist ungültig oder reserviert")
            if kid not in alle:
                fehler.append(f"{wo}: id '{kid}' ist kein Kantonskürzel")
            if Path(wo).stem != kid:
                fehler.append(f"{wo}: Dateiname und id stimmen nicht überein")
            if k["kurz"] != kid.upper():
                fehler.append(f"{wo}: 'kurz' muss '{kid.upper()}' sein")
            ids.add(kid)
            datum(k["geprueft"], wo)
            w = k["wald"]
            qs(w.get("quellen"), f"{wo}, wald")
            if w.get("saison"):
                if not (MMTT.match(str(w.get("von", ""))) and MMTT.match(str(w.get("bis", "")))):
                    fehler.append(f"{wo}, wald: 'von' und 'bis' im Format MM-TT angeben")
                elif w["von"] >= w["bis"]:
                    fehler.append(f"{wo}, wald: 'von' muss vor 'bis' liegen")
                if not w.get("wo"):
                    fehler.append(f"{wo}, wald: 'wo' fehlt")
            elif not w.get("text"):
                fehler.append(f"{wo}, wald: ohne Saison braucht es 'text'")
            if "ganzjaehrig" in w and (w.get("saison") or w["ganzjaehrig"] is not True):
                fehler.append(f"{wo}, wald: 'ganzjaehrig' gibt es nur als true und nur mit 'saison': false")
            if "titel" in w and (w.get("saison") or w.get("ganzjaehrig") or not str(w["titel"]).strip()):
                fehler.append(f"{wo}, wald: 'titel' gibt es nur ohne Saison und ohne 'ganzjaehrig'")
            for teil in ("leine", "verbot"):
                if not k[teil].get("punkte"):
                    fehler.append(f"{wo}, {teil}: 'punkte' fehlt")
                qs(k[teil].get("quellen"), f"{wo}, {teil}")
            for c in k["karten"]:
                karte(c, wo, True)
            if [c.get("titel") for c in k["karten"]] != KARTEN_TITEL[lang]:
                fehler.append(f"{wo}: 'karten' braucht genau diese sechs Karten in dieser Reihenfolge: "
                              + ", ".join(KARTEN_TITEL[lang]))
            for key, titel in VERGLEICH:
                if not str(k["vergleich"].get(key, "")).strip():
                    fehler.append(f"{wo}, vergleich: '{key}' ({titel}) fehlt")
            if "umzug" in k:
                if not k["umzug"].get("text"):
                    fehler.append(f"{wo}, umzug: 'text' fehlt")
                qs(k["umzug"].get("quellen"), f"{wo}, umzug")
            for feld in FELDER:
                if feld not in k:
                    continue
                v = k[feld]
                if not isinstance(v, dict) or not str(v.get("text", "")).strip():
                    fehler.append(f"{wo}, {feld}: 'text' fehlt")
                    v = {}
                if "punkte" in v and not (isinstance(v["punkte"], list) and v["punkte"]
                                          and all(isinstance(p, str) and p.strip() for p in v["punkte"])):
                    fehler.append(f"{wo}, {feld}: 'punkte' ist eine Liste mit mindestens einem Text oder fehlt ganz")
                qs(v.get("quellen"), f"{wo}, {feld}")
            if "durchsicht" in k:
                dv = k["durchsicht"]
                if not isinstance(dv, dict) or set(dv) != {"wer", "datum"}:
                    fehler.append(f"{wo}, durchsicht: genau die Schlüssel 'wer' und 'datum', zum Beispiel "
                                  '{"wer": "vom Veterinärdienst des Kantons Luzern", "datum": "2026-11-26"}')
                else:
                    if not (isinstance(dv["wer"], str) and dv["wer"].strip()):
                        fehler.append(f"{wo}, durchsicht: 'wer' fehlt oder ist leer")
                    try:
                        dd = date.fromisoformat(str(dv["datum"]))
                    except ValueError:
                        fehler.append(f"{wo}, durchsicht: 'datum' ist kein Datum im Format JJJJ-MM-TT")
                    else:
                        if dd > heute():
                            fehler.append(f"{wo}, durchsicht: 'datum' liegt in der Zukunft")

        gesehen = set()
        for g in gemeinden:
            wo = g["_datei"]
            fehlt = [f for f in ("id", "kanton", "bfs", "name", "ort", "in_ort", "geprueft", "karten") if f not in g]
            if fehlt:
                fehler.append(f"{wo}: Felder fehlen: {', '.join(fehlt)}")
                continue
            eintrag = verzeichnis.get(g["bfs"])
            if not eintrag:
                fehler.append(f"{wo}: 'bfs' {g['bfs']} steht nicht in data/orte.json")
            elif eintrag[2] != g["kanton"]:
                fehler.append(f"{wo}: 'bfs' {g['bfs']} ({eintrag[1]}) liegt laut data/orte.json im Kanton {eintrag[2].upper()}")
            if sum(1 for x in gemeinden if x.get("bfs") == g["bfs"]) > 1:
                fehler.append(f"{wo}: 'bfs' {g['bfs']} kommt in mehreren Gemeinde-Dateien vor")
            if g["kanton"] not in ids:
                fehler.append(f"{wo}: Kanton '{g['kanton']}' hat keine Datei in {ordner}/kantone/")
            if Path(wo).parent.name != g["kanton"]:
                fehler.append(f"{wo}: Datei liegt nicht im Ordner ihres Kantons")
            if not SLUG.match(g["id"]) or Path(wo).stem != g["id"]:
                fehler.append(f"{wo}: id ungültig oder ungleich Dateiname")
            if (g["kanton"], g["id"]) in gesehen:
                fehler.append(f"{wo}: Gemeinde doppelt vorhanden")
            gesehen.add((g["kanton"], g["id"]))
            datum(g["geprueft"], wo)
            zonen = g.get("freilaufzonen", [])
            if zonen:
                qs(g.get("freilaufzonen_quellen"), f"{wo}, freilaufzonen")
                for z in zonen:
                    if not (z.get("name") and z.get("text")):
                        fehler.append(f"{wo}: Freilaufzone braucht 'name' und 'text'")
            for c in g["karten"]:
                karte(c, wo, False)
            if len(zonen) + len(g["karten"]) < MIN_LOKAL:
                fehler.append(f"{wo}: weniger als {MIN_LOKAL} belegte lokale Angaben. "
                              "Für diese Gemeinde keine eigene Seite anlegen.")
    for lang in SPRACHEN:
        for art in ("k", "g", "b"):
            for d in dateien_von(welt, lang, art):
                if "uebersetzt_aus" in d:
                    pruefe_uebersetzung(d, art, lang, welt, fehler)
                elif lang in NUR_UEBERSETZT:
                    fehler.append(f"{d['_datei']}: In dieser Sprache gibt es keine Originalfassung. "
                                  "Die Datei braucht 'uebersetzt_aus' und 'original'.")
    if not bund:
        fehler.append("data/schweiz.json fehlt")
    for b in (welt[lang].get("b") for lang in SPRACHEN):
        if not b:
            continue
        wo = b["_datei"]
        if "geprueft" not in b or not b.get("karten"):
            fehler.append(f"{wo}: 'geprueft' und 'karten' sind Pflicht")
        else:
            datum(b["geprueft"], wo)
            for c in b["karten"]:
                karte(c, wo, True)
            for t in THEMEN:
                n = sum(1 for c in b["karten"] if c.get("id") == t["id"])
                if t.get("feld") and not t.get("ruht") and n != 1:
                    fehler.append(f"{wo}: genau eine Karte braucht \"id\": \"{t['id']}\" (Themenseite /thema/{t['id']}/)")
                elif t.get("ruht") and n > 1:
                    fehler.append(f"{wo}: höchstens eine Karte darf \"id\": \"{t['id']}\" tragen (Themenseite /thema/{t['id']}/)")
        if "themen" in b:  # Themen nur des Bundes (Reisen): {"<bund>": {"text": wahlweise, "karten": mindestens zwei}}
            if not isinstance(b["themen"], dict) or not b["themen"]:
                fehler.append(f"{wo}, themen: ein Objekt mit den Schlüsseln {', '.join(BUND_THEMEN)}")
            else:
                for name, block in b["themen"].items():
                    ort = f"{wo}, themen.{name}"
                    if name not in BUND_THEMEN:
                        fehler.append(f"{ort}: unbekanntes Thema (möglich: {', '.join(BUND_THEMEN)})")
                        continue
                    if not isinstance(block, dict) or set(block) - {"text", "karten"}:
                        fehler.append(f"{ort}: nur die Schlüssel 'text' (wahlweise) und 'karten'")
                        continue
                    if "text" in block and not (isinstance(block["text"], str) and block["text"].strip()):
                        fehler.append(f"{ort}: 'text' ist leer. Ganz weglassen oder ein bis drei Sätze")
                    karten = block.get("karten")
                    if not isinstance(karten, list) or len(karten) < 2 or not all(isinstance(c, dict) for c in karten):
                        fehler.append(f"{ort}: 'karten' braucht mindestens zwei Karten")
                        continue
                    for c in karten:
                        karte(c, ort, False)
    if len(verzeichnis) < 2000 or {x[2] for x in verzeichnis.values()} != alle:
        fehler.append("data/orte.json: Verzeichnis ist unvollständig (weniger als 2000 Gemeinden oder nicht 26 Kantone)")
    namen = {x[1] for x in verzeichnis.values()}
    for getippt, name in ANDERE_NAMEN.items():
        if name not in namen:
            fehler.append(f"build.py, ANDERE_NAMEN: '{name}' (für '{getippt}') steht nicht in data/orte.json")
    for name in FEST:
        if not (ROOT / name).is_file():
            fehler.append(f"{name}: feste Datei fehlt. Nicht löschen, siehe CLAUDE.md.")
    return fehler


# ------------------------------------------------------- Sprachen und Adressen

def k_sprachen(kid):
    """Sprachen, in denen es die Seite dieses Kantons gibt."""
    return [l for l in SPRACHEN if any(k["id"] == kid for k in W[l]["k"])]


def k_pfad(lang, kid):
    return f"{PRAEFIX[lang]}/{kid}/"


def g_pfad(lang, g):
    return f'{PRAEFIX[lang]}/{g["kanton"]}/{g["id"]}/'


def g_sprachen(bfs):
    """Adressen der Seiten dieser Gemeinde je Sprache."""
    return {l: g_pfad(l, g) for l in SPRACHEN for g in W[l]["g"] if g["bfs"] == bfs}


def karten_geo(g):
    """Geodaten zur Karte der Hundezonen dieser Gemeinde oder None."""
    return GEO.get(f'{g["kanton"]}-{g["id"]}')


def karte_pfad(lang, g):
    return g_pfad(lang, g) + "karte/"


def k_ziel(kid):
    """Beste Fassung des Kantons für die Sprache der Seite: (Sprache, Adresse) oder None."""
    da = k_sprachen(kid)
    if not da:
        return None
    lang = LANG if LANG in da else da[0]
    return lang, k_pfad(lang, kid)


def bund_ziel():
    """Seite mit den Regeln des Bundes für die Sprache der Seite: (Sprache, Adresse)."""
    lang = LANG if W[LANG].get("b") else "de"
    return lang, PRAEFIX[lang] + "/schweiz/"


def thema_pfad(tid):
    return f"{PRAEFIX[LANG]}/thema/{tid}/"


def thema_da(t, lang=None):
    """Hat das Thema in dieser Sprache Daten? Ein Thema mit 'bund', wenn schweiz.json den Block 'themen.<bund>' hat.
    Ein Thema mit 'ruht', wenn schweiz.json eine Karte mit seiner id hat oder ein Kanton das Feld. Alle anderen immer.
    Ohne Daten gibt es in der Sprache keine Seite, keinen Link, keinen Abschnitt und keinen Eintrag in Sitemap und Suche."""
    lang = lang or LANG
    b = W[lang].get("b") or {}
    if t.get("bund"):
        return bool((b.get("themen") or {}).get(t["bund"]))
    if t.get("ruht"):
        return (any(c.get("id") == t["id"] for c in b.get("karten", []))
                or any(k.get(t["feld"]) for k in W[lang]["k"]))
    return True


def themen_da():
    """Die Themen mit Daten in der Sprache der Seite, in der Reihenfolge von THEMEN."""
    return [t for t in THEMEN if thema_da(t)]


def thema_alt(t):
    """Sprachfassungen einer Themenseite für hreflang und Sprachwahl: Sprachen mit Kantonen, in denen das Thema Daten hat."""
    return {l: f'{PRAEFIX[l]}/thema/{t["id"]}/' for l in SPRACHEN if W[l]["k"] and thema_da(t, l)}


def in_sprache(lang):
    """Zusatz hinter einem Link, der auf eine Seite in einer anderen Sprache führt: « (französisch)»."""
    return "" if lang == LANG else f' ({S["sprache"][lang]})'


def gemeinden_von(kid):
    """Gemeinden eines Kantons mit lokalen Regeln, jede einmal: [(Sprache, Gemeinde)]. Bevorzugt die
    Fassung in der Sprache der Seite, alphabetisch nach dem Ortsnamen."""
    da = {}
    for lang in [LANG] + [l for l in SPRACHEN if l != LANG]:
        for g in W[lang]["g"]:
            if g["kanton"] == kid:
                da.setdefault(g["bfs"], (lang, g))
    return sorted(da.values(), key=lambda x: ohne_akzent(x[1]["ort"]))


def erfasste():
    """Kürzel aller Kantone, die in mindestens einer Sprache eine Seite haben."""
    return [kid for kid, _ in KANTONE_ALLE if k_sprachen(kid)]


def ohne_akzent(s):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()


# ------------------------------------------------------------------ Bausteine

def de_datum(iso):
    d = date.fromisoformat(iso)
    return f"{d.day:02d}.{d.month:02d}.{d.year}"


def tag_monat(mmtt, lang="de"):
    m, t = (int(x) for x in mmtt.split("-"))
    monat = TEXTE[lang]["monate"][m - 1]
    if lang == "de":
        return f"{t}. {monat}"
    erster = TEXTE[lang]["heute"]["erster"]
    return f"{erster if t == 1 and erster else t} {monat}"


def daten_wald(w):
    """Platzhalter für die Texte zur Leinenzeit. Italienisch braucht «dal» und «al» mit Apostroph vor 8 und 11."""
    def it(vor, mmtt):
        return (vor + "l'" if int(mmtt.split("-")[1]) in (8, 11) else vor + " ") + tag_monat(mmtt, "it")
    return {"von": tag_monat(w["von"], LANG), "bis": tag_monat(w["bis"], LANG), "wo": w["wo"],
            "dal_von": it("dal", w["von"]), "al_bis": it("al", w["bis"])}


def tag_im_jahr(mmtt):
    m, t = (int(x) for x in mmtt.split("-"))
    return sum(TAGE[:m - 1]) + t - 1


def qlinks(keys, Q, benutzt):
    for key in keys:
        if key not in benutzt:
            benutzt.append(key)
    wort = S["quellen"] if len(keys) > 1 else S["quelle"]
    links = "".join(f'<a href="{e(Q[k]["url"])}" target="_blank" rel="noopener">{e(Q[k]["kurz"])}</a>'
                    for k in keys)
    return f'<div class="src"><span>{wort}</span>{links}</div>'


def karte_mehr(c):
    """Aufklappliste «mehr» einer Karte (Rassen, Beispiele), leer ohne Eintrag."""
    if not c.get("mehr"):
        return ""
    liste = c["mehr"]["punkte"]
    punkte = "".join(f"<li>{e(p)}</li>" for p in liste)
    # Kurze Einträge wie Rassen stehen in zwei Spalten, ganze Sätze in einer (Median über 50 Zeichen).
    saetze = ' class="saetze"' if sorted(len(p) for p in liste)[len(liste) // 2] > 50 else ""
    return (f'<details class="more"><summary>{e(c["mehr"]["titel"])}</summary>'
            f'<ul{saetze}>{punkte}</ul></details>')


def karte(c, Q, benutzt, link=None, anker=None):
    """link: Adresse, auf die der Kartentitel führt (Themenseiten: zur Kantonsseite).
    anker: feste id der Karte (nur Kantonsseite, KARTEN_ANKER)."""
    kopf = f'<a href="{link}">{e(c["titel"])}</a>' if link else e(c["titel"])
    marke = f'<span class="chip {e(c["ton"])}">{e(c["marke"])}</span>' if c.get("marke") else ""
    kennung = f' id="{anker}"' if anker else ""
    return (f'<article class="card"{kennung}><div class="card-top"><h3 class="card-k">{kopf}</h3>{marke}</div>'
            f'<p class="card-v">{e(c["wert"])}</p><p>{e(c["text"])}</p>{karte_mehr(c)}'
            f'{qlinks(c["quellen"], Q, benutzt)}</article>')


SATZ_ENDE = re.compile(r"(?<=\w\w\w[.!?])\s+(?=[A-ZÄÖÜÉÈÀÂÊÎÔÛÇ«\"'(])")


def erster_satz(text):
    """Teilt einen Text nach dem ersten Satz (mindestens 30 Zeichen): (erster Satz, Rest). Der Rest ist leer, wenn es
    nur einen Satz gibt. Nichts geht verloren: Der erste Satz steht in der summary, der Rest im aufgeklappten Teil."""
    for m in SATZ_ENDE.finditer(text):
        if m.start() >= 30:
            return text[:m.start()], text[m.end():]
    return text, ""


def falte(kennung, titel, marke, kurz, inhalt, klasse="", attr=""):
    """Eine Zeile zum Aufklappen (details.fold): titel, marke (fertiges HTML oder leer), kurz (Text) in der summary,
    darunter inhalt (fertiges HTML). kennung: id des details, Ziel von Ankerlinks (assets/aufklappen.js öffnet es).
    Ohne Skript bleibt der Inhalt mit einem Klick auf die Zeile erreichbar."""
    kid = f' id="{kennung}"' if kennung else ""
    klasse = f"fold {klasse}".strip()
    m = f'<span class="fold-m">{marke}</span>'
    t = f'<span class="fold-t">{e(kurz)}</span>' if kurz else ""
    return (f'<details class="{klasse}"{kid}{attr}><summary><span class="fold-k">{e(titel)}</span>{m}{t}</summary>'
            f'<div class="fold-body">{inhalt}</div></details>')


def wald(k, Q, benutzt, hinweis=None, anker=False, kurz=False):
    """anker: Der Kasten bekommt id="wald" (nur Kantonsseite, Ziel im Abschnitt «Neu einen Hund»).
    kurz: Gemeindeseite. Ohne feste Leinenzeit steht ein langer Text des Kantons zum Aufklappen."""
    w = k["wald"]
    spalten = " ".join(f"{t}fr" for t in TAGE)
    zellen = '<span class="m"></span>' * 12
    monate = "".join(f"<span>{m}</span>" for m in S["mon3"])
    # Texte für assets/heute.js: Datum, Markierung «heute» und der Tagesstatus in der Sprache der Seite
    js = {key: S["heute"][key] for key in ("heute", "datum", "punkt", "erster")}
    js["mon"], js["wt"] = S["monate"], S["wochentage"]
    klasse = ""
    if w.get("saison"):
        d = daten_wald(w)
        links = tag_im_jahr(w["von"]) / 365 * 100
        breite = (tag_im_jahr(w["bis"]) + 1 - tag_im_jahr(w["von"])) / 365 * 100
        band = f'<div class="band" style="left:{links:.2f}%;width:{breite:.2f}%"><span>{S["wald_band"]}</span></div>'
        attrs = f' data-saison="1" data-von="{w["von"]}" data-bis="{w["bis"]}" data-wo="{e(w["wo"])}"'
        gross = S["wald_gross"].format(**d)
        text = S["wald_text"].format(**d)
        unter = S["wald_unter"].format(**d)
        aria = S["wald_aria"].format(**d)
        for key in ("tage", "tagen", "in_gross", "letzter", "noch", "aus_gross"):
            js[key] = S["heute"][key]
        js["in_text"] = S["heute"]["in_text"].format(**d)
        js["aus_text"] = S["heute"]["aus_text"].format(**d)
    elif w.get("ganzjaehrig"):  # Leinenpflicht im Wald das ganze Jahr: der Balken ist ganz markiert
        band = f'<div class="band" style="left:0;width:100%"><span>{S["wald_band"]}</span></div>'
        attrs, klasse = ' data-saison="0"', " must"
        gross, text = S["wald_immer_gross"], w["text"]
        unter, aria = S["wald_immer_unter"], S["wald_immer_aria"]
    else:
        band, attrs = "", ' data-saison="0"'
        gross, text = w.get("titel") or S["wald_ohne_gross"], w["text"]
        unter = S["wald_ohne_unter"].format(im=k["im"])
        aria = S["wald_ohne_aria"]
    attrs += f' data-texte="{e(json.dumps(js, ensure_ascii=False, separators=(",", ":")))}"'
    note = f'<p class="today-note">{e(hinweis)}</p>' if hinweis else ""
    kennung = ' id="wald"' if anker else ""
    absatz = f'<p data-heute-text>{e(text)}</p>'
    if kurz and not w.get("saison") and len(text) > WALD_KURZ:
        absatz = (f'<details class="more wald-mehr"><summary>{e(S["blick_wald"].format(im=k["im"]))}</summary>'
                  f'{absatz}</details>')
    status = f'<p class="big{klasse}" data-heute-gross>{e(gross)}</p>{absatz}'
    if w.get("saison"):
        # assets/heute.js ersetzt diese zwei Sätze durch den Stand von heute («Heute keine Leinenpflicht im Wald»).
        # Suchmaschinen führen das Skript aus und zeigten den Satz noch Tage später als Auszug, auch wenn er nicht
        # mehr stimmt. data-nosnippet nimmt ihn aus Auszügen, auch in der Vorschau von KI-Antworten. Die Daten der
        # Leinenzeit stehen weiter unter dem Jahresbalken, im Abschnitt «Neu einen Hund» und in der Beschreibung.
        status = f'<div class="ohne-auszug" data-nosnippet>{status}</div>'
    return (f'<section class="today"{kennung} data-wald{attrs}>'
            f'<div class="today-head"><span class="eyebrow">{S["wald_kopf"]} · {e(k["name"])}</span>'
            '<span class="today-date" data-heute-datum data-nosnippet></span></div>'
            '<div class="today-body"><div class="today-status">'
            f'{status}{note}'
            f'{qlinks(w["quellen"], Q, benutzt)}</div>'
            f'<div class="bar" role="img" aria-label="{e(aria)}">'
            f'<div class="track" style="grid-template-columns:{spalten}">{zellen}{band}</div>'
            f'<div class="months" style="grid-template-columns:{spalten}" aria-hidden="true">{monate}</div>'
            f'<p class="bar-cap">{e(unter)}</p></div></div></section>')


LEINE_OFFEN = 2  # so viele Punkte der Listen «Leine» und «Verbot» stehen offen, der Rest hinter «weitere anzeigen»


def punkte_kurz(punkte):
    """Punkte als Liste: die ersten LEINE_OFFEN offen, der Rest eingeklappt (erst ab zwei weiteren Punkten)."""
    li = lambda liste: "".join(f"<li>{e(p)}</li>" for p in liste)
    if len(punkte) < LEINE_OFFEN + 2:
        return f"<ul>{li(punkte)}</ul>"
    rest = punkte[LEINE_OFFEN:]
    return (f"<ul>{li(punkte[:LEINE_OFFEN])}</ul>"
            f'<details class="more rest"><summary>{e(S["ux3"]["rest"].format(n=len(rest)))}</summary>'
            f"<ul>{li(rest)}</ul></details>")


def regeln(k, Q, benutzt, kompakt=False):
    """Leine und Zutritt im Kanton. kompakt (Gemeindeseite): «Kein Zutritt» steht zugeklappt hinter seiner Überschrift."""
    lead = f'<p>{e(k["verbot"]["einleitung"])}</p>' if k["verbot"].get("einleitung") else ""
    koerper = f'{lead}{punkte_kurz(k["verbot"]["punkte"])}{qlinks(k["verbot"]["quellen"], Q, benutzt)}'
    kopf = f'<span class="chip none">{S["verbot_chip"]}</span>{S["verbot_h3"]}'
    if kompakt:
        verbot = (f'<details class="verbot-zu"><summary><span class="verbot-k">{kopf}</span></summary>'
                  f'<div class="list-card verbot-body">{koerper}</div></details>')
    else:
        verbot = f'<div class="list-card"><h3>{kopf}</h3>{koerper}</div>'
    return (f'<section class="sec" id="leine"><div class="sec-head">'
            f'<h2>{S["regeln_h2"]} {e(k["im"])}</h2></div><div class="split">'
            f'<div class="list-card leash"><h3><span class="chip must">{S["leine_chip"]}</span>{S["leine_h3"]}</h3>'
            f'{punkte_kurz(k["leine"]["punkte"])}{qlinks(k["leine"]["quellen"], Q, benutzt)}</div>'
            f'{verbot}</div></section>')


def kurz_zeilen(k, ziel=""):
    """Die sechs Karten eines Kantons als Zeilen für blick(): Titel, Marke und Kurztext aus 'vergleich'.
    ziel: Adresse der Kantonsseite vor dem Anker (Gemeindeseite), leer auf der Kantonsseite selbst."""
    zeilen = []
    for i, c in enumerate(k["karten"]):
        marke = f'<span class="chip {e(c["ton"])}">{e(c["marke"])}</span>' if c.get("marke") else ""
        key = VERGLEICH_POS[i]
        zeilen.append((f"{ziel}#{KARTEN_ANKER[i]}", c["titel"], marke, k["vergleich"][key] if key else c["wert"]))
    return zeilen


BESCHR_MAX = 300  # so lang wird eine Beschreibung aus Daten höchstens, Suchmaschinen zeigen rund 155 Zeichen


def beschr_aus(name, stand, teile):
    """Beschreibung im Kopf einer Seite (meta description, og:description) aus den Daten der Seite: zuerst der Ort,
    das Prüfdatum und der Hinweis auf die amtlichen Quellen, dann Kurzangaben als (Titel, Wert), das Wichtigste
    zuerst. Keine neue Angabe: Jeder Teil steht so in der Datei. Was über BESCHR_MAX hinausginge, fällt weg, zwei
    Angaben bleiben immer. Der Ort macht jede Beschreibung einmalig, auch bei gleichen Beträgen."""
    punkt = " : " if LANG == "fr" else ": "
    text = S["beschr_kopf"].format(name=name, d=de_datum(stand))
    for n, (titel, wert) in enumerate(teile):
        satz = f"{titel}{punkt}{wert}".rstrip(".") + "."
        if n >= 2 and len(text) + 1 + len(satz) > BESCHR_MAX:
            break
        text += " " + satz
    return text


def beschr_kanton(k):
    """Kantonsseite: die Kurzangaben aus 'vergleich' in der Reihenfolge, in der gesucht wird (Search Console,
    17. Dezember 2026): Leine im Wald, Hundesteuer, Kurs, Rassen, Haftpflicht."""
    teile = [(S["themen"]["leinenpflicht-wald"]["name"], k["vergleich"]["wald"])]
    teile += [(k["karten"][VERGLEICH_POS.index(key)]["titel"], k["vergleich"][key])
              for key in ("steuer", "kurs", "rassen", "haft")]
    return beschr_aus(k["name"], k["geprueft"], teile)


def beschr_gemeinde(g, k, stand):
    """Gemeindeseite: die lokalen Karten mit ihrem 'wert', dazu die Leine im Wald des Kantons."""
    teile = [(c["titel"], c["wert"]) for c in g["karten"]]
    teile.append((S["themen"]["leinenpflicht-wald"]["name"], k["vergleich"]["wald"]))
    return beschr_aus(g["name"], stand, teile)


def pflichten(k, Q, benutzt):
    """Kantonsseite: die sechs Pflichten als Zeilen zum Aufklappen. Die summary zeigt Titel, Marke und Kurztext,
    aufgeklappt stehen Wert, ausführlicher Text, Liste und Quellen der Karte. Jede Zeile trägt den Anker der Karte."""
    zeilen = []
    for (href, titel, marke, kurz), c in zip(kurz_zeilen(k), k["karten"]):
        koerper = (f'<p class="card-v">{e(c["wert"])}</p><p>{e(c["text"])}</p>{karte_mehr(c)}'
                   f'{qlinks(c["quellen"], Q, benutzt)}')
        zeilen.append(falte(href[1:], titel, marke, kurz, koerper))
    if k.get("umzug"):  # eine Zeile am Ende der Liste, Überschrift fürs Verzeichnis der Suche über fold-k
        kurz, rest = erster_satz(k["umzug"]["text"])
        zeilen.append(falte("umzug", S["umzug"].format(name=k["name"], im=k["im"]).rstrip(" :"), "", kurz,
                            (f'<p>{e(rest)}</p>' if rest else "") + qlinks(k["umzug"]["quellen"], Q, benutzt),
                            klasse="fold-umzug"))
    titel = f'{S["pflichten_h2"]} {k["im"]}'
    return (f'<section class="sec" id="pflichten"><div class="sec-head">'
            f'<h2>{e(titel)}</h2></div>'
            f'<div class="folds" data-folds>{"".join(zeilen)}</div>'
            f'{vergleich_verweis(k, bei_umzug=True)}</section>')


def sprungleiste(ziele, fest=False):
    """Leiste «Auf dieser Seite»: beim Bund nach der Einleitung, beim Kanton nach der Tafel «Leine im Wald»,
    damit deren Status am Telefon im ersten Bildschirm bleibt. ziele: Schlüssel aus S["sprung"],
    zugleich die id des Abschnitts, in der Reihenfolge der Seite."""
    sp = S["sprung"]
    links = "".join(f'<a href="#{z}">{e(sp[z])}</a>' for z in ziele)
    klasse = "sprung sprung-fest" if fest else "sprung"  # fest: bleibt beim Scrollen unter der Kopfzeile stehen (Kanton)
    return (f'<nav class="{klasse}" aria-label="{e(sp["label"])}"><span class="sprung-k" aria-hidden="true">'
            f'{e(sp["label"])}</span>{links}</nav>')


def lokal(g, Q, benutzt):
    """Gemeindeseite: lokale Regeln als Zeilen zum Aufklappen. Die summary zeigt Titel, Marke und den Wert der Karte,
    aufgeklappt stehen Text, Liste und Quellen. Die Anker #lokal-1 ff. und #freilauf öffnen die Zeile (aufklappen.js)."""
    intro = f'<p>{e(g["einleitung"])}</p>' if g.get("einleitung") else ""
    zonen = ""
    if g.get("freilaufzonen"):
        teile = []
        for z in g["freilaufzonen"]:
            marken = "".join(f'<span class="chip free">{e(m)}</span>' for m in z.get("marken", []))
            marken = f'<div class="tags">{marken}</div>' if marken else ""
            teile.append(f'<article class="zone"><div class="zone-name">{e(z["name"])}</div>{marken}'
                         f'<p>{e(z["text"])}</p></article>')
        zonen = falte("freilauf", S["freilauf"], "", ", ".join(z["name"] for z in g["freilaufzonen"]),
                      f'<div class="zones">{"".join(teile)}</div>{qlinks(g["freilaufzonen_quellen"], Q, benutzt)}',
                      klasse="fold-zonen")
    zur_karte = ""
    if karten_geo(g):
        zur_karte = (f'<p><a class="text-link" href="{karte_pfad(LANG, g)}">'
                     f'{e(S["karte"]["link"].format(in_ort=g["in_ort"]))}</a></p>')
    karten = []
    for i, c in enumerate(g["karten"]):
        marke = f'<span class="chip {e(c["ton"])}">{e(c["marke"])}</span>' if c.get("marke") else ""
        koerper = f'<p>{e(c["text"])}</p>{karte_mehr(c)}{qlinks(c["quellen"], Q, benutzt)}'
        karten.append(falte(f"lokal-{i + 1}", c["titel"], marke, c["wert"], koerper))
    return (f'<section class="sec" data-lokal><div class="sec-head">'
            f'<h2>{e(S["lokal_h2"].format(in_ort=g["in_ort"]))}</h2>{intro}</div>{zur_karte}'
            f'<div class="folds{"" if any(c.get("marke") for c in g["karten"]) else " ohne-marke"}" data-folds>'
            f'{"".join(karten)}{zonen}</div></section>')


def blick(zeilen, label, marken=False):
    """Linienliste «Auf einen Blick»: je Zeile ein Link mit Titel, wahlweise eine Marke, dazu ein Kurztext.
    zeilen: (href, titel, marke_html, text). marken: Spalte für Marken (Kanton kurz auf der Gemeindeseite)."""
    li = "".join(f'<li class="blick-z"><a class="blick-k" href="{e(h)}">{e(t)}</a>{m}'
                 f'<span class="blick-t">{e(x)}</span></li>' for h, t, m, x in zeilen)
    klasse = "blick mit-marke" if marken else "blick"
    return f'<ul class="{klasse}" role="list" aria-label="{e(label)}" data-blick>{li}</ul>'


def pflichten_kurz(k, Q, benutzt):
    """Gemeindeseite: die sechs Karten des Kantons als Kurzzeilen mit Link auf die Kantonsseite,
    darunter alle Karten und der Kasten zum Umzug unverändert zum Aufklappen."""
    zeilen = kurz_zeilen(k, k_pfad(LANG, k["id"]))
    karten = "".join(karte(c, Q, benutzt) for c in k["karten"])
    umzug = ""
    if k.get("umzug"):
        umzug = (f'<div class="callout"><p><strong>{e(S["umzug"].format(name=k["name"], im=k["im"]))}</strong> '
                 f'{e(k["umzug"]["text"])}</p>{qlinks(k["umzug"]["quellen"], Q, benutzt)}</div>')
    titel = f'{S["pflichten_h2"]} {k["im"]}'
    return (f'<section class="sec"><div class="sec-head"><h2>{e(titel)}</h2></div>'
            f'{blick(zeilen, titel, marken=True)}'
            f'<details class="more alle-karten" data-kanton-karten><summary>{e(S["kt_alle"])}</summary>'
            f'<div class="cards">{karten}</div>{umzug}</details></section>')


def hinweis_uebersetzung(d, art):
    """Hinweis unter dem Titel einer übersetzten Seite, mit Link zur Originalfassung. art: 'k' oder 'g'."""
    aus = d.get("uebersetzt_aus")
    if not aus:
        return ""
    ziel = {"k": lambda: k_pfad(aus, d["id"]), "g": lambda: g_pfad(aus, d),
            "b": lambda: PRAEFIX[aus] + "/schweiz/"}[art]()
    alt = f' <strong>{S["ueb_alt"]}</strong>' if d.get("_veraltet") else ""
    return (f'<p class="transl" data-uebersetzung>{S["ueb"][aus]}{alt} '
            f'<a href="{ziel}" hreflang="{HTMLLANG[aus]}">{S["ueb_link"][aus]}</a></p>')


def hinweis_seite():
    """Sprachen ohne Originalfassungen (Englisch): Hinweis auf den Seiten ohne eigene Datendatei (Startseite,
    Themen, Quellen, «Über diese Seite», Karte, Fehlerseite), dass die Seiten Übersetzungen sind. Text 'ueb_seite'.
    Kein data-uebersetzung: Das tragen nur Seiten, deren Datei übersetzt ist."""
    return f'<p class="transl">{e(S["ueb_seite"])}</p>' if S.get("ueb_seite") else ""


def hinweis_durchsicht(k):
    """Hinweis, dass ein Amt die Zusammenfassung durchgesehen hat (wahlweises Feld 'durchsicht').
    Nur mit schriftlichem Einverständnis des Amts, siehe Handbuch, «Datenfelder Kanton»."""
    d = k.get("durchsicht")
    if not d:
        return ""
    j, m, t = (int(x) for x in d["datum"].split("-"))
    datum = tag_monat(f"{m:02d}-{t:02d}", LANG) + f" {j}"
    return (f'<p class="transl" data-durchsicht>'
            f'{e(S["durchsicht"].format(datum=datum, wer=d["wer"]))}</p>')


def tafel(href, name, unter="", aktiv=False, klasse="", code=""):
    """code: Kürzel des Kantons, steht im Register als Kennung vor dem Namen."""
    cur = ' aria-current="page"' if aktiv else ""
    art = f"dest {klasse}".strip()
    sub = f'<span class="dest-sub">{e(unter)}</span>' if unter else ""
    kenn = f'<span class="dest-code" aria-hidden="true">{e(code)}</span>' if code else ""
    return f'<a class="{art}" href="{href}"{cur}>{kenn}<span class="dest-name">{e(name)}</span>{sub}</a>'


def gemeinde_tafel_liste(kid, ohne=None):
    """Tafeln zu den Gemeinden eines Kantons mit ihrem kurzen Ortsnamen, eine Zeichenkette je Tafel. Führt eine Tafel
    auf eine Seite in einer anderen Sprache, nennt sie die Sprache. ohne: BFS-Nummer der Gemeinde, auf deren
    Seite die Tafeln stehen."""
    return [tafel(g_pfad(lang, g), g["ort"], "" if lang == LANG else S["sprache"][lang])
            for lang, g in gemeinden_von(kid) if g["bfs"] != ohne]


def gemeinde_tafeln(kid, ohne=None):
    return "".join(gemeinde_tafel_liste(kid, ohne))


GM_MIN_FILTER = 8  # Gemeindeseite: ab so vielen weiteren Orten stehen sie eingeklappt mit Filterfeld
GM_ZEIGE = 12  # Kantonsseite: so viele Gemeinden stehen offen, der Rest hinter «Alle N anzeigen»
FILTER_SKRIPT = '<script src="/assets/filter.js" defer></script>\n'


def gemeinde_filter(tafeln, zeige, nr):
    """Gemeinden eines Kantons mit Filterfeld. Die ersten 'zeige' Tafeln stehen offen, der Rest in einem details
    «Alle N anzeigen» (ohne Skript bedienbar). Alle Links stehen im HTML. Das Filterfeld zeigt erst assets/filter.js.
    Bei höchstens 'zeige' Tafeln gibt es weder Feld noch details. nr: macht die id des Felds eindeutig."""
    if not tafeln:
        return ""
    T = S["ux3"]
    liste = lambda t: f'<div class="plates liste" data-filter-gruppe>{"".join(t)}</div>'
    if len(tafeln) <= zeige:
        return liste(tafeln)
    offen, rest = tafeln[:zeige], tafeln[zeige:]
    kopf = (f'<div class="filter-kopf" data-filter-kopf hidden><label class="gm-label" for="filter-{nr}">{e(T["filter"])}</label>'
            f'<input class="filter-feld" id="filter-{nr}" type="search" autocomplete="off" autocapitalize="off" '
            f'spellcheck="false" enterkeyhint="search" data-filter-feld></div>')
    return (f'<div class="lf" data-filter>{kopf}{liste(offen) if offen else ""}'
            f'<details class="more filter-rest" data-filter-rest><summary>{e(T["alle"].format(n=len(tafeln)))}</summary>'
            f'{liste(rest)}</details>'
            f'<p class="filter-leer" role="status" data-filter-leer data-text="{e(T["leer"])}"></p></div>')


def suche(standort=False):
    """Suchfeld für Gemeinde, Ort, Postleitzahl oder Kanton. Ohne Skript bleibt es unsichtbar.
    Alle Texte stehen in TEXTE, assets/suche.js kennt keine Sprache. standort: Knopf «Standort verwenden» und
    Abschnitt «In deiner Nähe» (nur Startseiten). Der Knopf bleibt versteckt, wenn der Browser keinen Standort kennt."""
    attrs = "".join(f' data-{k}="{e(v)}"' for k, v in S["suche"].items())
    st, knopf, naehe = S["standort"], "", ""
    if standort:
        attrs += "".join(f' data-st-{k}="{e(st[k])}"' for k in ("lade", "ok", "weit", "nein", "fehler", "km", "komma"))
        knopf = ('<p class="standort" data-standort hidden><button type="button" class="dest standort-knopf" id="standort">'
                 f'<span class="dest-name">{e(st["knopf"])}</span></button>'
                 f'<span class="standort-satz">{e(st["satz"])}</span></p>')
        naehe = (f'<div class="naehe" id="naehe" hidden><h2 class="such-h" id="naehe-h">{e(st["h"])}</h2>'
                 f'<p class="naehe-p">{e(st["p"])}</p><div class="plates" id="naehe-orte"></div></div>')
    return (f'<div class="search" data-suche data-lang="{LANG}" data-schweiz="{bund_ziel()[1]}"{attrs} hidden>'
            f'<label for="ortssuche">{S["suche_label"]}</label>'
            '<input id="ortssuche" type="search" autocomplete="off" enterkeyhint="search" '
            f'placeholder="{S["suche_beispiel"]}" aria-describedby="such-status">'
            f'{knopf}'
            '<p class="search-status" id="such-status" role="status"></p>'
            f'{naehe}'
            '<div class="plates" id="treffer"></div>'
            f'<div class="such-seiten" id="seitentreffer" hidden><p class="such-h" id="seiten-h">{S["suche"]["seiten_h"]}</p>'
            '<div class="topics" role="list" aria-labelledby="seiten-h"></div></div></div>'
            f'<noscript><p>{S["suche_noscript"]}</p></noscript>')


def titel_merken(h1, kennung):
    """Titel der Kantons- und Gemeindeseite mit dem Knopf «Ort merken» daneben. kennung ohne Sprache: «zh»,
    «be/lyss». Ohne Skript oder ohne Speicher im Browser bleibt der Knopf versteckt (assets/merken.js)."""
    m = S["merken"]
    return (f'<div class="titel-zeile"><h1>{h1}</h1>'
            f'<button type="button" class="dest merken" data-merken="{e(kennung)}" data-aus="{e(m["aus"])}" '
            f'data-an="{e(m["an"])}" aria-pressed="false" hidden><span class="dest-name">{e(m["aus"])}</span>'
            '</button></div>')


def meine_orte():
    """Startseite: Abschnitt «Meine Orte» unter der Suche. assets/merken.js füllt ihn aus dem Speicher des
    Browsers, Namen und Ziele aus Kantonsraster und Gemeindeverzeichnis derselben Seite."""
    m, su = S["merken"], S["suche"]
    attrs = {"lang": LANG, "praefixe": json.dumps(PRAEFIX, separators=(",", ":")), "kt": su["kt"],
             "lokal": su["lokal"], "kanton": su["kanton"], "entfernen": m["entfernen"],
             "entfernen-label": m["entfernen_label"]}
    attrs.update({f"in-{l}": su[f"in-{l}"] for l in SPRACHEN})
    a = "".join(f' data-{k}="{e(v)}"' for k, v in attrs.items())
    # Namen der Gemeinden (die Startseite führt seit dem 18. Dezember 2026 keine Gemeindeliste mehr): Kennung -> [Name, Sprache]
    verz = {f'{g["kanton"]}/{g["id"]}': [g["ort"], lang] for lang, g in gemeinden_alle()}
    roh = json.dumps(verz, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (f'<div class="meine" data-meine{a} hidden><h2 class="such-h" id="meine-h">{m["h"]}</h2>'
            f'<ul class="meine-liste" aria-labelledby="meine-h"></ul><script type="application/json" data-meine-daten>{roh}</script></div>')


# Suche auf den Seiten: gleichbedeutende Wörter je Sprache, normiert wie such_norm() (klein, ohne Akzente).
# Tippt jemand ein Wort der Gruppe (auch mit anderer Endung, siehe nah() in assets/suche.js, oder mindestens fünf
# Buchstaben seines Anfangs), sucht die Suche jedes Wort der Gruppe. Die Gruppe darf Wörter enthalten, die auf keiner
# Seite stehen: Sie sind das, was Leute tippen («kampfhund», «hundeschule»), und führen zu den Wörtern der Seiten.
# Ein Wort mit «=» löst die Gruppe nur aus und wird selbst nicht gesucht, weil es als Wortanfang zu viel
# Fremdes träfe («=perso» träfe «persona»). Mindestens ein Wort jeder Gruppe muss auf den Seiten stehen,
# sonst lässt build.py die Gruppe weg und nennt sie.
SYNONYME = {
    "de": [["hundesteuer", "hundetaxe", "hundeabgabe", "hundegebuhr", "steuer", "taxe", "hundemarke", "kontrollmarke",
            "=kostet", "=kosten", "=preis", "=teuer"],
           ["leine", "leinenpflicht", "leinenzwang", "leinengebot", "anleinen", "angeleint", "anleinpflicht"],
           ["maulkorb", "maulkorbpflicht", "maulkorbzwang", "beisskorb"],
           ["kot", "hundekot", "hundehaufen", "haufchen", "kotbeutel", "kotsack", "robidog"],
           ["rasse", "rasseliste", "rassenliste", "rassetypenliste", "listenhund", "kampfhund", "hunderasse", "rasseverbot"],
           ["pitbull", "pit"],
           ["haftpflicht", "haftpflichtversicherung", "hundehaftpflicht", "versicherung", "versichern",
            "hundeversicherung"],
           ["kurs", "hundekurs", "kurspflicht", "sachkundenachweis", "skn", "hundeschule", "welpenkurs",
            "erziehungskurs", "hundehalterkurs", "brevet"],
           ["anmeldung", "anmelden", "registrieren", "registrierung", "amicus", "mikrochip", "chip", "chippen",
            "abmelden", "ummelden"],
           ["vermisst", "entlaufen", "weggelaufen", "verloren", "zugelaufen", "fundtier", "findeltier", "fundhund",
            "tiermeldezentrale", "stmz"],
           # Thema «Hunde als Beruf», zwei Gruppen: Betreuen und Züchten. «beruf» steht im Titel der Themenseite und
           # bringt sie nach oben. Nicht in die Gruppe: «bewilligung», «betreuung», «tierheim». Sie stehen auch bei
           # Rassen und bei vermissten Hunden, «Hundepension» fände sonst zuerst die Rasselisten.
           ["hundepension", "tierpension", "pension", "hundetagesstatte", "tagesstatte", "hundehort", "hundesitter",
            "hundesitting", "petsitting", "tiersitter", "hundebetreuung", "betreuungsdienst", "dogwalker", "dogsitter",
            "spazierdienst", "laufdienst", "gewerbsmassig", "beruf", "=sitter", "=sitting", "=walker", "=dog"],
           ["hundezucht", "zucht", "zuchter", "zuchten", "beruf"],
           ["brutzeit", "setzzeit", "schonzeit", "wald"],
           ["freilauf", "freilaufzone", "hundezone", "hundewiese", "hundepark", "hundeauslauf", "auslauf",
            "hundefreilauf", "freilaufflache"],
           ["busse", "ordnungsbusse", "strafe", "bussgeld"],
           ["umzug", "umziehen", "zuzug", "zuziehen", "wegzug", "zugezogen"]],
    "fr": [["impot", "taxe", "medaille", "marque", "vignette", "=coute", "=cout", "=prix", "=combien"],
           ["laisse", "attache", "attacher"],
           ["museliere", "museler", "muselee"],
           ["crotte", "dejections", "excrements", "caca", "ramasser", "sachet", "souillures"],
           ["race", "liste", "dangereux", "dangereuse", "molosse", "combat", "pitbull"],
           ["assurance", "rc", "responsabilite"],
           ["cours", "formation", "education", "attestation", "educateur", "=ecole"],
           ["annoncer", "annonce", "inscription", "inscrire", "enregistrer", "enregistrement", "amicus", "puce",
            "identification", "declarer", "declaration"],
           ["perdu", "disparu", "egare", "errant", "fugue", "=trouve", "=retrouve"],
           ["pension", "garderie", "dogsitter", "petsitting", "promeneur", "=garde", "=gardien", "professionnel",
            "=sitter", "=sitting", "=dog", "=pet"],
           ["elevage", "eleveur", "professionnel"],
           ["foret", "lisiere", "bois"],
           ["amende", "contravention", "sanction", "penalite"],
           ["liberte", "ebats"],
           ["demenagement", "demenager", "arrivee", "emmenager"]],
    "it": [["imposta", "imposte", "tassa", "tasse", "contrassegno", "medaglietta", "=costa", "=costo", "=prezzo",
            "=quanto"],
           ["guinzaglio", "legato", "legare"],
           ["escrementi", "deiezioni", "feci", "bisogni", "cacca", "raccogliere", "sacchetto", "sacchetti"],
           ["razze", "razza", "elenco", "lista", "pericolosi", "pericoloso", "pitbull", "combattimento"],
           ["assicurazione", "assicurazioni", "rc", "responsabilita"],
           ["corso", "corsi", "formazione", "educazione", "attestato", "=scuola"],
           ["notifica", "notificare", "registrazione", "registrare", "annunciare", "annuncio", "iscrizione",
            "amicus", "microchip", "chip"],
           ["smarrito", "scomparso", "fuggito", "scappato", "=perso", "=trovato", "=ritrovato"],
           ["pensione", "asilo", "dogsitter", "petsitter", "accudimento", "=custodia", "profession", "=sitter",
            "=sitting", "=dog", "=pet"],
           ["allevamento", "allevatore", "profession"],
           ["bosco", "boschi", "foresta"],
           ["multa", "multe", "contravvenzione", "sanzione"],
           ["svago", "sgambamento", "sgambatura", "liberta"],
           ["trasloco", "traslocare", "trasferimento", "arrivo"]],
    # Englisch: Gruppen wie oben. «dog» steht auf jeder Seite und ist darum ein Stoppwort.
    "en": [["tax", "taxes", "fee", "fees", "tag", "=cost", "=costs", "=price", "=much"],
           ["leash", "leashes", "lead", "leashed", "=leashing"],
           ["muzzle", "muzzled", "muzzles"],
           ["faeces", "feces", "poo", "poop", "droppings", "mess", "excrement", "bag", "bags"],
           ["breed", "breeds", "list", "listed", "dangerous", "pitbull", "=fighting"],
           ["insurance", "insured", "liability"],
           ["course", "courses", "training", "trainer", "certificate", "=school"],
           ["registration", "register", "registered", "amicus", "microchip", "chip"],
           ["lost", "missing", "runaway", "stray", "=found", "=escaped"],
           ["boarding", "kennel", "kennels", "daycare", "sitter", "sitting", "walker", "walking", "professional",
            "=pet"],
           ["breeding", "breeder", "breeders", "professional"],
           ["forest", "woods", "woodland"],
           ["fine", "fines", "penalty", "penalties"],
           ["free", "=off", "=run"],
           ["moving", "move", "relocation", "=arrival"]],
}
# Gruppen der Themen, die ruhen dürfen (THEMEN mit 'bund' oder 'ruht'): Sie gelten in einer Sprache erst, wenn das Thema
# dort Daten hat (thema_da). Gezählt am 16. Dezember 2026 auf den deutschen Seiten: «wild» (55 Seiten), «jagd» (56),
# «weide» (22) und «ausland» (19) stehen zu oft und lösen die Gruppe nur aus («=»), ebenso Wörter, die als Wortanfang
# Fremdes träfen («=zoll» träfe «Zollikon», «=grenze» «Grenzen»).
SYNONYME_THEMEN = {
    "reisen": {
        "de": [["einreise", "einreisen", "ausreise", "reisen", "heimtierpass", "tollwut", "tollwutimpfung", "=reise",
                "=grenze", "=zoll", "=ferien", "=urlaub", "=ausland"]],
        "fr": [["voyage", "voyager", "passeport", "douane", "rage", "=frontiere", "=etranger", "=vacances", "=entree"]],
        "it": [["viaggio", "viaggi", "viaggiare", "passaporto", "dogana", "rabbia", "=frontiera", "=estero", "=vacanze",
                "=entrata"]],
        "en": [["travel", "travelling", "passport", "rabies", "customs", "=entry", "=border", "=abroad", "=holiday",
                "=holidays"]]},
    "wild": {
        "de": [["wildtier", "wildtiere", "wildruhezone", "wildschutzgebiet", "wildschutz", "weidetiere", "weidevieh", "vieh",
                "nutztiere", "herdenschutzhund", "herdenschutz", "mutterkuh", "wildern", "hetzen", "=wild", "=weide",
                "=kuh", "=kuhe", "=schafe"]],
        "fr": [["faune", "gibier", "sauvage", "paturage", "betail", "troupeau", "=vaches", "=moutons", "=reserve",
                "=district"]],
        "it": [["selvaggina", "selvatici", "selvatica", "fauna", "pascolo", "pascoli", "bestiame", "gregge", "mandria",
                "=mucche", "=pecore", "=bandita", "=riserva"]],
        "en": [["wildlife", "wild", "grazing", "livestock", "cattle", "herd", "herding", "sheep", "cows", "=game",
                "=guardian", "=pasture"]]},
    "aufgabe": {
        "de": [["assistenzhund", "blindenhund", "blindenfuhrhund", "fuhrhund", "diensthund", "polizeihund", "rettungshund",
                "lawinenhund", "suchhund", "therapiehund", "jagdhund", "begleithund", "hundesport", "agility",
                "arbeitshund", "=behindert"]],
        "fr": [["assistance", "aveugle", "sauvetage", "avalanche", "therapie", "agility", "=guide", "=handicap",
                "=policier", "=service"]],
        "it": [["assistenza", "ciechi", "salvataggio", "valanga", "valanghe", "terapia", "agility", "=guida", "=polizia",
                "=servizio"]],
        "en": [["assistance", "rescue", "avalanche", "therapy", "agility", "=guide", "=blind", "=police", "=service",
                "=working", "=disabled", "=sport"]]},
}
# Wörter, die in einer Frage nichts eingrenzen: das Wort für Hund (jede Seite handelt von Hunden) und
# Funktionswörter. Die Suche auf den Seiten lässt sie weg, solange ein anderes Wort übrig bleibt: Aus «Wo darf
# mein Hund frei laufen» wird «frei laufen», aus «cani smarriti» wird «smarriti». Normiert wie such_norm().
# Keine Kürzel von Kantonen und keine Namen von Orten: Die Ortssuche bekommt immer die ganze Eingabe.
STOPPWOERTER = {
    "de": ["hund", "hunde", "hunden", "hundes", "der", "die", "das", "den", "dem", "des", "ein", "eine", "einen",
           "einem", "einer", "mein", "meine", "meinen", "meinem", "und", "oder", "in", "im", "an", "am", "auf", "mit",
           "fur", "bei", "von", "vom", "zu", "zum", "zur", "ist", "sind", "wo", "wie", "was", "wann", "darf", "muss",
           "kann", "ich", "man", "es", "gibt", "gilt", "gelten"],
    "fr": ["chien", "chiens", "mon", "ma", "mes", "le", "la", "les", "un", "une", "des", "du", "de", "d", "l", "en",
           "au", "aux", "a", "et", "ou", "pour", "dans", "sur", "avec", "est", "que", "quoi", "comment", "je", "on",
           "peut", "puis", "quel", "quelle", "quelles", "quels", "faut", "il"],
    "it": ["cane", "cani", "il", "lo", "la", "i", "gli", "le", "un", "uno", "una", "di", "del", "della", "dei",
           "delle", "a", "al", "alla", "da", "in", "nel", "nella", "con", "su", "per", "e", "o", "mio", "mia", "che",
           "come", "dove", "posso", "si", "puo", "devo", "quando"],
    "en": ["dog", "dogs", "my", "the", "a", "an", "of", "in", "on", "at", "to", "for", "with", "and", "or", "is",
           "are", "where", "what", "when", "how", "can", "must", "do", "does", "i", "it", "there", "rules", "rule"],
}
# Zeichen Text je Abschnitt im Verzeichnis der Suche. Der längste Abschnitt hat rund 2300 Zeichen: Die Grenze
# schneidet heute nichts ab, damit die Suche jedes Wort der Seite findet und auf den Themenseiten richtig zählt,
# bei wie vielen Kantonen es steht. Bis 28. November 2026 waren es 450 Zeichen, «Rottweiler» stand so bei 3 statt
# bei 12 Kantonen.
SUCH_TEXT = 4000
SUCH_ARTEN = ("kanton", "gemeinde", "thema", "bund", "ueber")


def such_norm(text):
    """Wie assets/suche.js: klein, ohne Akzente, alles ausser Buchstaben und Ziffern als Leerzeichen."""
    t = unicodedata.normalize("NFD", text.lower())
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in t if not unicodedata.combining(c))).strip()


class SuchLeser(html.parser.HTMLParser):
    """Liest aus einer erzeugten Seite die Abschnitte für das Verzeichnis der Suche: je Überschrift
    (h1 bis h3, Name einer Kantonszeile, Status der Tafel «Leine im Wald», Name einer Freilaufzone) den Text bis
    zur nächsten Überschrift und die id des nächsten Elements, das eine trägt. Übergangen werden Skripte,
    Navigation, Quellenzeilen, Jahresbalken, Tafeln und die Listen «Auf einen Blick», weil sie nur wiederholen
    oder auf andere Seiten zeigen."""
    LEER = {"br", "img", "input", "meta", "link", "hr", "source", "wbr"}
    WEG_TAGS = {"script", "style", "nav", "noscript", "svg", "button", "template"}
    WEG_KLASSEN = {"src", "bar", "today-head", "kt-kopf", "blick", "plates", "facts", "transl", "months", "index", "schritte",
                   "text-link", "q-wahl", "q-liste", "filter-kopf", "filter-leer"}
    WEG_KLASSEN |= {"vg-wahl", "vg-teil"}  # Zwei Kantone vergleichen: nur Titel und Einleitung
    WEG_KLASSEN |= {"rs"}  # Rasse nachschlagen: Bedienung und versteckte Kopien der Karten «Rassen»
    KOPF_KLASSEN = {"kt-name", "big", "zone-name", "callout-k", "fold-k"}
    TRENN_KLASSEN = {"card-v", "kt-wert", "kt-kurz", "chip", "fold-t"}  # nach diesen Elementen steht im Text ein Mittelpunkt

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stapel, self.weg, self.kopf, self.zonen = [], 0, None, False
        self.bloecke = []  # [Überschrift, id, Text]

    def handle_starttag(self, tag, attrs):
        if tag in self.LEER:
            return
        a = dict(attrs)
        klassen = set((a.get("class") or "").split())
        weg = tag in self.WEG_TAGS or bool(klassen & self.WEG_KLASSEN) or "data-blick" in a
        kopf = self.weg == 0 and (tag in ("h1", "h2", "h3") or bool(klassen & self.KOPF_KLASSEN))
        self.stapel.append((tag, a.get("id"), weg, bool(klassen & self.TRENN_KLASSEN)))
        self.zonen = self.zonen or a.get("id") == "freilauf"
        if weg:
            self.weg += 1
        elif kopf and self.kopf is None:
            ziel = next((i for _, i, _, _ in reversed(self.stapel) if i and i != "inhalt"), "")
            if not ziel and self.zonen and "zone-name" in klassen:
                ziel = "freilauf"  # eine Freilaufzone hat keinen eigenen Anker: zur Überschrift der Zonen
            self.bloecke.append(["", ziel, ""])
            self.kopf = len(self.stapel)
        self.handle_data(" ")

    def handle_endtag(self, tag):
        if tag in self.LEER:
            return
        while self.stapel:
            t, _, weg, trenn = self.stapel.pop()
            if weg:
                self.weg -= 1
            if trenn:
                self.handle_data(" · ")
            if self.kopf is not None and len(self.stapel) < self.kopf:
                self.kopf = None
            if t == tag:
                break
        self.handle_data(" ")

    def handle_data(self, data):
        if self.weg or not self.bloecke:
            return
        self.bloecke[-1][0 if self.kopf is not None else 2] += data


def such_eintrag(pfad, art, seite_html):
    """Ein Eintrag des Verzeichnisses: [Adresse, Titel, Art, [[Überschrift, id, Text], ...]].
    Auf der Gemeindeseite zählt nur, was lokal gilt (Titel und Abschnitt data-lokal): Die Regeln des
    Kantons stehen schon auf dessen Seite."""
    main = seite_html[seite_html.index("<main"):seite_html.index("</main>")]
    if art == "gemeinde":
        h1 = re.search(r"<h1>.*?</h1>", main, re.S)
        lokal = re.search(r"<section[^>]*data-lokal.*?</section>", main, re.S)
        main = (h1.group(0) if h1 else "") + (lokal.group(0) if lokal else "")
    leser = SuchLeser()
    leser.feed(main)
    leser.close()
    zusammen = lambda t: re.sub(r"\s+", " ", t).strip()
    bloecke = []
    for h, i, t in leser.bloecke:
        h, t = zusammen(h).rstrip(" :"), zusammen(t)
        if len(t) > SUCH_TEXT:
            t = t[:SUCH_TEXT].rsplit(" ", 1)[0] + " …"
        if h or t:
            bloecke.append([h, i, t])
    titel = bloecke[0][0] if bloecke else ""
    return [pfad, titel, art, bloecke]


def such_verzeichnis(lang, eintraege):
    """Inhalt von assets/suche-<sprache>.json: Seiten und gleichbedeutende Wörter. Eine Gruppe bleibt ganz,
    auch mit Wörtern, die auf keiner Seite stehen: Sie führen von dem, was Leute tippen, zu den Wörtern der
    Seiten. Steht kein Wort der Gruppe auf einer Seite dieser Sprache, fällt sie weg und wird genannt."""
    woerter = set()
    for _, titel, _, bloecke in eintraege:
        woerter.update(such_norm(titel).split())
        for h, _, t in bloecke:
            woerter.update(such_norm(h + " " + t).split())
    gruppen = []
    for gruppe in SYNONYME[lang] + [g for t in themen_da() for g in SYNONYME_THEMEN.get(t["id"], {}).get(lang, [])]:
        if any(x.startswith(w) for w in gruppe if not w.startswith("=") for x in woerter):
            gruppen.append(gruppe)
        else:
            print(f"Hinweis: Suche {lang}: Kein Wort der Gruppe «{', '.join(gruppe)}» steht auf einer Seite, sie fällt weg.")
    return json.dumps({"s": eintraege, "syn": gruppen, "stop": STOPPWOERTER[lang]}, ensure_ascii=False, separators=(",", ":"))


def kantonsraster():
    """Alle 26 Kantone, alphabetisch in der Sprache der Seite. Jede Tafel nennt das Kürzel und die Zahl
    der Gemeinden mit lokalen Regeln. Gibt es die Kantonsseite in der Sprache der Seite nicht, führt
    die Tafel zur Fassung in einer anderen Sprache und nennt diese."""
    namen = KANTONSNAMEN[LANG]
    teile = []
    for kid, _ in sorted(KANTONE_ALLE, key=lambda x: ohne_akzent(namen[x[0]])):
        ziel = k_ziel(kid)
        if not ziel:  # Kanton ohne Seite: Regeln des Bundes
            teile.append(tafel(f"{bund_ziel()[1]}#kt={kid}", namen[kid], "", klasse="wait", code=kid.upper()))
            continue
        unter, n = "", len(gemeinden_von(kid))
        if ziel[0] != LANG:
            unter = S["sprache"][ziel[0]]
        elif n:
            unter = S["n_gemeinden"][n > 1].format(n=n)
        teile.append(tafel(ziel[1], namen[kid], unter, klasse="ok", code=kid.upper()))
    return f'<div class="plates small raster kompakt">{"".join(teile)}</div>'


def ortsindex(orte):
    """Kompakte Liste für die Suche im Browser (assets/orte.json), eine für alle Sprachen.
    k: [Kürzel, {Sprache: Adresse der Kantonsseite}, {Sprache: Name}],
    g: [Gemeindename, Kanton-Nr., {Sprache: Adresse der Gemeinde-Seite} oder 0],
    o: [Ortsname oder 0 (gleich wie Gemeinde), PLZ, Gemeinde-Nr.], a: andere Schreibweisen,
    v: Prüfsumme von o. Liefert dazu die Koordinaten für «Standort verwenden» (assets/orte-koord.json, geladen erst
    nach dem Druck auf den Knopf): v wie oben, c: je Eintrag von o Breite und Länge mal 10'000 als ganze Zahlen,
    hintereinander. Die Prüfsumme sagt dem Skript, ob beide Dateien zum selben Bau gehören."""
    codes = [kid for kid, _ in KANTONE_ALLE]
    reihen = sorted(orte["gemeinden"], key=lambda x: x[0])
    nr = {x[0]: i for i, x in enumerate(reihen)}
    g = [[name, codes.index(kt), g_sprachen(bfs) or 0] for bfs, name, kt in reihen]
    k = [[kid, {l: k_pfad(l, kid) for l in k_sprachen(kid)}, {l: KANTONSNAMEN[l][kid] for l in SPRACHEN}]
         for kid in codes]

    # Das Verzeichnis führt einen Ort bei jeder Gemeinde, in die sein Gebiet hineinreicht, oft nur
    # mit einem schmalen Streifen. Heisst der Ort wie eine Gemeinde, zählt für die Suche nur sie.
    zusatz = re.compile(r"\s*\(?\b(" + "|".join(c.upper() for c in codes) + r")\)?$")

    def kern(name):
        return zusatz.sub("", name).strip().lower()

    gleichnamig = {}
    for bfs, name, kt in reihen:
        gleichnamig.setdefault(kern(name), []).append((bfs, kt))

    def hauptgemeinde(name, bfs):
        kandidaten = gleichnamig.get(kern(name))
        if not kandidaten or any(b == bfs for b, _ in kandidaten):
            return bfs
        im_kanton = [b for b, kt in kandidaten if kt == reihen[nr[bfs]][2]]
        if len(im_kanton) == 1:
            return im_kanton[0]
        m = zusatz.search(name)
        laut_zusatz = [b for b, kt in kandidaten if m and kt == m.group(1).lower()]
        if len(laut_zusatz) == 1:
            return laut_zusatz[0]
        return kandidaten[0][0] if len(kandidaten) == 1 else bfs

    paare, lage = {}, {}
    for name, plz, bfs, *koord in orte["orte"]:
        paare.setdefault((plz, name), set()).add(hauptgemeinde(name, bfs))
        lage[(plz, name, bfs)] = koord
    o, c = [], []
    for (plz, name), menge in sorted(paare.items()):
        eigene = [b for b in menge if kern(reihen[nr[b]][1]) == kern(name)]
        for b in sorted(eigene or menge):
            o.append([0 if kern(reihen[nr[b]][1]) == kern(name) else name, int(plz), nr[b]])
            # Koordinaten des Orts in dieser Gemeinde, sonst die des Teils mit den meisten Adressen
            # (tools/orte.py behält je Eintrag den grössten Adressenanteil, die erste Zeile ist dann die erste Gemeinde)
            ll = lage.get((plz, name, reihen[nr[b]][0])) or next(v for (p2, n2, _), v in lage.items() if (p2, n2) == (plz, name))
            c.extend(round(x * 10000) for x in ll)
    v = hashlib.sha1(json.dumps(o, ensure_ascii=False).encode("utf-8")).hexdigest()[:10]
    return (json.dumps({"k": k, "g": g, "o": o, "a": ANDERE_NAMEN, "v": v}, ensure_ascii=False, separators=(",", ":")),
            json.dumps({"v": v, "c": c}, separators=(",", ":")))


def feld_liste(k, feld, Q, benutzt, text=None):
    """Wahlweises Feld eines Kantons ('vermisst', 'gewerbe') als Linienliste mit Text, Schritten und Quellen.
    text: der Teil des Einleitungstexts, der nicht schon als Kurzzeile in der summary steht (Kantonsseite)."""
    v = k[feld]
    text = v["text"] if text is None else text
    punkte = ("<ul>" + "".join(f"<li>{e(p)}</li>" for p in v["punkte"]) + "</ul>") if v.get("punkte") else ""
    absatz = f"<p>{e(text)}</p>" if text else ""
    return (f'<div class="list-card" data-{feld}>{absatz}{punkte}'
            f'{qlinks(v["quellen"], Q, benutzt)}</div>')


def kt_zeile(k, Q, benutzt, kopf, inhalt, attr="", quellen=()):
    """Themenseite: ein Kanton als Zeile zum Aufklappen (<details id="kt-<kürzel>">). kopf: Inhalt der summary
    nach dem Namen (Marke, Kurztext), ohne Link. inhalt: Absätze unter der summary. Darunter Quellen und der Link
    auf die Kantonsseite. attr: weitere Attribute des details (Seite nach Feld: data-<feld>)."""
    link = (f'<p><a class="text-link" href="{k_pfad(LANG, k["id"])}">'
            f'{e(S["thema"]["zum_kanton"].format(im=kantonsformen(LANG, k["id"])["im"]))}</a></p>')
    return (f'<details class="kt-zeile" id="kt-{k["id"]}"{attr}><summary><span class="kt-name">'
            f'{e(KANTONSNAMEN[LANG][k["id"]])}</span>{kopf}</summary>'
            f'<div class="kt-inhalt">{inhalt}{qlinks(list(quellen), Q, benutzt)}{link}</div></details>')


def uebrige_kantone(ohne, alle=False):
    """Eine Zeile mit Links auf die Kantone dieser Sprache, die auf einer Seite nach Feld keinen Eintrag haben.
    alle: Kein Kanton hat einen Eintrag, die Zeile führt alle auf (Satz 'alle_kt')."""
    if not ohne:
        return ""
    links = ", ".join(f'<a href="{k_pfad(LANG, k["id"])}">{e(KANTONSNAMEN[LANG][k["id"]])}</a>' for k in ohne)
    return f'<p class="more-kt">{S["thema"]["alle_kt" if alle else "uebrige"]} {links}.</p>'


def wald_karte(w):
    """Leine im Wald als Karte für die Themenseite und den Abschnitt «Neu einen Hund»: marke, ton, wert, text."""
    T = S["thema"]
    if w.get("saison"):
        d = daten_wald(w)
        wert = T["wald_wert"].format(**d)
        c = {"marke": S["wald_band"], "ton": "must", "wert": wert[0].upper() + wert[1:],
             "text": T["wald_text"].format(**d)}
    elif w.get("ganzjaehrig"):
        c = {"marke": S["wald_band"], "ton": "must", "wert": T["wald_immer_wert"], "text": w["text"]}
    else:
        c = {"marke": T["wald_ohne"], "ton": "none", "wert": w.get("titel") or S["wald_ohne_gross"],
             "text": w["text"]}
    c["quellen"] = w["quellen"]
    return c


def abschnitt_neuer_hund(k):
    """Abschnitt der Kantonsseite (#neuer-hund): sechs Schritte aus 'karten' und 'wald', je eine Zeile mit Link auf die
    Pflicht oben (der Anker öffnet sie) und der Marke des Kantons. Der Kurztext steht schon dort, hier nicht noch einmal.
    Ob etwas Pflicht ist, sagen nur Marke und Text des Kantons."""
    zeilen = []
    for pos, key in NEU_SCHRITTE:
        if pos is None:
            c, titel, ziel = wald_karte(k["wald"]), S["neu_wald"], "wald"
        else:
            c = k["karten"][pos]
            titel, ziel = c["titel"], KARTEN_ANKER[pos]
        marke = f'<span class="chip {e(c["ton"])}">{e(c["marke"])}</span>' if c.get("marke") else ""
        zeilen.append(f'<li class="schritt"><a class="schritt-k" href="#{ziel}">{e(titel)}</a>{marke}</li>')
    return (f'<section class="sec" id="neuer-hund" data-neuer-hund><div class="sec-head">'
            f'<h2>{e(S["neu_h2"].format(im=k["im"]))}</h2><p>{e(S["neu_p"])}</p></div>'
            f'<ol class="schritte kurz" role="list">{"".join(zeilen)}</ol></section>')


def abschnitt_feld(k, feld, Q, benutzt):
    """Eine Zeile zum Aufklappen (id = Name des Felds) zu einem wahlweisen Feld, nur wenn der Kanton es hat.
    Überschrift aus TEXTE unter '<feld>_h2', als Kurzzeile der erste Satz des Einleitungstexts, der Rest steht
    aufgeklappt, dazu Liste und Quellen. Hat TEXTE einen Satz '<feld>_bund', folgt ein Hinweis auf die Karte
    des Bundes mit derselben id: Beim Beruf legt der Bund die Schwellen fest (mehr als 5 Tiere pro Tag), und manche
    Kantonsseiten nennen sie nicht (St. Gallen, Tessin, Abnahme vom 28. November 2026)."""
    if not k.get(feld):
        return ""
    bund = ""
    if S.get(feld + "_bund"):
        bl, bpfad = bund_ziel()
        bund = (f'<p>{e(S[feld + "_bund"])}</p><p><a class="text-link" href="{bpfad}#{feld}">'
                f'{e(S[feld + "_bund_link"])}{in_sprache(bl)}</a></p>')
    kurz, rest = erster_satz(k[feld]["text"])
    return falte(feld, S[feld + "_h2"].format(im=k["im"]), "", kurz,
                 f'{feld_liste(k, feld, Q, benutzt, rest)}{bund}', klasse="fold-feld")


def abschnitt_mehr(k, Q, benutzt):
    """Kantonsseite (#mehr): die Nebenthemen (Vermisst, Beruf, Wild und Weide, Besondere Aufgabe) zugeklappt unter einer
    Überschrift. Leer, wenn der Kanton keines hat."""
    zeilen = [abschnitt_feld(k, f, Q, benutzt) for f in FELDER]
    zeilen = [z for z in zeilen if z]
    if not zeilen:
        return ""
    return (f'<section class="sec" id="mehr"><div class="sec-head"><h2>{e(S["ux3"]["mehr_h2"].format(im=k["im"]))}</h2></div><div class="folds ohne-marke" data-folds>{"".join(zeilen)}</div></section>')


def themenleiste(ohne=None):
    """Tafeln zu den Themenseiten in der Sprache der Seite. ohne: id der Seite, auf der die Leiste steht."""
    return ('<div class="plates small liste">'
            + "".join(tafel(thema_pfad(t["id"]), S["themen"][t["id"]]["name"],
                                    S["themen"][t["id"]].get("unter", S["thema"]["alle"]))
                      for t in themen_da() if t["id"] != ohne)
            + '</div>')


def andere_kantone(text):
    """Eine Zeile mit den erfassten Kantonen, die es in der Sprache der Seite nicht gibt:
    Link auf ihre Seite und Angabe der Sprache. Leer, wenn es keine gibt."""
    teile = []
    for kid in erfasste():
        lang, pfad = k_ziel(kid)
        if lang != LANG:
            teile.append(f'<a href="{pfad}" hreflang="{HTMLLANG[lang]}">{e(KANTONSNAMEN[LANG][kid])}</a> '
                         f'({S["sprache"][lang]})')
    return f'<p class="more-kt">{text} {", ".join(teile)}.</p>' if teile else ""


def themenkacheln():
    """Startseite: eine Tafel pro Themenseite, mit einem Satz, was man dort findet."""
    teile = []
    for t in themen_da():
        tt = S["themen"][t["id"]]
        teile.append(f'<a class="topic" href="{thema_pfad(t["id"])}"><span class="topic-name">{e(tt["name"])}</span>'
                     f'<span class="topic-text">{e(tt["kurz"])}</span></a>')
    return f'<div class="topics kompakt">{"".join(teile)}</div>'


def gemeindeverzeichnis():
    """Startseite: pro Kanton eine Zeile mit seinen Gemeinden, alphabetisch in der Sprache der Seite."""
    namen = KANTONSNAMEN[LANG]
    zeilen = []
    for kid in sorted(erfasste(), key=lambda x: ohne_akzent(namen[x])):
        gemeinden = gemeinden_von(kid)
        if not gemeinden:
            continue
        links = []
        for lang, g in gemeinden:
            if lang == LANG:
                links.append(f'<li><a href="{g_pfad(lang, g)}">{e(g["ort"])}</a></li>')
            else:
                links.append(f'<li><a href="{g_pfad(lang, g)}" hreflang="{HTMLLANG[lang]}">{e(g["ort"])}</a> '
                             f'<span class="lg">{S["sprache"][lang]}</span></li>')
        zeilen.append(f'<div><dt><a href="{k_ziel(kid)[1]}">{e(namen[kid])}</a></dt>'
                      f'<dd><ul>{"".join(links)}</ul></dd></div>')
    return f'<dl class="index">{"".join(zeilen)}</dl>'


MENUE_SKRIPT = '<script src="/assets/menue.js" defer></script>\n'
GM_SKRIPT = '<script src="/assets/gemeinden.js" defer></script>\n'
LUPE = ('<svg class="kopf-lupe" viewBox="0 0 20 20" width="20" height="20" aria-hidden="true" focusable="false">'
        '<circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<path d="M12.6 12.6 18 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')
PFEIL_OBEN = ('<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true" focusable="false">'
              '<path d="M10 16V4M4.5 9.5 10 4l5.5 5.5" fill="none" stroke="currentColor" stroke-width="2.2" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>')


def menue_punkte():
    """Die Punkte des Hauptmenüs ausser der Suche: [(Schlüssel, Adresse, Text)]. Ein Punkt fehlt, wenn es sein Ziel in der
    Sprache der Seite nicht gibt (Vergleich, Karte, Themenseite «vermisst»)."""
    start, m = PRAEFIX[LANG] + "/", S["menue"]
    punkte = [("orte", f"{start}gemeinden/", m["orte"]), ("themen", f"{start}thema/", m["themen"])]
    if vergleich_da():
        punkte.append(("vergleich", vergleich_pfad(), m["vergleich"]))
    if gk_da():
        punkte.append(("karte", gk_pfad(), m["karte"]))
    if any(t["id"] == "vermisst" and thema_da(t) for t in THEMEN):
        punkte.append(("vermisst", thema_pfad("vermisst"), m["vermisst"]))
    return punkte


def kopfzeile(pfad):
    """Schlanke Kopfzeile, die beim Scrollen oben bleibt: Name, Suche und höchstens fünf weitere Punkte. Auf dem Telefon
    öffnet der Knopf «Menü» die Punkte (assets/menue.js); ohne Skript bleiben sie sichtbar. pfad: Adresse der Seite,
    für aria-current."""
    start, m = PRAEFIX[LANG] + "/", S["menue"]
    teile = []
    for key, href, text in menue_punkte():
        if pfad == href or (key == "themen" and pfad.startswith(href)):
            cur = ' aria-current="page"' if pfad == href else ' aria-current="true"'
        else:
            cur = ""
        teile.append(f'<li><a class="m-{key}" href="{href}"{cur}>{e(text)}</a></li>')
    return (f'<header class="kopf"><div class="kopf-in">'
            f'<a class="brand" href="{start}">Gassi-Kompass</a>'
            f'<a class="kopf-suche" href="{start}#ortssuche">{LUPE}<span class="kopf-suche-t">{e(m["suche"])}</span></a>'
            f'<button type="button" class="kopf-knopf" aria-expanded="false" aria-controls="menue" '
            f'data-zu="{e(m["knopf_zu"])}" hidden><span class="kopf-knopf-t">{e(m["knopf"])}</span>'
            '<span class="kopf-balken" aria-hidden="true"></span></button>'
            f'<nav class="menue" id="menue" aria-label="{e(m["label"])}"><ul>{"".join(teile)}</ul></nav>'
            '</div></header>\n')


def nach_oben():
    """Knopf unten rechts, erscheint erst nach etwas Scrollen (assets/menue.js)."""
    t = e(S["menue"]["oben"])
    return f'<button type="button" class="nach-oben" aria-label="{t}" title="{t}" hidden>{PFEIL_OBEN}</button>\n'


def gemeinden_alle():
    """Jede Gemeinde mit Seite einmal, in der Fassung der Sprache der Seite wenn möglich: [(Sprache, Gemeinde)]."""
    da = {}
    for lang in [LANG] + [l for l in SPRACHEN if l != LANG]:
        for g in W[lang]["g"]:
            da.setdefault(g["bfs"], (lang, g))
    return sorted(da.values(), key=lambda x: (ohne_akzent(x[1]["ort"]), x[1]["kanton"]))


def seite_gemeinden(Q):
    """/gemeinden/: alle Gemeinden mit eigener Seite von A bis Z, mit Suche, Kantonsfilter und Buchstabenleiste.
    Ohne Skript steht die ganze Liste da und die Kantonstafeln führen auf die Kantonsseiten. Mit Skript filtert
    ein Kanton die Liste an Ort und Stelle, geteilt als /gemeinden/#ag (assets/gemeinden.js)."""
    G, start = S["gm"], PRAEFIX[LANG] + "/"
    pfad = f"{start}gemeinden/"
    namen = KANTONSNAMEN[LANG]
    alle = gemeinden_alle()
    gruppen = {}
    for lang, g in alle:
        b = ohne_akzent(g["ort"])[:1].upper()
        gruppen.setdefault(b if b.isalpha() else "#", []).append((lang, g))
    buchstaben = sorted(gruppen, key=lambda b: (b == "#", b))
    leiste = "".join(
        (f'<a href="#b-{"x0" if b == "#" else b.lower()}">{b}</a>' if b in gruppen else f'<span class="az-leer" aria-hidden="true">{b}</span>')
        for b in sorted({chr(c) for c in range(65, 91)} | set(gruppen), key=lambda b: (b == "#", b)))
    teile = []
    for b in buchstaben:
        zeilen = []
        for lang, g in gruppen[b]:
            lg = "" if lang == LANG else f' <span class="lg">{S["sprache"][lang]}</span>'
            hl = "" if lang == LANG else f' hreflang="{HTMLLANG[lang]}"'
            zeilen.append(f'<li data-kt="{g["kanton"]}"><a href="{g_pfad(lang, g)}"{hl}>{e(g["ort"])}</a>'
                          f'<span class="kz">{g["kanton"].upper()}</span>{lg}</li>')
        bid = "x0" if b == "#" else b.lower()
        teile.append(f'<section class="gm-gruppe" id="b-{bid}" aria-labelledby="h-{bid}"><h2 id="h-{bid}">{b}</h2>'
                     f'<ul>{"".join(zeilen)}</ul></section>')
    kts = [kid for kid in sorted((k for k in erfasste() if any(g["kanton"] == k for _, g in alle)),
                                 key=lambda x: ohne_akzent(namen[x]))]
    chips = "".join(f'<a class="gm-kt" href="{k_ziel(kid)[1]}" data-kt="{kid}">{kid.upper()}'
                    f'<span class="sr"> {e(namen[kid])}</span></a>' for kid in kts)
    nn = S["n_gemeinden"]
    attrs = (f' data-eins="{e(nn[0])}" data-mehr="{e(nn[1])}" data-status="{e(G["status"])}" '
             f'data-alle-kt="{e(G["alle"])}"')
    inhalt = f"""<section class="hero">
<h1>{e(G["h1"])}</h1>
<p class="lede">{e(G["lede"])}</p>
{suche()}
</section>
<section class="sec gm" data-gm{attrs}>
<div class="gm-filter">
<p class="gm-label" id="gm-kt-l">{e(G["kt"])}</p>
<div class="gm-kts" role="group" aria-labelledby="gm-kt-l"><a class="gm-kt gm-alle" href="{pfad}" data-kt="" aria-current="true">{e(G["alle"])}</a>{chips}</div>
<p class="search-status gm-status" role="status" data-gm-status>{nn[1].format(n=len(alle))}</p>
</div>
<nav class="az" aria-label="{e(G["az"])}"><div class="az-in">{leiste}</div></nav>
<div class="gm-liste">{"".join(teile)}</div>
</section>"""
    return seite(pfad, G["titel"], G["beschr"], inhalt, [(S["start"], start), (G["krume"], pfad)],
                 min(k["geprueft"] for k in W[LANG]["k"]), [], Q, alt={l: PRAEFIX[l] + "/gemeinden/" for l in startseiten()},
                 skripte=GM_SKRIPT)


def seite_themen(Q):
    """/thema/: Übersicht aller Themenseiten in der Sprache der Seite, in drei Gruppen. Ein ruhendes Thema ohne Daten fehlt."""
    H, start = S["hub"], PRAEFIX[LANG] + "/"
    pfad = f"{start}thema/"
    gruppen = [["leinenpflicht-wald", "wild", "reisen"],
               ["anmeldung", "haftpflicht", "hundekurs", "hundesteuer", "rassen"],
               ["vermisst", "aufgabe", "gewerbe"]]
    da = {t["id"] for t in themen_da()}
    teile = []
    for name, ids in zip(H["gruppen"], gruppen):
        karten = "".join(f'<a class="topic" href="{thema_pfad(i)}"><span class="topic-name">{e(S["themen"][i]["name"])}</span>'
                         f'<span class="topic-text">{e(S["themen"][i]["kurz"])}</span></a>' for i in ids if i in da)
        if karten:
            teile.append(f'<section class="sec"><div class="sec-head"><h2>{e(name)}</h2></div>'
                         f'<div class="topics">{karten}</div></section>')
    rest = [t["id"] for t in themen_da() if not any(t["id"] in g for g in gruppen)]
    assert not rest, f"Thema ohne Gruppe in der Themenübersicht: {rest}"
    inhalt = (f'<section class="hero"><h1>{e(H["h1"])}</h1><p class="lede">{e(H["lede"])}</p></section>\n'
              + "\n".join(teile))
    return seite(pfad, H["titel"], H["beschr"], inhalt, [(S["start"], start), (H["krume"], pfad)],
                 min(k["geprueft"] for k in W[LANG]["k"]), [], Q, alt={l: PRAEFIX[l] + "/thema/" for l in startseiten()})


def start_kacheln(n_gemeinden):
    """Startseite: vier grosse Wege (Orte, Themen, Vergleichen, Karte) als Kacheln unter der Suche."""
    start, K = PRAEFIX[LANG] + "/", S["kacheln"]
    G, H = S["gm"], S["hub"]
    teile = [(f"{start}gemeinden/", G["kachel"], G["kachel_p"].format(n=S["n_gemeinden"][n_gemeinden > 1].format(n=n_gemeinden)), "gemeinden"),
             (f"{start}thema/", H["kachel"], H["kachel_p"], "themen")]
    if vergleich_da():
        teile.append((vergleich_pfad(), K["vg"], K["vg_p"], "vergleichen"))
    if gk_da():
        teile.append((gk_pfad(), K["gk"], K["gk_p"], "karte"))
    return (f'<nav class="kacheln" aria-label="{e(K["label"])}">'
            + "".join(f'<a class="kachel" href="{h}"{" id=" + chr(34) + i + chr(34) if i == "gemeinden" else ""}>'
                      f'<span class="kachel-name">{e(n)}</span><span class="kachel-text">{e(t)}</span></a>'
                      for h, n, t, i in teile) + '</nav>')


def seite(pfad, titel, beschr, inhalt, krumen, stand, benutzt, Q, index=True, alt=None, skripte=""):
    """pfad: Adresse ab Wurzel, z. B. '/zh/zuerich/'. krumen: Liste (Name, Pfad).
    alt: {Sprache: Adresse} aller Sprachfassungen dieser Seite, die eigene eingeschlossen.
    skripte: weitere Skripte nur für diese Seite (Karte der Hundezonen)."""
    crumbs, ld = "", ""
    start = PRAEFIX[LANG] + "/"
    if krumen:
        teile = []
        for i, (name, href) in enumerate(krumen):
            if i == len(krumen) - 1:
                teile.append(f'<span aria-current="page">{e(name)}</span>')
            else:
                teile.append(f'<a href="{href}">{e(name)}</a><span aria-hidden="true">›</span>')
        crumbs = f'<nav class="crumbs" aria-label="{S["pfad"]}">{"".join(teile)}</nav>'
        liste = [{"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + href}
                 for i, (name, href) in enumerate(krumen)]
        ld = ('<script type="application/ld+json">'
              + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
                            "itemListElement": liste}, ensure_ascii=False)
              + '</script>')
    if pfad == "/":
        ld = ('<script type="application/ld+json">'
              + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Gassi-Kompass",
                            "url": SITE + "/"}, ensure_ascii=False)
              + '</script>')
    stempel = f'<span class="stamp">{S["stempel"].format(d=de_datum(stand))}</span>' if stand else ""
    # Sprachfassungen derselben Seite: hreflang im Kopf und ein Sprachwechsel, nur wo es die Seite gibt
    hreflang = ""
    if alt and len(alt) > 1:
        hreflang = "".join(f'<link rel="alternate" hreflang="{HTMLLANG[l]}" href="{SITE}{alt[l]}">\n'
                           for l in SPRACHEN if l in alt)
        wechsel = "".join(f'<a href="{alt[l]}" lang="{HTMLLANG[l]}" hreflang="{HTMLLANG[l]}">{TEXTE[l]["name"]}</a>'
                          for l in SPRACHEN if l in alt and l != LANG)
        stempel = (f'<span class="top-r">{stempel}<nav class="lang" aria-label="{S["sprachwahl"]}">'
                   f'{wechsel}</nav></span>')
    quellen = ""
    if benutzt:
        punkte = "".join(f'<li><a href="{e(Q[k]["url"])}" target="_blank" rel="noopener">{e(Q[k]["lang"])}</a></li>'
                         for k in benutzt)
        kopf = S["fuss_quellen"].format(d=de_datum(stand))
        if len(benutzt) > FUSS_OFFEN:
            quellen = (f'<p>{kopf}</p><details class="more fuss-quellen" id="quellen" data-breit-offen>'
                       f'<summary>{S["fuss_alle"].format(n=len(benutzt))}</summary><ol>{punkte}</ol></details>')
            if AUFKLAPPEN not in skripte:
                skripte += AUFKLAPPEN
        else:
            quellen = f'<p id="quellen">{kopf}</p><ol>{punkte}</ol>'
    if benutzt:  # fürs Quellenverzeichnis: welche Seite welche Quelle zitiert
        name = krumen[-1][0] if krumen else titel
        if krumen and len(krumen) > 3:  # Karte der Hundezonen: «Stadt Zürich: Karte»
            name = f"{krumen[-2][0]}: {name}"
        for key in benutzt:
            ZITIERT.setdefault(LANG, {}).setdefault(key, []).append((pfad, name))
    band = (f'<header class="top{" mit-pfad" if crumbs else ""}">{stempel}{crumbs}</header>' if stempel or crumbs else "")
    robots = "" if index else '<meta name="robots" content="noindex">\n'
    SUMMEN[pfad] = inhalt_summe(titel, beschr, inhalt, benutzt, Q)
    mail = f'<a href="mailto:{KONTAKT}?subject={quote(S["betreff"] + pfad)}">{KONTAKT}</a>'
    return f"""<!doctype html>
<html lang="{HTMLLANG[LANG]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titel)}</title>
<meta name="description" content="{e(beschr)}">
{robots}<link rel="canonical" href="{SITE}{pfad}">
{hreflang}<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(beschr)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{pfad}">
<meta property="og:locale" content="{OG_LOCALE[LANG]}">
<meta property="og:site_name" content="Gassi-Kompass">
<meta property="og:image" content="{SITE}/assets/teilen-{LANG}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(S["teilbild"])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/sourceserif4.woff2" as="font" type="font/woff2" crossorigin>
<meta name="theme-color" content="#1E3B2C">
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.className+=" js"</script>
{ld}
</head>
<body>
<a class="skip" href="#inhalt">{S["zum_inhalt"]}</a>
{kopfzeile(pfad)}<div class="wrap">
{band}
<main id="inhalt" tabindex="-1">
{inhalt.replace("<!--KRUMEN-->", "")}
</main>
<footer class="foot">
<p>{S["fuss_recht"]}</p>
<p>{S["fuss_fehler"].format(mail=mail)}</p>
{quellen}
<nav aria-label="{S["fussnav"]}"><a href="{start}">{S["nav_suche"]}</a>{frage_fuss()}<a href="{bund_ziel()[1]}">{S["nav_schweiz"]}{in_sprache(bund_ziel()[0])}</a><a href="{start}#vergleich">{S["nav_vergleich"]}</a><a href="{start}quellen/">{S["nav_quellen"]}</a><a href="{start}ueber/">{S["nav_ueber"]}</a></nav>
</footer>
</div>
<script src="/assets/heute.js" defer></script>
<script src="/assets/suche.js" defer></script>
{MENUE_SKRIPT}{skripte}{nach_oben()}</body>
</html>
"""


# --------------------------------------------------------------------- Punktkarte der Schweiz
# Eine Datei assets/schweiz.svg mit je einem Pfad pro Kanton (tools/punktkarte.py, aus data/orte.json). Die Seiten
# zeigen sie mit <use href="/assets/schweiz.svg#zh">: einmal geladen, dann aus dem Zwischenspeicher. Startseite: die
# Kantone nach der Leine im Wald von heute (assets/schweiz.js), Kantons- und Gemeindeseite: Lage neben dem Titel.
# Die Karte ist Schmuck und Wegweiser, nie eine Angabe: aria-hidden, die Kantone stehen als Liste darunter.

CH = {}  # {"masse": (breite, hoehe), "lage": {bfs: (x, y)}}, gesetzt in baue()
CH_SVG = "/assets/schweiz.svg"
CH_SKRIPT = '<script src="/assets/schweiz.js" defer></script>\n'
TEXTE["de"]["chkarte"] = {
    "kopf": "Leine im Wald heute", "in": "Leinenpflicht im Wald", "aus": "Ausserhalb der Leinenzeit",
    "ohne": "Keine feste Leinenzeit", "p": "Regeln der Kantone. Gemeinden können strenger sein, Schilder vor Ort gehen vor.", "ort": "Je nach Gemeinde",
    "quelle": "Umriss vereinfacht nach dem Ortschaftenverzeichnis von swisstopo.",
}
TEXTE["fr"]["chkarte"] = {
    "kopf": "Laisse en forêt aujourd'hui", "in": "Laisse obligatoire en forêt", "aus": "Hors période de laisse",
    "ohne": "Pas de période fixe", "p": "Règles des cantons. Les communes peuvent être plus strictes, la signalisation sur place prime.", "ort": "Selon la commune",
    "quelle": "Contours simplifiés d'après le répertoire des localités de swisstopo.",
}
TEXTE["it"]["chkarte"] = {
    "kopf": "Guinzaglio nel bosco oggi", "in": "Obbligo di guinzaglio nel bosco", "aus": "Fuori dal periodo di guinzaglio",
    "ohne": "Nessun periodo fisso", "p": "Regole dei Cantoni. I Comuni possono essere più severi, la segnaletica sul posto prevale.", "ort": "Secondo il Comune",
    "quelle": "Contorni semplificati secondo l'elenco delle località di swisstopo.",
}
TEXTE["en"]["chkarte"] = {
    "kopf": "Leash in the forest today", "in": "Leash required in the forest", "aus": "Outside the leash period",
    "ohne": "No fixed period", "p": "Cantonal rules. Municipalities may be stricter, signs on site take precedence.", "ort": "Depending on the municipality",
    "quelle": "Outline simplified from the swisstopo register of localities.",
}


# Menü im Kopf, Gemeindeverzeichnis, Themenübersicht und Kacheln der Startseite (Umbau vom 18. Dezember 2026, Wunsch von Joss:
# weniger Scrollen). Keine Gedankenstriche, Schweizer Rechtschreibung.
# Kantons- und Gemeindeseite kürzer (UX-Schritt 3 und 4, 19.12.2026): Beschriftungen für Zeilen zum Aufklappen und Filter
TEXTE["de"]["ux3"] = {
    "themen_auf": "Alle {n} Themen anzeigen",
    "rest": "Weitere {n} Punkte anzeigen",
    "mehr_h2": "Weiteres {im}",
    "filter": "Gemeinde suchen", "alle": "Alle {n} anzeigen", "leer": "Keine Gemeinde mit diesem Namen.",
}
TEXTE["fr"]["ux3"] = {
    "themen_auf": "Afficher les {n} thèmes",
    "rest": "Afficher {n} points de plus",
    "mehr_h2": "Autres sujets {im}",
    "filter": "Chercher une commune", "alle": "Afficher les {n}", "leer": "Aucune commune de ce nom.",
}
TEXTE["it"]["ux3"] = {
    "themen_auf": "Mostra tutti i {n} temi",
    "rest": "Mostra altri {n} punti",
    "mehr_h2": "Altri temi {im}",
    "filter": "Cerca un Comune", "alle": "Mostra tutti e {n}", "leer": "Nessun Comune con questo nome.",
}
TEXTE["en"]["ux3"] = {
    "themen_auf": "Show all {n} topics",
    "rest": "Show {n} more points",
    "mehr_h2": "More topics {im}",
    "filter": "Search for a municipality", "alle": "Show all {n}", "leer": "No municipality with that name.",
}
for _l, _w in (("de", "Mehr"), ("fr", "Plus"), ("it", "Altro"), ("en", "More")):
    TEXTE[_l]["sprung"]["mehr"] = _w

TEXTE["de"]["menue"] = {
    "label": "Hauptmenü", "suche": "Suche", "orte": "Orte", "themen": "Themen", "vergleich": "Vergleichen",
    "karte": "Karte", "vermisst": "Hund vermisst", "knopf": "Menü", "knopf_zu": "Menü schliessen", "oben": "Nach oben",
}
TEXTE["fr"]["menue"] = {
    "label": "Menu principal", "suche": "Recherche", "orte": "Lieux", "themen": "Thèmes", "vergleich": "Comparer",
    "karte": "Carte", "vermisst": "Chien perdu", "knopf": "Menu", "knopf_zu": "Fermer le menu", "oben": "Haut de page",
}
TEXTE["it"]["menue"] = {
    "label": "Menu principale", "suche": "Cerca", "orte": "Luoghi", "themen": "Temi", "vergleich": "Confrontare",
    "karte": "Mappa", "vermisst": "Cane smarrito", "knopf": "Menu", "knopf_zu": "Chiudi il menu", "oben": "Torna su",
}
TEXTE["en"]["menue"] = {
    "label": "Main menu", "suche": "Search", "orte": "Places", "themen": "Topics", "vergleich": "Compare",
    "karte": "Map", "vermisst": "Lost dog", "knopf": "Menu", "knopf_zu": "Close menu", "oben": "Back to top",
}
TEXTE["de"]["gm"] = {
    "titel": "Alle Gemeinden mit Hunderegeln von A bis Z | Gassi-Kompass",
    "beschr": "Alle Gemeinden mit lokalen Hunderegeln von A bis Z, nach Kanton filtern oder direkt suchen. Mit amtlicher Quelle zu jeder Angabe.",
    "h1": "Alle Gemeinden", "krume": "Gemeinden",
    "lede": "Für diese Gemeinden findest du zusätzlich lokale Angaben, zum Beispiel Hundetaxe, Leinenzonen oder Freilaufzonen. Für alle anderen gelten die Regeln des Kantons.",
    "kt": "Nach Kanton filtern", "alle": "Alle Kantone", "az": "Nach Buchstabe springen", "status": "{kt}: {n}",
    "kachel": "Alle Gemeinden", "kachel_p": "{n}, A bis Z.",
}
TEXTE["fr"]["gm"] = {
    "titel": "Toutes les communes avec règles pour chiens, de A à Z | Gassi-Kompass",
    "beschr": "Toutes les communes avec règles locales pour les chiens, de A à Z, à filtrer par canton ou à chercher directement. Avec la source officielle de chaque indication.",
    "h1": "Toutes les communes", "krume": "Communes",
    "lede": "Pour ces communes, vous trouvez en plus des indications locales, par exemple l'impôt sur les chiens, les lieux où la laisse est obligatoire ou les espaces de liberté. Pour toutes les autres, les règles du canton s'appliquent.",
    "kt": "Filtrer par canton", "alle": "Tous les cantons", "az": "Aller à la lettre", "status": "{kt} : {n}",
    "kachel": "Toutes les communes", "kachel_p": "{n}, de A à Z.",
}
TEXTE["it"]["gm"] = {
    "titel": "Tutti i Comuni con regole per i cani, dalla A alla Z | Gassi-Kompass",
    "beschr": "Tutti i Comuni con regole locali per i cani, dalla A alla Z, da filtrare per Cantone o da cercare direttamente. Con la fonte ufficiale per ogni indicazione.",
    "h1": "Tutti i Comuni", "krume": "Comuni",
    "lede": "Per questi Comuni trovi anche indicazioni locali, per esempio l'imposta sui cani, i luoghi con obbligo di guinzaglio o le aree di svago per cani. Per tutti gli altri valgono le regole del Cantone.",
    "kt": "Filtra per Cantone", "alle": "Tutti i Cantoni", "az": "Vai alla lettera", "status": "{kt}: {n}",
    "kachel": "Tutti i Comuni", "kachel_p": "{n}, dalla A alla Z.",
}
TEXTE["en"]["gm"] = {
    "titel": "All municipalities with dog rules, A to Z | Gassi-Kompass",
    "beschr": "All municipalities with local dog rules, A to Z. Filter by canton or search directly. With the official source for every piece of information.",
    "h1": "All municipalities", "krume": "Municipalities",
    "lede": "For these municipalities you will also find local information, for example dog tax, leash zones or off-leash areas. Everywhere else the rules of the canton apply.",
    "kt": "Filter by canton", "alle": "All cantons", "az": "Jump to letter", "status": "{kt}: {n}",
    "kachel": "All municipalities", "kachel_p": "{n}, A to Z.",
}
TEXTE["de"]["hub"] = {
    "titel": "Themen für Hundehalter in der Schweiz, von Leinenpflicht bis Hundesteuer | Gassi-Kompass",
    "beschr": "Alle Themen auf einen Blick: Leinenpflicht im Wald, Haftpflicht, Hundekurs, Hundesteuer, Rassen, Anmeldung und mehr, je Kanton verglichen.",
    "h1": "Themen", "krume": "Themen",
    "lede": "Jedes Thema Kanton für Kanton, dazu Reisen für die ganze Schweiz und Hilfe, wenn ein Hund vermisst wird.",
    "gruppen": ["Unterwegs", "Pflichten und Kosten", "Besondere Fälle"],
    "kachel": "Alle Themen", "kachel_p": "Leine, Haftpflicht, Steuer und mehr.",
}
TEXTE["fr"]["hub"] = {
    "titel": "Thèmes pour chiens en Suisse, de la laisse à l'impôt | Gassi-Kompass",
    "beschr": "Tous les thèmes en un coup d'œil : laisse en forêt, assurance responsabilité civile, cours, impôt sur les chiens, races, annonce et plus, comparés canton par canton.",
    "h1": "Thèmes", "krume": "Thèmes",
    "lede": "Chaque thème canton par canton, les voyages pour toute la Suisse et de l'aide lorsqu'un chien est perdu.",
    "gruppen": ["En promenade", "Obligations et coûts", "Cas particuliers"],
    "kachel": "Tous les thèmes", "kachel_p": "Laisse, assurance, impôt et plus.",
}
TEXTE["it"]["hub"] = {
    "titel": "Temi per cani in Svizzera, dal guinzaglio all'imposta | Gassi-Kompass",
    "beschr": "Tutti i temi a colpo d'occhio: guinzaglio nel bosco, responsabilità civile, corsi, imposta sui cani, razze, notifica e altro, confrontati Cantone per Cantone.",
    "h1": "Temi", "krume": "Temi",
    "lede": "Ogni tema Cantone per Cantone, i viaggi per tutta la Svizzera e un aiuto quando un cane è smarrito.",
    "gruppen": ["In giro", "Obblighi e costi", "Casi particolari"],
    "kachel": "Tutti i temi", "kachel_p": "Guinzaglio, assicurazione, imposta e altro.",
}
TEXTE["en"]["hub"] = {
    "titel": "Dog topics in Switzerland, from leashes to dog tax | Gassi-Kompass",
    "beschr": "All topics at a glance: leash rules in the forest, liability insurance, courses, dog tax, breeds, registration and more, compared canton by canton.",
    "h1": "Topics", "krume": "Topics",
    "lede": "Each topic canton by canton, travel for all of Switzerland and help when a dog is lost.",
    "gruppen": ["Out and about", "Duties and costs", "Special cases"],
    "kachel": "All topics", "kachel_p": "Leash, insurance, tax and more.",
}
TEXTE["de"]["kacheln"] = {"label": "Schnellzugriff", "vg": "Kantone vergleichen", "vg_p": "Zwei Kantone nebeneinander.",
                          "gk": "Gassi-Karte", "gk_p": "Wald und Schutzgebiete."}
TEXTE["fr"]["kacheln"] = {"label": "Accès rapide", "vg": "Comparer deux cantons", "vg_p": "Côte à côte, avant un déménagement.",
                          "gk": "Carte des promenades", "gk_p": "Forêt et zones protégées."}
TEXTE["it"]["kacheln"] = {"label": "Accesso rapido", "vg": "Confrontare due Cantoni", "vg_p": "Affiancati, prima di un trasloco.",
                          "gk": "Mappa delle passeggiate", "gk_p": "Bosco e zone protette."}
TEXTE["en"]["kacheln"] = {"label": "Quick access", "vg": "Compare two cantons", "vg_p": "Side by side, before a move.",
                          "gk": "Dog walk map", "gk_p": "Forest and protected areas."}


def ch_vorbereiten(orte):
    """Raster einmal je Bau rechnen. Liefert den Text von assets/schweiz.svg."""
    sys.path.insert(0, str(ROOT / "tools"))
    import punktkarte
    CH["masse"] = punktkarte.masse(orte)
    CH["lage"] = punktkarte.lagen(orte)
    return punktkarte.svg_datei(orte)


def ch_box():
    b, h = CH["masse"]
    return f'viewBox="0 0 {b} {h}"'


def ch_wald(kid):
    """Leine im Wald eines Kantons für das Skript: [von, bis], "j" (das ganze Jahr), "g" (eigener Titel, zum Beispiel
    «je nach Gemeinde» in Obwalden: Die Karte darf nie weniger streng wirken als die Tafel) oder 0 (keine feste Zeit)."""
    for l in [LANG] + SPRACHEN:
        for k in W[l]["k"]:
            if k["id"] == kid:
                w = k["wald"]
                if w.get("saison"):
                    return [w["von"], w["bis"]]
                return "j" if w.get("ganzjaehrig") else ("g" if w.get("titel") else 0)
    return None


def ch_karte_start():
    """Startseite: alle Kantone als Punktkarte. Ohne Skript neutral, mit Skript nach der Leine im Wald von heute."""
    t = S["chkarte"]
    ziele, wald, teile = {}, {}, []
    for kid, _ in KANTONE_ALLE:
        ziel = k_ziel(kid)
        if ziel:
            ziele[kid] = ziel[1]
        w = ch_wald(kid)
        if w is not None:
            wald[kid] = w
        teile.append(f'<use href="{CH_SVG}#{kid}" class="ch-kt" data-kt="{kid}"/>')
    js = {key: S["heute"][key] for key in ("datum", "punkt", "erster")}
    js["mon"], js["wt"] = S["monate"], S["wochentage"]
    namen = {kid: KANTONSNAMEN[LANG][kid] for kid, _ in KANTONE_ALLE}
    daten = json.dumps({"ziele": ziele, "wald": wald, "namen": namen, "t": js}, ensure_ascii=False, separators=(",", ":"))
    legende = "".join(f'<li><span class="ch-m {c}"></span>{e(t[k])}</li>'
                      for k, c in (("in", "must"), ("ort", "note"), ("ohne", "none"), ("aus", "free")))
    # Die ganze Karte ist aria-hidden: Ohne Zuordnung zu Kantonen sagt die Legende nichts. Wer nicht sieht, wählt den
    # Kanton in der Liste darunter, der Stand von heute steht auf der Kantonsseite. Kopf und Legende erst mit Skript.
    return (f'<figure class="ch-karte" data-ch-karte data-daten="{e(daten)}" aria-hidden="true">'
            f'<figcaption class="ch-kopf" data-nosnippet hidden><span class="eyebrow">{e(t["kopf"])}</span>'
            '<span class="today-date" data-ch-datum></span></figcaption>'
            f'<div class="ch-feld"><svg class="ch-svg" {ch_box()} aria-hidden="true" focusable="false">{"".join(teile)}</svg>'
            '<span class="ch-name" aria-hidden="true" hidden></span></div>'
            f'<ul class="ch-legende" data-nosnippet hidden>{legende}</ul>'
            f'<p class="ch-p">{e(t["p"])} <span class="ch-quelle">{e(t["quelle"])}</span></p></figure>')


def ch_lage(kid, bfs=None):
    """Kantons- und Gemeindeseite: kleine Karte neben dem Titel, der Kanton in Einbandgrün, die Gemeinde als Punkt."""
    ort = ""
    if bfs is not None and CH["lage"].get(bfs):
        x, y = CH["lage"][bfs]
        ort = f'<circle class="ch-ort" cx="{x}" cy="{y}" r="1.7"/>'
    return (f'<svg class="ch-lage" {ch_box()} aria-hidden="true" focusable="false">'
            f'<use href="{CH_SVG}#alle" class="ch-rest"/><use href="{CH_SVG}#{kid}" class="ch-hier"/>{ort}</svg>')



# --------------------------------------------------------------------- Seiten

def startseiten():
    """Adressen der Startseiten: Deutsch immer, die anderen Sprachen ab dem ersten Kanton."""
    return {l: PRAEFIX[l] + "/" for l in SPRACHEN if l == "de" or W[l]["k"]}


def seite_start(Q):
    kantone = W[LANG]["k"]
    start = PRAEFIX[LANG] + "/"
    bl, bpfad = bund_ziel()
    gemeinden = len({g["bfs"] for l in SPRACHEN for g in W[l]["g"]})
    zahlen = (len(erfasste()), gemeinden, ZAHLEN.get("quellen", len(Q)))
    fakten = "".join(f"<li><strong>{n}</strong> {e(text)}</li>" for n, text in zip(zahlen, S["fakten"]))
    stand = min([k["geprueft"] for k in kantone] + ([W[LANG]["b"]["geprueft"]] if W[LANG].get("b") else []))
    inhalt = f"""<section class="hero start-hero">
<h1>{S["start_h1"]}</h1>
{suche(standort=True)}
{frage_link()}
{meine_orte()}
{start_kacheln(gemeinden)}
{ch_karte_start()}
<p class="lede">{S["start_lede"]}</p>
{hinweis_seite()}
<ul class="facts">{fakten}</ul>
</section>
<section class="sec" id="orte">
<div class="sec-head"><h2>{S["start_kt_h2"]}</h2><p>{S["start_kt_p"].format(schweiz=bpfad, in_sprache=in_sprache(bl))}</p></div>
{kantonsraster()}
</section>
<section class="sec" id="vergleich">
<div class="sec-head"><h2>{S["start_vg_h2"]}</h2><p>{S["start_vg_p"]}</p></div>
{themenkacheln()}
</section>"""
    return seite(start, S["start_titel"], S["start_beschr"], inhalt, None, stand, [], Q, alt=startseiten(),
                 skripte=MERKEN + CH_SKRIPT)


def seite_schweiz(Q):
    """Regeln des Bundes in der Sprache der Seite, aus der Originalfassung dieser Sprache."""
    bund, b = W[LANG]["b"], S["bund"]
    benutzt = []
    start = PRAEFIX[LANG] + "/"
    pfad = f"{start}schweiz/"
    ids = [c.get("id") or f"karte-{i + 1}" for i, c in enumerate(bund["karten"])]
    karten = "".join(karte(c, Q, benutzt, anker=ids[i]) for i, c in enumerate(bund["karten"]))
    uebersicht = blick([(f"#{ids[i]}", c["titel"], "", c["wert"]) for i, c in enumerate(bund["karten"])], b["h2"])
    # Themen nur des Bundes (Reisen): eine Zeile nach den Karten, sobald es die Seite in dieser Sprache gibt
    nur_bund = "".join(f'\n<p><a class="text-link" href="{thema_pfad(t["id"])}" data-thema-link="{t["id"]}">'
                       f'{e(S["themen"][t["id"]]["name"])}</a></p>' for t in themen_da() if t.get("bund"))
    da = erfasste()
    offen = json.dumps({kid: KANTONSNAMEN[LANG][kid] for kid, _ in KANTONE_ALLE if kid not in da}, ensure_ascii=False)
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{b["h1"]}</h1>
<p class="lede">{b["lede"]}</p>
{hinweis_uebersetzung(bund, "b")}
<p class="callout" data-ort-hinweis data-kantone="{e(offen)}" data-text="{e(b["hinweis"])}" hidden></p>
</section>
{sprungleiste(["pflichten", "kantone", "quellen"])}
<section class="sec" id="pflichten">
<div class="sec-head"><h2>{b["h2"]}</h2></div>
{uebersicht}
<div class="cards">{karten}</div>{nur_bund}
</section>
<section class="sec" id="kantone">
<div class="sec-head"><h2>{b["kt_h2"]}</h2><p>{b["kt_p"]}</p></div>
{kantonsraster()}
<p><a class="text-link" href="{start}">{b["suche"]}</a></p>
</section>"""
    return seite(pfad, b["titel"], b["beschr"], inhalt, [(S["start"], start), (S["nav_schweiz"], pfad)],
                 bund["geprueft"], benutzt, Q,
                 alt={l: PRAEFIX[l] + "/schweiz/" for l in SPRACHEN if W[l].get("b")})


# ---------------------------------------------------------------- Partner-Einträge von Hundeschulen
# Seit 31. Dezember 2026 (Sonderlauf, Vorgabe backlog/vorgabe-partner.md, Regeln handbuch/kontakt.md). Ein Eintrag steht
# in data/partner.json und erscheint nur mit schriftlicher Zusage der Hundeschule. Die Datei ist beim Bau leer; der
# automatische Lauf legt nie einen Eintrag an. Ohne Einträge erscheint nichts auf den Seiten.
PARTNER_DATEI = DATA / "partner.json"
PARTNER = []  # gültige und noch nicht abgelaufene Einträge, gesetzt von partner_pruefe()
PARTNER_ANGEBOTE = ["welpen", "grunderziehung", "pflichtkurs", "bewilligung", "verhalten", "sport"]
PARTNER_FELDER = {"id", "name", "ort", "kanton", "gemeinde", "link", "angebote", "stichworte", "bis"}
TEXTE["de"]["partner"] = {
    "h2": "Hundeschulen und Kurse {wo}",
    "kennz": "Partner-Eintrag",
    "hinweis": "Diese Einträge stammen von den Hundeschulen selbst und sind keine amtlichen Angaben. Die Seite bewertet sie nicht und empfiehlt keine Hundeschule. Welcher Kurs bei dir gilt, steht in den Regeln oben.",
    "web": "Website",
    "angebote": {"welpen": "Welpen", "grunderziehung": "Grunderziehung", "pflichtkurs": "Pflichtkurs",
                 "bewilligung": "Kurse für bewilligungspflichtige Hunde", "verhalten": "Verhaltensberatung",
                 "sport": "Hundesport"},
}
TEXTE["fr"]["partner"] = {
    "h2": "Écoles canines et cours {wo}",
    "kennz": "Entrée partenaire",
    "hinweis": "Ces entrées viennent des écoles canines elles-mêmes et ne sont pas des informations officielles. Le site ne les évalue pas et ne recommande aucune école. Le cours qui s'applique à toi figure dans les règles ci-dessus.",
    "web": "Site web",
    "angebote": {"welpen": "Chiots", "grunderziehung": "Éducation de base", "pflichtkurs": "Cours obligatoire",
                 "bewilligung": "Cours pour chiens soumis à autorisation", "verhalten": "Conseil en comportement",
                 "sport": "Sport canin"},
}
TEXTE["it"]["partner"] = {
    "h2": "Scuole cinofile e corsi {wo}",
    "kennz": "Voce partner",
    "hinweis": "Queste voci provengono dalle scuole cinofile stesse e non sono informazioni ufficiali. Il sito non le valuta e non raccomanda nessuna scuola. Il corso che vale per te è indicato nelle regole qui sopra.",
    "web": "Sito web",
    "angebote": {"welpen": "Cuccioli", "grunderziehung": "Educazione di base", "pflichtkurs": "Corso obbligatorio",
                 "bewilligung": "Corsi per cani soggetti ad autorizzazione", "verhalten": "Consulenza comportamentale",
                 "sport": "Sport cinofili"},
}
TEXTE["en"]["partner"] = {
    "h2": "Dog schools and courses {wo}",
    "kennz": "Partner listing",
    "hinweis": "These listings come from the dog schools themselves and are not official information. This site does not rate them and does not recommend any school. Which course applies to you is set out in the rules above.",
    "web": "Website",
    "angebote": {"welpen": "Puppies", "grunderziehung": "Basic training", "pflichtkurs": "Mandatory course",
                 "bewilligung": "Courses for dogs that need a permit", "verhalten": "Behaviour counselling",
                 "sport": "Dog sports"},
}


def partner_aktiv(liste):
    """Die Einträge, deren Datum «bis» nicht vorbei ist (ohne «bis» gilt ein Eintrag unbefristet)."""
    tag = heute().isoformat()
    return [p for p in liste if not p.get("bis") or p["bis"] >= tag]


def partner_pruefe(welt, datei=PARTNER_DATEI):
    """Liest und prüft data/partner.json, setzt PARTNER und gibt die Fehler zurück."""
    PARTNER.clear()
    fehler = []
    wo = str(datei.relative_to(ROOT))
    if not datei.is_file():
        return [f"{wo}: Datei fehlt (beim Bau leer: [])"]
    try:
        roh = json.loads(datei.read_text("utf-8"))
    except ValueError as ex:
        return [f"{wo}: kein gültiges JSON ({ex})"]
    if not isinstance(roh, list):
        return [f"{wo}: muss eine Liste sein"]
    kantone = {k["id"] for l in SPRACHEN for k in welt[l]["k"]}
    gemeinden = {(g["kanton"], g["id"]) for l in SPRACHEN for g in welt[l]["g"]}
    ids = set()
    for i, p in enumerate(roh, 1):
        name = f"{wo}, Eintrag {i}"
        if not isinstance(p, dict):
            fehler.append(f"{name}: muss ein Objekt sein")
            continue
        name = f'{wo}, Eintrag {p.get("id", i)}'
        for f in sorted(set(p) - PARTNER_FELDER):
            fehler.append(f"{name}: unbekanntes Feld '{f}'")
        for f in ("id", "name", "ort", "kanton", "link"):
            if not isinstance(p.get(f), str) or not p[f].strip():
                fehler.append(f"{name}: Pflichtfeld '{f}' fehlt oder ist leer")
        if isinstance(p.get("id"), str):
            if p["id"] in ids:
                fehler.append(f"{name}: id kommt zweimal vor")
            ids.add(p["id"])
        if isinstance(p.get("link"), str):
            if not re.fullmatch(r"https://[^\s/<>\"']+\.[^\s/<>\"']+(/[^\s<>\"']*)?", p["link"]):
                fehler.append(f"{name}: 'link' muss eine https-Adresse ohne Leerzeichen sein")
        if isinstance(p.get("kanton"), str) and p["kanton"] not in kantone:
            fehler.append(f"{name}: Kanton '{p['kanton']}' gibt es nicht")
        elif p.get("gemeinde") is not None and (p.get("kanton"), p["gemeinde"]) not in gemeinden:
            fehler.append(f"{name}: Gemeinde '{p['gemeinde']}' gibt es im Kanton nicht")
        ang = p.get("angebote")
        if not isinstance(ang, list) or not ang:
            fehler.append(f"{name}: 'angebote' muss eine nicht leere Liste sein")
        else:
            for a in ang:
                if a not in PARTNER_ANGEBOTE:
                    fehler.append(f"{name}: Angebot '{a}' ist nicht erlaubt (erlaubt: {', '.join(PARTNER_ANGEBOTE)})")
        st = p.get("stichworte")
        if st is not None and not (isinstance(st, list) and all(isinstance(x, str) for x in st)):
            fehler.append(f"{name}: 'stichworte' muss eine Liste von Texten sein")
        if p.get("bis") is not None:
            try:
                date.fromisoformat(p["bis"])
            except (TypeError, ValueError):
                fehler.append(f"{name}: 'bis' muss ein Datum JJJJ-MM-TT sein")
    if not fehler:
        PARTNER.extend(partner_aktiv(roh))
    return fehler


def abschnitt_partner(kid, gid, wo, liste=None):
    """Eigener Abschnitt (#partner) mit den Einträgen von Hundeschulen, geordnet nach Angebot, klar als Partner-Eintrag
    gekennzeichnet und getrennt von den amtlichen Angaben. Kantonsseite: alle Einträge des Kantons (gid None).
    Gemeindeseite: nur die der Gemeinde. Links mit rel="sponsored nofollow", keine Skripte, keine Wertung.
    Ohne passende Einträge kommt nichts."""
    P = S["partner"]
    treffer = [p for p in (PARTNER if liste is None else liste)
               if p["kanton"] == kid and (gid is None or p.get("gemeinde") == gid)]
    if not treffer:
        return ""
    gruppen = []
    for a in PARTNER_ANGEBOTE:
        mit = sorted((p for p in treffer if a in p["angebote"]), key=lambda p: (ohne_akzent(p["name"]), p["id"]))
        if not mit:
            continue
        zeilen = "".join(
            f'<li><strong>{e(p["name"])}</strong>, {e(p["ort"])} · '
            f'<a class="text-link" href="{e(p["link"])}" rel="sponsored nofollow noopener" target="_blank">'
            f'{e(P["web"])}: {e(re.sub(r"^www[.]", "", p["link"].split("/")[2]))}</a> '
            f'<span class="transl">{e(P["kennz"])}</span></li>' for p in mit)
        gruppen.append(f'<div class="list-card"><h3>{e(P["angebote"][a])}</h3><ul>{zeilen}</ul></div>')
    return (f'<section class="sec" id="partner"><div class="sec-head"><h2>{e(P["h2"].format(wo=wo))}</h2>'
            f'<p>{e(P["hinweis"])}</p></div>{"".join(gruppen)}</section>')


def partner_probe(Q, orte):
    """Für den Test (tests/seiten.js): baut die Seiten /zh/ und /zh/zuerich/ in jeder Sprache im Speicher, einmal ohne
    und einmal mit Probe-Einträgen. Schreibt nichts, die Einträge stehen nie in data/partner.json."""
    probe = [
        {"id": "probe-1", "name": "Probe Hundeschule", "ort": "Probeort", "kanton": "zh", "gemeinde": "zuerich",
         "link": "https://www.probe.invalid/kurs", "angebote": ["welpen", "sport"]},
        {"id": "probe-2", "name": "Probe Verein", "ort": "Probedorf", "kanton": "zh",
         "link": "https://verein.invalid/", "angebote": ["welpen"], "bis": "2999-12-31"},
        {"id": "probe-abgelaufen", "name": "Abgelaufener Eintrag", "ort": "Nirgends", "kanton": "zh",
         "link": "https://alt.invalid/", "angebote": ["sport"], "bis": "2020-01-01"},
    ]
    ch_vorbereiten(orte)
    aus = {"ohne": {}, "mit": {}}
    gemerkt = list(PARTNER)
    for lang in SPRACHEN:
        sprache(lang)
        nach_id = {k["id"]: k for k in W[lang]["k"]}
        g = next((g for g in W[lang]["g"] if g["kanton"] == "zh" and g["id"] == "zuerich"), None)
        if "zh" not in nach_id:
            continue
        for art, liste in (("ohne", []), ("mit", partner_aktiv(probe))):
            PARTNER[:] = liste
            aus[art][k_pfad(lang, "zh")] = seite_kanton(nach_id["zh"], Q)
            if g:
                aus[art][g_pfad(lang, g)] = seite_gemeinde(g, nach_id["zh"], Q)
    PARTNER[:] = gemerkt
    sprache("de")
    return aus


def seite_kanton(k, Q):
    benutzt = []
    start = PRAEFIX[LANG] + "/"
    pfad = k_pfad(LANG, k["id"])
    bl, bpfad = bund_ziel()
    orte = gemeinde_filter(gemeinde_tafel_liste(k["id"]), GM_ZEIGE, "kt")
    f = {"im": k["im"], "des": k["des"], "name": k["name"]}
    ziele = ["leine", "gemeinden", "pflichten", "neuer-hund"] + (["mehr"] if any(k.get(f) for f in FELDER) else [])
    inhalt = f"""<section class="hero mit-lage"><!--KRUMEN-->
{ch_lage(k["id"])}
{titel_merken(e(S["kt_h1"].format(**f)), k["id"])}
<p class="lede">{e(S["kt_lede"].format(**f))}</p>
{hinweis_uebersetzung(k, "k")}{hinweis_durchsicht(k)}
<p class="callout" data-ort-hinweis data-text="{e(S["kt_hinweis"].format(**f))}" hidden></p>
</section>
{wald(k, Q, benutzt, anker=True)}
{sprungleiste(ziele, fest=True)}
{regeln(k, Q, benutzt)}
<section class="sec" id="gemeinden">
<div class="sec-head"><h2>{e(S["kt_gm_h2"].format(**f))}</h2><p>{S["kt_gm_p"]}</p></div>
{orte}
<p><a class="text-link" href="{bpfad}">{S["link_schweiz"]}{in_sprache(bl)}</a></p>
<p><a class="text-link" href="{start}">{S["link_suche"]}</a></p>
</section>
{pflichten(k, Q, benutzt)}
{abschnitt_neuer_hund(k)}{abschnitt_partner(k["id"], None, k["im"])}
{abschnitt_mehr(k, Q, benutzt)}
<section class="sec" id="themen">
<div class="sec-head"><h2>{S["kt_themen_h2"]}</h2><p>{S["kt_themen_p"]}</p></div>
<details class="more themen-zu"><summary>{e(S["ux3"]["themen_auf"].format(n=len(themen_da())))}</summary>{themenleiste()}</details>
{vergleich_verweis(k, bei_umzug=False)}
</section>"""
    # «Hundegesetz» steht nur im Titel, wenn die Seite einen Erlass dieses Namens zitiert. Sonst nennt der Titel
    # die Themen ohne das Wort (Text kt_titel_ohne, nur auf Deutsch nötig: Die anderen Sprachen nennen kein Gesetz).
    gesetz = any("hundegesetz" in (Q[key]["kurz"] + " " + Q[key]["lang"]).lower() for key in benutzt)
    titel = S["kt_titel"] if gesetz or "kt_titel_ohne" not in S else S["kt_titel_ohne"]
    return seite(pfad, titel.format(**f), beschr_kanton(k),
                 inhalt, [(S["start"], start), (k["name"], pfad)], k["geprueft"], benutzt, Q,
                 alt={l: k_pfad(l, k["id"]) for l in k_sprachen(k["id"])}, skripte=MERKEN + AUFKLAPPEN + FILTER_SKRIPT)


def seite_gemeinde(g, k, Q):
    benutzt = []
    start = PRAEFIX[LANG] + "/"
    bl, bpfad = bund_ziel()
    andere = gemeinde_tafel_liste(k["id"], ohne=g["bfs"])
    orte = gemeinde_filter(andere, 0 if len(andere) >= GM_MIN_FILTER else len(andere), "gm")
    stand = min(g["geprueft"], k["geprueft"])
    f = {"in_ort": g["in_ort"], "im": k["im"], "des": k["des"]}
    weiter = S["gm_weitere"].format(**f) if andere else S["gm_weiter_h2"]
    inhalt = f"""<section class="hero mit-lage"><!--KRUMEN-->
{ch_lage(k["id"], g["bfs"])}
{titel_merken(e(S["gm_h1"].format(**f)), f'{k["id"]}/{g["id"]}')}
{hinweis_uebersetzung(g, "g")}
</section>
{lokal(g, Q, benutzt)}
{wald(k, Q, benutzt, g.get("hinweis_heute"), kurz=True)}
{regeln(k, Q, benutzt, kompakt=True)}
{pflichten_kurz(k, Q, benutzt)}{abschnitt_partner(k["id"], g["id"], g["in_ort"])}
<section class="sec">
<div class="sec-head"><h2>{e(weiter)}</h2></div>
{orte}
<p><a class="text-link" href="{k_pfad(LANG, k["id"])}">{e(S["gm_kanton"].format(**f))}</a></p>
<p><a class="text-link" href="{bpfad}">{S["link_schweiz"]}{in_sprache(bl)}</a></p>
<p><a class="text-link" href="{start}">{S["link_suche"]}</a></p>
</section>"""
    pfad = g_pfad(LANG, g)
    return seite(pfad, S["gm_titel"].format(**f), beschr_gemeinde(g, k, stand),
                 inhalt, [(S["start"], start), (k["name"], k_pfad(LANG, k["id"])), (g["name"], pfad)],
                 stand, benutzt, Q, alt=g_sprachen(g["bfs"]), skripte=MERKEN + AUFKLAPPEN + FILTER_SKRIPT)


# Gassi-Karte der ganzen Schweiz (/karte/, Entwurf vom 17. Dezember 2026). Die Seite lädt bis zum Klick nichts Fremdes.
# Danach: Kartenprogramm aus /assets/karte/, Kartenbilder und amtliche Ebenen von wmts.geo.admin.ch (swisstopo, BAFU),
# dazu die eigenen Dateien /assets/orte.json, /assets/orte-koord.json und daten.json dieser Sprache.
# Was an einem Punkt gilt, sucht assets/gassikarte.js im Browser: nächster Ort aus dem Ortsverzeichnis, dessen Gemeinde
# und Kanton, dazu die Regeln aus daten.json. Der Standort verlässt den Browser nie.
GK_EBENEN = [  # (Schlüssel, Ebenen auf wmts.geo.admin.ch, Endung, Deckkraft, Quellen)
    ("wald", ["ch.swisstopo.swisstlm3d-wald"], "png", 0.45, []),
    ("gemeinden", ["ch.swisstopo.swissboundaries3d-gemeinde-flaeche.fill"], "png", 0.7, []),
    # Wildruhezonen (ch.bafu.wrz-wildruhezonen_portal) nicht eingebunden: geocat.ch nennt für die Daten der Kantone
    # keine Lizenz (geprüft am 18.12.2026). Die Seite verlinkt stattdessen die Karte des Bundes (GK_WRZ_KARTE).
    ("jagd", ["ch.bafu.bundesinventare-jagdbanngebiete"], "png", 0.65, []),
    ("vogel", ["ch.bafu.bundesinventare-vogelreservate"], "png", 0.65, []),
    # Seit 18.12.2026 (Wunsch von Joss): Alpweiden mit Herdenschutzhunden und die Biotope von nationaler Bedeutung.
    # Beide BAFU, laut geocat.ch «Opendata OPEN» (Herdenschutzhunde) und «Opendata BY» (Bundesinventare), geprüft am
    # 18.12.2026. Kantonale Naturschutzgebiete gibt es nicht als Datensatz der ganzen Schweiz.
    ("herden", ["ch.bafu.alpweiden-herdenschutzhunde"], "png", 0.6, ["ch_bafu_alpweiden_hsh"]),
    ("schutz", ["ch.bafu.bundesinventare-flachmoore", "ch.bafu.bundesinventare-hochmoore", "ch.bafu.bundesinventare-auen",
                "ch.bafu.bundesinventare-amphibien"], "png", 0.55,
     ["ch_bafu_flachmoore", "ch_bafu_hochmoore", "ch_bafu_auen", "ch_bafu_amphibien"]),
]
W_ = "https://wmts.geo.admin.ch/1.0.0/{}/default/current/3857/{{z}}/{{x}}/{{y}}.{}"
GK_GRUND = {  # Kartenhintergründe von swisstopo, alle frei mit «© swisstopo». Der erste ist die Vorgabe (Luftbild, Wunsch von Joss vom 18.12.2026).
    "luftbild": [{"u": W_.format("ch.swisstopo.swissimage", "jpeg"), "von": 8, "bis": 18, "o": 1}],
    "grau": [{"u": W_.format("ch.swisstopo.pixelkarte-grau", "jpeg"), "von": 8, "bis": 13, "o": 0.75},
             {"u": W_.format("ch.swisstopo.swisstlm3d-karte-grau", "png"), "von": 14, "bis": 18, "o": 0.75}],
    "farbig": [{"u": W_.format("ch.swisstopo.pixelkarte-farbe", "jpeg"), "von": 8, "bis": 13, "o": 1},
               {"u": W_.format("ch.swisstopo.swisstlm3d-karte-farbe", "png"), "von": 14, "bis": 18, "o": 1}],
}
GK_WRZ_KARTE = "https://map.geo.admin.ch/?layers=ch.bafu.wrz-wildruhezonen_portal&lang="

TEXTE["de"]["gk"] = {
    "pfad": "Gassi-Karte",
    "h1": "Gassi-Karte der Schweiz",
    "titel": "Gassi-Karte Schweiz: Leinenpflicht, Wildruhezonen, Schutzgebiete | Gassi-Kompass",
    "beschr": "Karte der ganzen Schweiz: Wald, Jagdbanngebiete, Vogelreservate, Moore, Auen und Alpweiden mit Herdenschutzhunden, dazu die Hunderegeln des Kantons und der Gemeinde an der Stelle, die du wählst, auf Wunsch an deinem Standort.",
    "lede": "Verschiebe die Karte oder such einen Ort, und du siehst, was dort für Hunde gilt: Leinenpflicht im Wald, Schutzgebiete und die Regeln von Kanton und Gemeinde.",
    "einwilligung": "Die Karte lädt Kartenbilder und Ebenen vom Bundesamt für Landestopografie swisstopo (Server geo.admin.ch). Dessen Server erfährt dabei deine IP-Adresse und den Kartenausschnitt. Bis du die Karte lädst, ruft diese Seite nichts von fremden Servern ab.",
    "laden": "Karte laden", "laden_ort": "Karte an meinem Standort laden",
    "ohne_js": "Die Karte braucht JavaScript. Die Regeln jedes Kantons und vieler Gemeinden findest du über die Suche auf der Startseite.",
    "standort_hinweis": "Dein Standort bleibt in deinem Browser. Die Seite speichert und sendet ihn nicht.",
    "suche_label": "Ort suchen", "suche_beispiel": "Ort oder Postleitzahl",
    "grund": "Kartenhintergrund", "grund_namen": {"luftbild": "Luftbild", "grau": "Grau", "farbig": "Farbig"},
    "wrz_link": "Wildruhezonen auf der Karte des Bundes", "karte_h2": "Karte",
    "ebenen": "Ebenen",
    "ebene": {"wald": "Wald", "gemeinden": "Gemeindegrenzen", "wrz": "Wildruhezonen", "jagd": "Jagdbanngebiete", "vogel": "Vogelreservate",
              "herden": "Alpweiden mit Herdenschutzhunden", "schutz": "Moore, Auen, Amphibien", "zonen": "Hundezonen Zürich"},
    "hinweis": "Die Karte fasst amtliche Regeln zusammen. Vor Ort gelten die Tafeln und die Signalisation.",
    "nachweis": "Kartenbild, Luftbild, Wald, Gemeindegrenzen und Wegnetz (swissTLM3D): © swisstopo. Jagdbanngebiete, Vogelreservate, Alpweiden mit Herdenschutzhunden, Moore, Auen und Amphibienlaichgebiete: BAFU. Hundezonen: Stadt Zürich.",
    "h2_lesen": "So liest du die Karte",
    "lesen": [("wald", "Wald: Ob und wann dein Hund dort an die Leine muss, legt der Kanton fest. Was an der gewählten Stelle gilt, steht unter der Karte."),
              ("wrz", "Wildruhezonen zeigt diese Karte nicht, sondern die Karte des Bundes. In rechtsverbindlichen Wildruhezonen darfst du nur auf den eingezeichneten Routen und Wegen gehen. In empfohlenen Zonen sind die Wege eine Empfehlung. Das BAFU sagt selbst, dass der Datensatz Lücken hat."),
              ("jagd", "Jagdbanngebiete und Vogelreservate des Bundes: {bund}"),
              ("herden", "Alpweiden mit Herdenschutzhunden: Auf diesen Weiden schützen Hunde eine Herde vor Angriffen, vor allem von Wölfen. Meist sind es Schafe oder Ziegen, manchmal Rinder. Datensatz des BAFU für 2026."),
              ("schutz", "Moore, Auen und Amphibienlaichgebiete von nationaler Bedeutung (Bundesinventare). Was dort für Hunde gilt, legt der Kanton fest. Vor Ort gelten die Tafeln."),
              ("zonen", "Hundezonen der Stadt Zürich: grün Freilaufzone, rost Leinenpflicht, gestrichelt Leinenpflicht zu bestimmten Zeiten, dunkel Hundeverbot. Steht das Kreuz in einer Zone, steht sie unter der Karte. Datensatz der Stadt, Stand {stand}."),
              ("gemeinden", "Gemeindegrenzen: Die Regeln unter der Karte gehören zum nächsten Ort. Nahe einer Grenze kann die Nachbargemeinde zuständig sein.")],
    "h3_grenzen": "Was die Karte nicht zeigt",
    "grenzen": ["Kantonale und kommunale Naturschutzgebiete. Einen Datensatz für die ganze Schweiz gibt es nicht. Was dort gilt, steht bei Kanton und Gemeinde.",
                "Weiden mit Vieh ohne Herdenschutzhunde.",
                "Orte, an denen eine Gemeinde Leinenpflicht oder Hundeverbot verfügt hat, ausser in der Stadt Zürich. Solche Orte stehen als Liste bei Kanton und Gemeinde.",
                "Den genauen Verlauf jeder Grenze. Vor Ort gelten die Tafeln."],
    "zuerich": "Karte der Hundezonen in Zürich",
    "quelle_wrz": "Legende der Wildruhezonen (BAFU)",
    "kachel": "Was gilt hier? Wald, Schutzgebiete und die Regeln von Kanton und Gemeinde auf einer Karte.",
    "js": {
        "blatt": "Gassi-Karte der Schweiz",
        "laedt": "Die Karte wird geladen.",
        "fehler": "Die Karte liess sich nicht laden. Versuch es später noch einmal.",
        "bereit": "Verschiebe die Karte. Unter der Karte steht, was am Kreuz in der Mitte gilt.",
        "standort": "Meinen Standort zeigen", "standort_aus": "Standort ausblenden",
        "standort_sucht": "Dein Standort wird gesucht.",
        "standort_da": "Dein Standort ist eingezeichnet.",
        "standort_aussen": "Dein Standort liegt ausserhalb der Schweiz.",
        "standort_fehlt": "Der Standort ist nicht freigegeben oder nicht verfügbar.",
        "hier_ort": "An deinem Standort", "hier_mitte": "Am Kreuz in der Kartenmitte",
        "naechster": "Nächster Ort: {ort}, rund {km} km entfernt.",
        "ausland": "Hier ist kein Ort der Schweiz in der Nähe. Die Karte kennt nur die Regeln der Schweiz.",
        "wald_h": "Leine im Wald", "zone_h": "Hundezone", "wild_h": "Wild und Schutzgebiete", "bund_h": "Schutzgebiete des Bundes",
        "gemeinde_h": "Regeln {in_ort}",
        "gemeinde_keine": "Zu {gemeinde} hat Gassi-Kompass keine eigene Seite. Lokale Regeln kennt die Gemeindeverwaltung.",
        "gemeinde_andere": "Seite der Gemeinde",
        "zum_kanton": "Alle Regeln {des}", "zur_gemeinde": "Alle Regeln {in_ort}", "zu_zonen": "Karte der Hundezonen {in_ort}",
        "km": ",", "treffer_keine": "Kein Ort gefunden.", "treffer": "{n} Orte gefunden.",
        "zoom_rein": "Vergrössern", "zoom_raus": "Verkleinern",
    },
}
TEXTE["fr"]["gk"] = {
    "pfad": "Carte promenade",
    "h1": "Carte des promenades en Suisse",
    "titel": "Carte des promenades avec un chien en Suisse : laisse, zones de tranquillité, zones protégées | Gassi-Kompass",
    "beschr": "Carte de toute la Suisse : forêts, districts francs, réserves d'oiseaux, marais, zones alluviales et alpages avec chiens de protection, avec les règles du canton et de la commune à l'endroit choisi, si tu le souhaites à ta position.",
    "lede": "Déplace la carte ou cherche un lieu, et tu vois ce qui s'applique aux chiens à cet endroit : laisse en forêt, zones protégées et règles du canton et de la commune.",
    "einwilligung": "La carte charge des images et des couches de l'Office fédéral de topographie swisstopo (serveur geo.admin.ch). Ce serveur apprend ainsi ton adresse IP et la partie de la carte affichée. Tant que tu ne charges pas la carte, cette page ne demande rien à des serveurs externes.",
    "laden": "Charger la carte", "laden_ort": "Charger la carte à ma position",
    "ohne_js": "La carte a besoin de JavaScript. Les règles de chaque canton et de nombreuses communes se trouvent avec la recherche de la page d'accueil.",
    "standort_hinweis": "Ta position reste dans ton navigateur. La page ne l'enregistre pas et ne l'envoie pas.",
    "suche_label": "Chercher un lieu", "suche_beispiel": "Lieu ou numéro postal",
    "grund": "Fond de carte", "grund_namen": {"grau": "Gris", "farbig": "Couleur", "luftbild": "Photo aérienne"},
    "wrz_link": "Zones de tranquillité sur la carte de la Confédération", "karte_h2": "Carte",
    "ebenen": "Couches",
    "ebene": {"wald": "Forêt", "gemeinden": "Limites communales", "wrz": "Zones de tranquillité", "jagd": "Districts francs", "vogel": "Réserves d'oiseaux",
              "herden": "Alpages avec chiens de protection", "schutz": "Marais, zones alluviales, batraciens", "zonen": "Zones pour chiens Zurich"},
    "hinweis": "La carte résume des règles officielles. Sur place, les panneaux et la signalisation font foi.",
    "nachweis": "Fond de carte, photo aérienne, forêt, limites communales et réseau de chemins (swissTLM3D) : © swisstopo. Districts francs, réserves d'oiseaux, alpages avec chiens de protection, marais, zones alluviales et sites de batraciens : OFEV. Zones pour chiens : Ville de Zurich.",
    "h2_lesen": "Comment lire la carte",
    "lesen": [("wald", "Forêt : le canton fixe si et quand ton chien doit y être en laisse. Ce qui s'applique à l'endroit choisi figure sous la carte."),
              ("wrz", "Zones de tranquillité : cette carte ne les montre pas, la carte de la Confédération oui. Dans les zones juridiquement contraignantes, tu ne peux emprunter que les itinéraires et chemins indiqués. Dans les zones recommandées, les chemins sont une recommandation. L'OFEV indique lui-même que les données présentent des lacunes."),
              ("jagd", "Districts francs et réserves d'oiseaux de la Confédération : {bund}"),
              ("herden", "Alpages avec chiens de protection des troupeaux : sur ces pâturages, des chiens protègent un troupeau contre les attaques, surtout celles des loups. Il s'agit le plus souvent de moutons ou de chèvres, parfois de bovins. Données de l'OFEV pour 2026."),
              ("schutz", "Marais, zones alluviales et sites de reproduction de batraciens d'importance nationale (inventaires fédéraux). Le canton fixe ce qui s'y applique aux chiens. Sur place, les panneaux font foi."),
              ("zonen", "Zones pour chiens de la ville de Zurich : vert, espace de liberté ; rouille, laisse obligatoire ; en traitillé, laisse obligatoire à certaines périodes ; foncé, chiens interdits. Si la croix est dans une zone, celle-ci figure sous la carte. Données de la Ville, état au {stand}."),
              ("gemeinden", "Limites communales : les règles sous la carte sont celles du lieu le plus proche. Près d'une limite, la commune voisine peut être compétente.")],
    "h3_grenzen": "Ce que la carte ne montre pas",
    "grenzen": ["Les réserves naturelles cantonales et communales. Il n'existe pas de jeu de données pour toute la Suisse. Ce qui s'y applique figure chez le canton et la commune.",
                "Les pâturages avec du bétail sans chiens de protection.",
                "Les lieux où une commune impose la laisse ou interdit les chiens, sauf en ville de Zurich. Ces lieux figurent en liste chez le canton et la commune.",
                "Le tracé exact de chaque limite. Sur place, les panneaux font foi."],
    "zuerich": "carte des zones pour chiens à Zurich",
    "quelle_wrz": "Légende des zones de tranquillité (OFEV)",
    "kachel": "Que faut-il respecter ici ? Forêt, zones protégées et règles du canton et de la commune sur une carte.",
    "js": {
        "blatt": "Carte des promenades en Suisse",
        "laedt": "La carte se charge.",
        "fehler": "La carte n'a pas pu être chargée. Réessaie plus tard.",
        "bereit": "Déplace la carte. Sous la carte figure ce qui s'applique à la croix au centre.",
        "standort": "Afficher ma position", "standort_aus": "Masquer ma position",
        "standort_sucht": "Recherche de ta position.",
        "standort_da": "Ta position est indiquée.",
        "standort_aussen": "Ta position se trouve hors de Suisse.",
        "standort_fehlt": "La position n'est pas autorisée ou pas disponible.",
        "hier_ort": "À ta position", "hier_mitte": "À la croix au centre de la carte",
        "naechster": "Lieu le plus proche : {ort}, à environ {km} km.",
        "ausland": "Aucun lieu de Suisse n'est proche d'ici. La carte ne connaît que les règles suisses.",
        "wald_h": "Laisse en forêt", "zone_h": "Zone pour chiens", "wild_h": "Faune sauvage et zones protégées", "bund_h": "Zones protégées fédérales",
        "gemeinde_h": "Règles {in_ort}",
        "gemeinde_keine": "Gassi-Kompass n'a pas de page pour {gemeinde}. L'administration communale connaît les règles locales.",
        "gemeinde_andere": "Page de la commune",
        "zum_kanton": "Toutes les règles {des}", "zur_gemeinde": "Toutes les règles {in_ort}", "zu_zonen": "Carte des zones pour chiens {in_ort}",
        "km": ",", "treffer_keine": "Aucun lieu trouvé.", "treffer": "{n} lieux trouvés.",
        "zoom_rein": "Agrandir", "zoom_raus": "Réduire",
    },
}
TEXTE["it"]["gk"] = {
    "pfad": "Mappa passeggiate",
    "h1": "Mappa delle passeggiate in Svizzera",
    "titel": "Mappa delle passeggiate con il cane in Svizzera: guinzaglio, zone di quiete, zone protette | Gassi-Kompass",
    "beschr": "Mappa di tutta la Svizzera: boschi, bandite federali, riserve di uccelli, paludi, zone golenali e alpeggi con cani da protezione, con le regole del Cantone e del Comune nel punto scelto, se vuoi nella tua posizione.",
    "lede": "Sposta la mappa o cerca un luogo e vedi che cosa vale lì per i cani: guinzaglio nel bosco, zone protette e regole del Cantone e del Comune.",
    "einwilligung": "La mappa carica immagini e livelli dell'Ufficio federale di topografia swisstopo (server geo.admin.ch). Il server riceve così il tuo indirizzo IP e la parte di mappa visualizzata. Finché non carichi la mappa, questa pagina non chiede nulla a server esterni.",
    "laden": "Carica la mappa", "laden_ort": "Carica la mappa nella mia posizione",
    "ohne_js": "La mappa ha bisogno di JavaScript. Le regole di ogni Cantone e di molti Comuni si trovano con la ricerca nella pagina iniziale.",
    "standort_hinweis": "La tua posizione resta nel tuo browser. La pagina non la salva e non la invia.",
    "suche_label": "Cerca un luogo", "suche_beispiel": "Luogo o numero postale",
    "grund": "Sfondo della mappa", "grund_namen": {"grau": "Grigio", "farbig": "A colori", "luftbild": "Foto aerea"},
    "wrz_link": "Zone di quiete sulla mappa della Confederazione", "karte_h2": "Mappa",
    "ebenen": "Livelli",
    "ebene": {"wald": "Bosco", "gemeinden": "Confini comunali", "wrz": "Zone di quiete", "jagd": "Bandite federali", "vogel": "Riserve di uccelli",
              "herden": "Alpeggi con cani da protezione", "schutz": "Paludi, zone golenali, anfibi", "zonen": "Zone per cani Zurigo"},
    "hinweis": "La mappa riassume regole ufficiali. Sul posto valgono i cartelli e la segnaletica.",
    "nachweis": "Mappa di base, foto aerea, bosco, confini comunali e rete di sentieri (swissTLM3D): © swisstopo. Bandite federali, riserve di uccelli, alpeggi con cani da protezione, paludi, zone golenali e siti di anfibi: UFAM. Zone per cani: Città di Zurigo.",
    "h2_lesen": "Come leggere la mappa",
    "lesen": [("wald", "Bosco: è il Cantone a stabilire se e quando il cane deve stare al guinzaglio. Che cosa vale nel punto scelto è indicato sotto la mappa."),
              ("wrz", "Zone di quiete: questa mappa non le mostra, la mappa della Confederazione sì. Nelle zone giuridicamente vincolanti puoi percorrere solo gli itinerari e i sentieri segnati. Nelle zone raccomandate i sentieri sono una raccomandazione. L'UFAM stesso indica che i dati sono lacunosi."),
              ("jagd", "Bandite federali e riserve di uccelli della Confederazione: {bund}"),
              ("herden", "Alpeggi con cani da protezione delle greggi: su questi pascoli dei cani proteggono un gregge dagli attacchi, soprattutto dei lupi. Per lo più si tratta di pecore o capre, a volte di bovini. Dati dell'UFAM per il 2026."),
              ("schutz", "Paludi, zone golenali e siti di riproduzione di anfibi d'importanza nazionale (inventari federali). Che cosa vale per i cani lo stabilisce il Cantone. Sul posto valgono i cartelli."),
              ("zonen", "Zone per cani della città di Zurigo: verde area di svago, ruggine obbligo di guinzaglio, tratteggiato obbligo di guinzaglio in determinati periodi, scuro divieto per i cani. Se la croce è in una zona, la zona è indicata sotto la mappa. Dati della Città, stato al {stand}."),
              ("gemeinden", "Confini comunali: le regole sotto la mappa sono quelle del luogo più vicino. Vicino a un confine può essere competente il Comune vicino.")],
    "h3_grenzen": "Che cosa la mappa non mostra",
    "grenzen": ["Le riserve naturali cantonali e comunali. Non esiste un set di dati per tutta la Svizzera. Che cosa vale è indicato presso il Cantone e il Comune.",
                "I pascoli con bestiame senza cani da protezione.",
                "I luoghi in cui un Comune impone il guinzaglio o vieta i cani, tranne nella città di Zurigo. Questi luoghi sono elencati presso il Cantone e il Comune.",
                "Il tracciato esatto di ogni confine. Sul posto valgono i cartelli."],
    "zuerich": "mappa delle zone per cani a Zurigo",
    "quelle_wrz": "Legenda delle zone di quiete (UFAM)",
    "kachel": "Che cosa vale qui? Bosco, zone protette e regole del Cantone e del Comune su una mappa.",
    "js": {
        "blatt": "Mappa delle passeggiate in Svizzera",
        "laedt": "La mappa si sta caricando.",
        "fehler": "Non è stato possibile caricare la mappa. Riprova più tardi.",
        "bereit": "Sposta la mappa. Sotto la mappa trovi che cosa vale nel punto della croce al centro.",
        "standort": "Mostra la mia posizione", "standort_aus": "Nascondi la posizione",
        "standort_sucht": "Ricerca della tua posizione.",
        "standort_da": "La tua posizione è indicata.",
        "standort_aussen": "La tua posizione si trova fuori dalla Svizzera.",
        "standort_fehlt": "La posizione non è autorizzata o non è disponibile.",
        "hier_ort": "Nella tua posizione", "hier_mitte": "Alla croce al centro della mappa",
        "naechster": "Luogo più vicino: {ort}, a circa {km} km.",
        "ausland": "Qui vicino non c'è nessun luogo della Svizzera. La mappa conosce solo le regole svizzere.",
        "wald_h": "Guinzaglio nel bosco", "zone_h": "Zona per cani", "wild_h": "Selvaggina e zone protette", "bund_h": "Zone protette federali",
        "gemeinde_h": "Regole {in_ort}",
        "gemeinde_keine": "Gassi-Kompass non ha una pagina per {gemeinde}. Le regole locali le conosce l'amministrazione comunale.",
        "gemeinde_andere": "Pagina del Comune",
        "zum_kanton": "Tutte le regole {des}", "zur_gemeinde": "Tutte le regole {in_ort}", "zu_zonen": "Mappa delle zone per cani {in_ort}",
        "km": ",", "treffer_keine": "Nessun luogo trovato.", "treffer": "{n} luoghi trovati.",
        "zoom_rein": "Ingrandisci", "zoom_raus": "Riduci",
    },
}
TEXTE["en"]["gk"] = {
    "pfad": "Dog walk map",
    "h1": "Dog walk map of Switzerland",
    "titel": "Dog walk map of Switzerland: leash rules, wildlife rest areas, protected areas | Gassi-Kompass",
    "beschr": "Map of all of Switzerland: forests, federal no-hunting areas, bird reserves, mires, floodplains and alpine pastures with guardian dogs, with the dog rules of the canton and the municipality at the place you choose, at your location if you wish.",
    "lede": "Move the map or search for a place, and you see what applies to dogs there: leash in the forest, protected areas and the rules of the canton and the municipality.",
    "einwilligung": "The map loads map images and layers from the Federal Office of Topography swisstopo (server geo.admin.ch). Its server thereby learns your IP address and the map section shown. Until you load the map, this page requests nothing from other servers.",
    "laden": "Load map", "laden_ort": "Load map at my location",
    "ohne_js": "The map needs JavaScript. The rules of every canton and of many municipalities can be found with the search on the home page.",
    "standort_hinweis": "Your location stays in your browser. The page neither stores nor sends it.",
    "suche_label": "Search for a place", "suche_beispiel": "Place or postcode",
    "grund": "Background map", "grund_namen": {"grau": "Grey", "farbig": "Colour", "luftbild": "Aerial photo"},
    "wrz_link": "Wildlife rest areas on the federal map", "karte_h2": "Map",
    "ebenen": "Layers",
    "ebene": {"wald": "Forest", "gemeinden": "Municipal borders", "wrz": "Wildlife rest areas", "jagd": "No-hunting areas", "vogel": "Bird reserves",
              "herden": "Pastures with guardian dogs", "schutz": "Mires, floodplains, amphibians", "zonen": "Dog zones Zurich"},
    "hinweis": "The map summarises official rules. On site, the signs apply.",
    "nachweis": "Base map, aerial photo, forest, municipal borders and path network (swissTLM3D): © swisstopo. No-hunting areas, bird reserves, pastures with guardian dogs, mires, floodplains and amphibian sites: FOEN. Dog zones: City of Zurich.",
    "h2_lesen": "How to read the map",
    "lesen": [("wald", "Forest: the canton decides whether and when your dog must be on a leash there. What applies at the chosen place is shown below the map."),
              ("wrz", "Wildlife rest areas: this map does not show them, the federal map does. In legally binding rest areas you may only use the routes and paths marked. In recommended areas the paths are a recommendation. The FOEN itself says that the data has gaps."),
              ("jagd", "Federal no-hunting areas and bird reserves: {bund}"),
              ("herden", "Alpine pastures with livestock guardian dogs: on these pastures, dogs protect a herd from attacks, above all by wolves. Mostly these are sheep or goats, sometimes cattle. FOEN data for 2026."),
              ("schutz", "Mires, floodplains and amphibian spawning sites of national importance (federal inventories). The canton decides what applies to dogs there. On site, the signs apply."),
              ("zonen", "Dog zones of the city of Zurich: green off-leash area, rust leash requirement, dashed leash requirement at certain times, dark dog ban. If the cross is in a zone, it is shown below the map. The city's dataset, as of {stand}."),
              ("gemeinden", "Municipal borders: the rules below the map belong to the nearest place. Close to a border, the neighbouring municipality may be responsible.")],
    "h3_grenzen": "What the map does not show",
    "grenzen": ["Cantonal and municipal nature reserves. There is no dataset for all of Switzerland. What applies there is listed on the canton and municipality pages.",
                "Pastures with livestock but no guardian dogs.",
                "Places where a municipality requires a leash or bans dogs, except in the city of Zurich. Such places are listed on the canton and municipality pages.",
                "The exact course of each border. On site, the signs apply."],
    "zuerich": "map of dog zones in Zurich",
    "quelle_wrz": "Legend of the wildlife rest areas (FOEN, in German)",
    "kachel": "What applies here? Forest, protected areas and the rules of canton and municipality on one map.",
    "js": {
        "blatt": "Dog walk map of Switzerland",
        "laedt": "Loading the map.",
        "fehler": "The map could not be loaded. Please try again later.",
        "bereit": "Move the map. Below the map you see what applies at the cross in the centre.",
        "standort": "Show my location", "standort_aus": "Hide my location",
        "standort_sucht": "Looking for your location.",
        "standort_da": "Your location is shown.",
        "standort_aussen": "Your location is outside Switzerland.",
        "standort_fehlt": "Location access is not allowed or not available.",
        "hier_ort": "At your location", "hier_mitte": "At the cross in the centre of the map",
        "naechster": "Nearest place: {ort}, about {km} km away.",
        "ausland": "There is no Swiss place near here. The map only knows the rules of Switzerland.",
        "wald_h": "Leash in the forest", "zone_h": "Dog zone", "wild_h": "Wildlife and protected areas", "bund_h": "Federal protected areas",
        "gemeinde_h": "Rules {in_ort}",
        "gemeinde_keine": "Gassi-Kompass has no page for {gemeinde}. The municipal administration knows the local rules.",
        "gemeinde_andere": "Page of the municipality",
        "zum_kanton": "All rules {des}", "zur_gemeinde": "All rules {in_ort}", "zu_zonen": "Map of dog zones {in_ort}",
        "km": ".", "treffer_keine": "No place found.", "treffer": "{n} places found.",
        "zoom_rein": "Zoom in", "zoom_raus": "Zoom out",
    },
}


def gk_pfad(lang=None):
    return PRAEFIX[lang or LANG] + "/karte/"


def gk_da(lang=None):
    """Die Gassi-Karte gibt es in jeder Sprache mit Kantonen und Texten."""
    lang = lang or LANG
    return bool(W[lang]["k"]) and "gk" in TEXTE[lang]


def gk_bund():
    """Karte «Wild und Schutzgebiete» des Bundes in der Sprache der Seite: erster Satz und die Quellen dazu."""
    b = W[LANG].get("b") or {}
    c = next((c for c in b.get("karten", []) if c.get("id") == "wild"), None)
    if not c:
        return "", []
    m = re.match(r".+?[.!?](?=\s|$)", c["text"])
    return (m.group(0) if m else c["text"]), c["quellen"][:2]


def gk_daten():
    """daten.json dieser Sprache: je Kanton Leine im Wald, Wild und Schutzgebiete, Orte mit Leine oder Verbot,
    je Gemeinde mit Seite die Kurzangaben ihrer Karten. Schlüssel der Gemeinde ist die Adresse ihrer Seite in dieser
    Sprache, wie sie im Ortsverzeichnis steht. Nur Angaben, die schon auf den Seiten stehen."""
    J = S["gk"]["js"]
    kantone = {}
    for k in W[LANG]["k"]:
        f = {"des": k["des"]}
        w, c = k["wald"], wald_karte(k["wald"])
        wald = {"m": c["marke"], "t": c["ton"], "w": c["wert"], "k": k["vergleich"]["wald"]}
        if w.get("saison"):
            d = daten_wald(w)
            wald.update({"v": w["von"], "b": w["bis"], "ig": S["heute"]["in_gross"], "ag": S["heute"]["aus_gross"],
                         "it": S["heute"]["in_text"].format(**d), "at": S["heute"]["aus_text"].format(**d),
                         "tage": S["heute"]["tage"], "tagen": S["heute"]["tagen"], "noch": S["heute"]["noch"],
                         "letzter": S["heute"]["letzter"]})
        kantone[k["id"]] = {
            "n": k["name"], "u": k_pfad(LANG, k["id"]), "z": J["zum_kanton"].format(**f), "w": wald,
            "x": (k.get("wild") or {}).get("text", ""),
            "l": k.get("leine", {}).get("punkte", []), "v": k.get("verbot", {}).get("punkte", []),
        }
    gemeinden = {}
    for g in W[LANG]["g"]:
        f = {"in_ort": g["in_ort"]}
        geo = karten_geo(g)
        gemeinden[g_pfad(LANG, g)] = {
            "n": g["name"], "h": J["gemeinde_h"].format(**f), "z": J["zur_gemeinde"].format(**f),
            "c": [[c["titel"], c["wert"]] for c in g["karten"]], "a": g.get("hinweis_heute", ""),
            "k": karte_pfad(LANG, g) if geo else "", "kz": J["zu_zonen"].format(**f) if geo else "",
        }
    bund, _ = gk_bund()
    return json.dumps({"k": kantone, "g": gemeinden, "b": bund, "lt": S["leine_h3"], "vt": S["verbot_h3"]},
                      ensure_ascii=False, separators=(",", ":"))


def gk_umriss(zonen):
    """Umriss [Süd, West, Nord, Ost] in Grad aller Flächen einer Datei der Hundezonen (Ringe wie in assets/karte.js)."""
    xs, ys = [], []
    for z in zonen:
        for teil in z["g"]:
            for flach in teil:
                x, y = flach[0], flach[1]
                xs.append(x); ys.append(y)
                for i in range(2, len(flach), 2):
                    x += flach[i]; y += flach[i + 1]
                    xs.append(x); ys.append(y)
    return [round(min(ys) / 1e5, 4), round(min(xs) / 1e5, 4), round(max(ys) / 1e5, 4), round(max(xs) / 1e5, 4)]


def gk_grenze():
    """Landesgrenze aus swissBOUNDARIES3D (wegnetz/grenze.json, von tools/wegnetz.py), sonst nichts."""
    return ' data-grenze="/wegnetz/grenze.json"' if (ROOT / "wegnetz" / "grenze.json").exists() else ""


# Gassi-Planer auf der Gassi-Karte (Entwurf vom 18. Dezember 2026, Wunsch von Joss: Distanz, flach, Wald, Park oder
# See, Rundgang oder Ziel). Rechnet im Browser auf dem Wegnetz aus swissTLM3D (tools/wegnetz.py, Ordner wegnetz/).
# Ohne wegnetz/index.json gibt es den Planer nicht.
GP_NETZ = "/wegnetz/"

TEXTE["de"]["gp"] = {
    "h3": "Gassi-Route planen",
    "p": "Die Route beginnt am Kreuz in der Kartenmitte oder an dem Start, den du setzt.",
    "art": "Art", "rund": "Rundgang", "ziel": "Zum Ziel",
    "distanz": "Länge des Rundgangs",
    "wunsch": "Möglichst", "wuensche": {"wald": "durch Wald", "park": "durch Parks", "wasser": "am Wasser"},
    "flach": "flach",
    "start_setzen": "Start hier setzen", "ziel_setzen": "Ziel hier setzen",
    "ziel_p": "Verschiebe die Karte zum Ziel und tippe auf «Ziel hier setzen».",
    "planen": "Route planen", "andere": "Andere Route",
    "start_h": "Start an einer Adresse",
    "platz": "Strasse Nummer, Ort",
    "suchen": "Suchen",
    "adresse_p": "Die Adresse geht erst nach «Suchen» an die Adresssuche von swisstopo (geo.admin.ch). Gemerkte Startpunkte bleiben in deinem Browser.",
    "merken": "Start merken",
    "favoriten": "Gemerkte Startpunkte",
    "js": {
        "adresse_kurz": "Gib eine Adresse mit Strasse und Ort ein.",
        "adresse_sucht": "Die Adresse wird gesucht.",
        "adresse_keine": "Diese Adresse fand sich nicht. Prüfe Strasse, Nummer und Ort.",
        "adresse_waehlen": "Wähle die passende Adresse.",
        "adresse_fehler": "Die Adresssuche antwortet gerade nicht. Versuch es später noch einmal.",
        "start_von": "Start: {name}.",
        "punkt": "Punkt {lat}, {lng}",
        "gemerkt": "Startpunkt gemerkt. Er bleibt in diesem Browser.",
        "nicht_gemerkt": "Dein Browser erlaubt das Merken nicht.",
        "entfernen": "{name} entfernen",
        "entfernt": "{name} entfernt.",
        "komma": ",", "rechnet": "Die Route wird berechnet.", "fertig": "Route geplant.",
        "fehler": "Die Route liess sich nicht berechnen. Versuch es später noch einmal.",
        "kein_netz": "Hier gibt es keine Wege in der Nähe des Starts.",
        "keine_route": "Zwischen Start und Ziel fand sich kein Weg.",
        "zu_weit": "Start und Ziel liegen zu weit auseinander. Wähle eine kürzere Strecke.",
        "erst_karte": "Lade zuerst die Karte.", "ziel_fehlt": "Setze zuerst ein Ziel.",
        "start_ok": "Start gesetzt.", "ziel_ok": "Ziel gesetzt.",
        "summe": "{km} km, {auf} Höhenmeter bergauf, rund {min} Minuten.",
        "anteil": {"wald": "{p} % im Wald", "wasser": "{p} % am Wasser", "park": "{p} % in Parks"},
        "strasse": "Ein Teil der Route führt über grössere Strassen.",
        "hinweis": "Die Route folgt dem Wegnetz von swisstopo. Ob Wege offen sind und ob Leine, Wildruhezonen oder Verbote gelten, zeigen die Tafeln vor Ort.",
    },
}
TEXTE["fr"]["gp"] = {
    "h3": "Planifier une promenade",
    "p": "L'itinéraire commence à la croix au centre de la carte ou au départ que tu fixes.",
    "art": "Type", "rund": "Boucle", "ziel": "Vers un but",
    "distanz": "Longueur de la boucle",
    "wunsch": "Si possible", "wuensche": {"wald": "en forêt", "park": "dans les parcs", "wasser": "au bord de l'eau"},
    "flach": "plat",
    "start_setzen": "Départ ici", "ziel_setzen": "But ici",
    "ziel_p": "Déplace la carte jusqu'au but et touche « But ici ».",
    "planen": "Planifier l'itinéraire", "andere": "Autre itinéraire",
    "start_h": "Départ à une adresse",
    "platz": "Rue numéro, localité",
    "suchen": "Chercher",
    "adresse_p": "L'adresse n'est envoyée à la recherche d'adresses de swisstopo (geo.admin.ch) qu'après « Chercher ». Les points de départ enregistrés restent dans ton navigateur.",
    "merken": "Enregistrer le départ",
    "favoriten": "Points de départ enregistrés",
    "js": {
        "adresse_kurz": "Saisis une adresse avec la rue et la localité.",
        "adresse_sucht": "Recherche de l'adresse en cours.",
        "adresse_keine": "Cette adresse est introuvable. Vérifie la rue, le numéro et la localité.",
        "adresse_waehlen": "Choisis la bonne adresse.",
        "adresse_fehler": "La recherche d'adresses ne répond pas pour le moment. Réessaie plus tard.",
        "start_von": "Départ : {name}.",
        "punkt": "Point {lat}, {lng}",
        "gemerkt": "Point de départ enregistré. Il reste dans ce navigateur.",
        "nicht_gemerkt": "Ton navigateur ne permet pas l'enregistrement.",
        "entfernen": "Supprimer {name}",
        "entfernt": "{name} supprimé.",
        "komma": ",", "rechnet": "Calcul de l'itinéraire.", "fertig": "Itinéraire planifié.",
        "fehler": "L'itinéraire n'a pas pu être calculé. Réessaie plus tard.",
        "kein_netz": "Il n'y a pas de chemin près du départ.",
        "keine_route": "Aucun chemin trouvé entre le départ et le but.",
        "zu_weit": "Le départ et le but sont trop éloignés. Choisis un trajet plus court.",
        "erst_karte": "Charge d'abord la carte.", "ziel_fehlt": "Fixe d'abord un but.",
        "start_ok": "Départ fixé.", "ziel_ok": "But fixé.",
        "summe": "{km} km, {auf} mètres de montée, environ {min} minutes.",
        "anteil": {"wald": "{p} % en forêt", "wasser": "{p} % au bord de l'eau", "park": "{p} % dans les parcs"},
        "strasse": "Une partie de l'itinéraire emprunte des routes importantes.",
        "hinweis": "L'itinéraire suit le réseau de chemins de swisstopo. Les panneaux sur place indiquent si les chemins sont ouverts et si la laisse, des zones de tranquillité ou des interdictions s'appliquent.",
    },
}
TEXTE["it"]["gp"] = {
    "h3": "Pianificare una passeggiata",
    "p": "Il percorso inizia alla croce al centro della mappa o alla partenza che imposti.",
    "art": "Tipo", "rund": "Giro ad anello", "ziel": "Verso una meta",
    "distanz": "Lunghezza del giro",
    "wunsch": "Se possibile", "wuensche": {"wald": "nel bosco", "park": "nei parchi", "wasser": "lungo l'acqua"},
    "flach": "in piano",
    "start_setzen": "Partenza qui", "ziel_setzen": "Meta qui",
    "ziel_p": "Sposta la mappa fino alla meta e tocca «Meta qui».",
    "planen": "Pianifica il percorso", "andere": "Altro percorso",
    "start_h": "Partenza da un indirizzo",
    "platz": "Via numero, località",
    "suchen": "Cerca",
    "adresse_p": "L'indirizzo viene inviato alla ricerca di indirizzi di swisstopo (geo.admin.ch) solo dopo «Cerca». I punti di partenza salvati restano nel tuo browser.",
    "merken": "Salva la partenza",
    "favoriten": "Punti di partenza salvati",
    "js": {
        "adresse_kurz": "Inserisci un indirizzo con via e località.",
        "adresse_sucht": "Ricerca dell'indirizzo in corso.",
        "adresse_keine": "Indirizzo non trovato. Controlla via, numero e località.",
        "adresse_waehlen": "Scegli l'indirizzo giusto.",
        "adresse_fehler": "La ricerca di indirizzi al momento non risponde. Riprova più tardi.",
        "start_von": "Partenza: {name}.",
        "punkt": "Punto {lat}, {lng}",
        "gemerkt": "Punto di partenza salvato. Resta in questo browser.",
        "nicht_gemerkt": "Il tuo browser non permette di salvare.",
        "entfernen": "Rimuovi {name}",
        "entfernt": "{name} rimosso.",
        "komma": ",", "rechnet": "Calcolo del percorso.", "fertig": "Percorso pianificato.",
        "fehler": "Non è stato possibile calcolare il percorso. Riprova più tardi.",
        "kein_netz": "Non ci sono sentieri vicino alla partenza.",
        "keine_route": "Nessun sentiero trovato tra partenza e meta.",
        "zu_weit": "Partenza e meta sono troppo lontane. Scegli un tragitto più corto.",
        "erst_karte": "Carica prima la mappa.", "ziel_fehlt": "Imposta prima una meta.",
        "start_ok": "Partenza impostata.", "ziel_ok": "Meta impostata.",
        "summe": "{km} km, {auf} metri di salita, circa {min} minuti.",
        "anteil": {"wald": "{p} % nel bosco", "wasser": "{p} % lungo l'acqua", "park": "{p} % nei parchi"},
        "strasse": "Una parte del percorso passa su strade importanti.",
        "hinweis": "Il percorso segue la rete di sentieri di swisstopo. I cartelli sul posto indicano se i sentieri sono aperti e se valgono guinzaglio, zone di quiete o divieti.",
    },
}
TEXTE["en"]["gp"] = {
    "h3": "Plan a dog walk",
    "p": "The route starts at the cross in the centre of the map or at the start you set.",
    "art": "Type", "rund": "Round walk", "ziel": "To a destination",
    "distanz": "Length of the round walk",
    "wunsch": "Preferably", "wuensche": {"wald": "through forest", "park": "through parks", "wasser": "by the water"},
    "flach": "flat",
    "start_setzen": "Set start here", "ziel_setzen": "Set destination here",
    "ziel_p": "Move the map to the destination and tap “Set destination here”.",
    "planen": "Plan route", "andere": "Another route",
    "start_h": "Start at an address",
    "platz": "Street number, town",
    "suchen": "Search",
    "adresse_p": "The address is sent to the swisstopo address search (geo.admin.ch) only after you press “Search”. Saved starting points stay in your browser.",
    "merken": "Save start",
    "favoriten": "Saved starting points",
    "js": {
        "adresse_kurz": "Enter an address with street and town.",
        "adresse_sucht": "Searching for the address.",
        "adresse_keine": "This address was not found. Check the street, number and town.",
        "adresse_waehlen": "Choose the right address.",
        "adresse_fehler": "The address search is not responding right now. Please try again later.",
        "start_von": "Start: {name}.",
        "punkt": "Point {lat}, {lng}",
        "gemerkt": "Starting point saved. It stays in this browser.",
        "nicht_gemerkt": "Your browser does not allow saving.",
        "entfernen": "Remove {name}",
        "entfernt": "{name} removed.",
        "komma": ".", "rechnet": "Calculating the route.", "fertig": "Route planned.",
        "fehler": "The route could not be calculated. Please try again later.",
        "kein_netz": "There are no paths near the start.",
        "keine_route": "No path found between start and destination.",
        "zu_weit": "Start and destination are too far apart. Choose a shorter distance.",
        "erst_karte": "Load the map first.", "ziel_fehlt": "Set a destination first.",
        "start_ok": "Start set.", "ziel_ok": "Destination set.",
        "summe": "{km} km, {auf} metres of ascent, about {min} minutes.",
        "anteil": {"wald": "{p} % in forest", "wasser": "{p} % by the water", "park": "{p} % in parks"},
        "strasse": "Part of the route uses larger roads.",
        "hinweis": "The route follows the path network of swisstopo. Signs on site show whether paths are open and whether leash rules, wildlife rest areas or bans apply.",
    },
}


# Adresssuche von geo.admin.ch (swisstopo, amtliches Gebäudeadressverzeichnis), erst nach dem Druck auf «Suchen»
GP_ADRESSSUCHE = "https://api3.geo.admin.ch/rest/services/api/SearchServer"


def gp_da():
    return (ROOT / "wegnetz" / "index.json").exists()


def gassiplan():
    """Block des Gassi-Planers unter der Karte. Versteckt, bis die Karte geladen ist (Ereignis gk-bereit)."""
    if not gp_da():
        return ""
    P = S["gp"]
    wunsch = "".join(f'<label><input type="checkbox" data-gp-wunsch value="{w}">{e(t)}</label>'
                     for w, t in P["wuensche"].items())
    return f"""<div class="gp" data-gp data-netz="{GP_NETZ}" data-adresssuche="{GP_ADRESSSUCHE}" data-texte="{e(json.dumps(P["js"], ensure_ascii=False))}" hidden>
<h3>{e(P["h3"])}</h3>
<p class="gp-p">{e(P["p"])}</p>
<fieldset class="karte-wahl gk-ebenen"><legend class="gk-legende-t">{e(P["art"])}</legend>
<label><input type="radio" name="gp-art" value="rund" checked>{e(P["rund"])}</label>
<label><input type="radio" name="gp-art" value="ziel">{e(P["ziel"])}</label>
</fieldset>
<div class="gp-zeile" data-gp-rund><label for="gp-distanz">{e(P["distanz"])}: <strong data-gp-distanz-wert>4 km</strong></label>
<input id="gp-distanz" type="range" min="1" max="15" step="0.5" value="4"></div>
<fieldset class="karte-wahl gk-ebenen"><legend class="gk-legende-t">{e(P["wunsch"])}</legend>{wunsch}
<label><input type="checkbox" id="gp-flach">{e(P["flach"])}</label></fieldset>
<form class="gp-adresse" data-gp-adresse-form><label for="gp-adresse">{e(P["start_h"])}</label>
<div class="gp-such"><input id="gp-adresse" type="text" autocomplete="street-address" spellcheck="false" maxlength="120" placeholder="{e(P["platz"])}">
<button type="submit" class="dest">{e(P["suchen"])}</button></div>
<p class="gp-klein">{e(P["adresse_p"])}</p>
<ul class="gp-liste" data-gp-adressen></ul></form>
<div class="gp-fav" data-gp-favoriten hidden><p class="gp-fav-t">{e(P["favoriten"])}</p><ul class="gp-liste" data-gp-fav-liste></ul></div>
<div class="gp-knoepfe">
<button type="button" class="dest" data-gp-start-setzen aria-pressed="false">{e(P["start_setzen"])}</button>
<button type="button" class="dest" data-gp-merken hidden>{e(P["merken"])}</button>
<div class="gp-ziel" data-gp-ziel hidden><button type="button" class="dest" data-gp-ziel-setzen aria-pressed="false">{e(P["ziel_setzen"])}</button><p>{e(P["ziel_p"])}</p></div>
</div>
<div class="gp-knoepfe">
<button type="button" class="dest gp-los" data-gp-planen>{e(P["planen"])}</button>
<button type="button" class="dest" data-gp-andere hidden>{e(P["andere"])}</button>
</div>
<p class="karte-status" data-gp-status role="status"></p>
<div class="gp-ergebnis" data-gp-ergebnis aria-live="polite" hidden></div>
</div>
"""


def seite_gassikarte(Q):
    """Gassi-Karte der ganzen Schweiz. Bis zum Klick nichts Fremdes, danach Kartenbilder und Ebenen von geo.admin.ch."""
    G = S["gk"]
    benutzt = []
    start = PRAEFIX[LANG] + "/"
    pfad = gk_pfad()
    bund, bund_q = gk_bund()
    zh = next((g for g in W[LANG]["g"] if karten_geo(g)), None)
    zuerich = f'<a class="text-link" href="{karte_pfad(LANG, zh)}">{e(G["zuerich"])}</a>' if zh else e(G["zuerich"])
    geo_zh = karten_geo(zh) if zh else None
    ebenen = "".join(
        f'<label><input type="checkbox" data-gk-ebene="{key}" checked>'
        f'<span class="gk-muster {key}" aria-hidden="true"></span>{e(G["ebene"][key])}</label>'
        for key in [x[0] for x in GK_EBENEN] + (["zonen"] if geo_zh else []))
    gruende = "".join(
        f'<label><input type="radio" name="gk-grund" value="{key}" data-gk-grund{" checked" if i == 0 else ""}>'
        f'<span class="gk-muster grund-{key}" aria-hidden="true"></span>{e(G["grund_namen"][key])}</label>'
        for i, key in enumerate(GK_GRUND))
    konfig = {"grund": GK_GRUND, "ebenen": [{"k": k, "u": [W_.format(lid, ext) for lid in lids], "o": o}
                                            for k, lids, ext, o, _ in GK_EBENEN]}
    if geo_zh:  # Hundezonen als Flächen: dieselbe Datei wie die Karte der Hundezonen, geladen erst in ihrer Nähe
        konfig["zonen"] = [{"u": f'/{zh["kanton"]}/{zh["id"]}/karte/zonen.json', "b": gk_umriss(geo_zh["zonen"]),
                            "k": karte_pfad(LANG, zh), "t": S["gk"]["js"]["zu_zonen"].format(in_ort=zh["in_ort"]),
                            "a": {str(z): a for z, a in ZONEN_ART.items()}}]
    eq = {k: q for k, *_, q in GK_EBENEN}
    lesen = []
    for key, text in G["lesen"]:
        if key == "zonen" and not geo_zh:
            continue
        satz = e(text.format(bund=bund, stand=geo_zh["stand"] if geo_zh else ""))
        if key == "jagd" and bund_q:
            satz += qlinks(bund_q, Q, benutzt)
        if eq.get(key):
            satz += qlinks(eq[key], Q, benutzt)
        if key == "zonen":  # Link auf die Karte der Hundezonen, Quelle ist der Datensatz der Stadt
            satz += (f'<br><a class="text-link" href="{karte_pfad(LANG, zh)}">{e(G["zuerich"][:1].upper() + G["zuerich"][1:])}</a>'
                     + qlinks([geo_zh["quelle"]], Q, benutzt))
        if key == "wrz":  # nicht auf der Karte: Link auf die Karte des Bundes, Quelle ist die Legende des BAFU
            satz += (f'<br><a class="text-link" href="{GK_WRZ_KARTE}{"en" if LANG == "en" else LANG}" '
                     f'target="_blank" rel="noopener">{e(G["wrz_link"])}</a>' + qlinks(["ch_bafu_wrz"], Q, benutzt))
        muster = "" if key == "wrz" else f'<span class="gk-muster {key}" aria-hidden="true"></span>'
        lesen.append(f'<li{" class=\"ohne\"" if key == "wrz" else ""}>{muster}{satz}</li>')
    grenzen = "".join(f"<li>{text.format(zuerich=zuerich) if '{zuerich}' in text else e(text)}</li>"
                      for text in G["grenzen"])
    js = dict(G["js"])
    js["zone"] = S["karte"]["js"]["zone"]
    js["ohne_name"] = S["karte"]["liste"]["ohne_name"]
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{e(G["h1"])}</h1>
<p class="lede">{e(G["lede"])}</p>
{hinweis_seite()}
</section>
<section class="sec karte gk" data-gk data-stand="start" data-daten="{pfad}daten.json" data-konfig="{e(json.dumps(konfig))}" data-sprache="{LANG}"{gk_grenze()} data-texte="{e(json.dumps(js, ensure_ascii=False))}">
<h2 class="sr">{e(G["karte_h2"])}</h2>
<p class="gk-hinweis">{e(G["hinweis"])}</p>
<p class="sr" data-gk-ansage aria-live="polite"></p>
<div class="gk-suche" data-gk-suche hidden>
<label for="gk-ort">{e(G["suche_label"])}</label>
<input id="gk-ort" type="search" autocomplete="off" spellcheck="false" placeholder="{e(G["suche_beispiel"])}" aria-controls="gk-treffer">
<ul class="gk-treffer" id="gk-treffer" role="list"></ul>
</div>
<div class="gk-haupt">
<div class="gk-links">
<div class="karte-feld" data-karte-feld>
<div class="karte-start" data-karte-start>
<p>{e(G["einwilligung"])}</p>
<div class="gk-knoepfe">
<button type="button" class="dest" data-gk-laden hidden><span class="dest-name">{e(G["laden"])}</span></button>
<button type="button" class="dest gk-zwei" data-gk-laden-ort hidden><span class="dest-name">{e(G["laden_ort"])}</span></button>
</div>
<noscript><p>{e(G["ohne_js"])}</p></noscript>
</div>
<div class="gk-kreuz" aria-hidden="true" hidden></div>
</div>
<p class="karte-status" data-karte-status role="status"></p>
<div class="karte-ort" hidden><button type="button" class="dest" data-gk-ort aria-pressed="false">{e(js["standort"])}</button><p>{e(G["standort_hinweis"])}</p></div>
<fieldset class="karte-wahl gk-ebenen" data-gk-gruende hidden><legend class="gk-legende-t">{e(G["grund"])}</legend>{gruende}</fieldset>
<fieldset class="karte-wahl gk-ebenen" data-gk-ebenen hidden><legend class="gk-legende-t">{e(G["ebenen"])}</legend>{ebenen}</fieldset>
{gassiplan()}</div>
<div class="gk-panel" data-gk-panel hidden></div>
</div>
<p class="src">{e(G["nachweis"])}</p>
</section>
<section class="sec">
<div class="sec-head"><h2>{e(G["h2_lesen"])}</h2></div>
<div class="split">
<div class="list-card legende gk-legende"><ul>{"".join(lesen)}</ul></div>
<div class="list-card"><h3>{e(G["h3_grenzen"])}</h3><ul>{grenzen}</ul></div>
</div>
</section>
<section class="sec">
<p><a class="text-link" href="{start}">{S["link_suche"]}</a></p>
</section>"""
    stand = min(k["geprueft"] for k in W[LANG]["k"])
    return seite(pfad, G["titel"], G["beschr"], inhalt, [(S["start"], start), (G["pfad"], pfad)], stand, benutzt, Q,
                 alt={l: gk_pfad(l) for l in SPRACHEN if gk_da(l)},
                 skripte='<script src="/assets/gassikarte.js" defer></script>\n'
                 + ('<script src="/assets/gassiplan.js" defer></script>\n' if gp_da() else ''))


def seite_karte(g, k, geo, Q):
    """Karte der Hundezonen einer Gemeinde. Bis zum Klick auf «Karte laden» ruft die Seite nichts Fremdes ab:
    Das Kartenprogramm liegt unter /assets/karte/, die Kartenbilder kommen danach von swisstopo."""
    K = S["karte"]
    benutzt = []
    start = PRAEFIX[LANG] + "/"
    zonen = geo["zonen"]
    je = {art: sum(1 for z in zonen if ZONEN_ART[z["z"]] == art) for art in ("frei", "leine", "verbot")}
    f = {"in_ort": g["in_ort"], "n": len(zonen), "stand": geo["stand"], "im": k["im"], "des": k["des"]}
    wahl = "".join(
        f'<label><input type="checkbox" data-karte-art="{art}" checked>'
        f'<span class="muster {art}" aria-hidden="true"></span>{e(K["anzahl"][art].format(n=je[art]))}</label>'
        for art in ("frei", "leine", "verbot"))
    frei = "".join(
        f'<button type="button" class="dest" data-karte-zeige="{i}"><span class="dest-name">{e(z["n"])}</span></button>'
        for i, z in enumerate(zonen) if ZONEN_ART[z["z"]] == "frei")
    farben = "".join(f'<li><span class="muster {art}" aria-hidden="true"></span>{e(text)}</li>'
                     for art, text in K["farben"])
    grenzen = "".join(f"<li>{e(text.format(**f))}</li>" for text in K["grenzen"])
    seite_g = g_pfad(LANG, g)
    daten = f'/{g["kanton"]}/{g["id"]}/karte/zonen.json'
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{e(K["h1"].format(**f))}</h1>
<p class="lede">{e(K["lede"].format(**f))}</p>
{hinweis_seite()}
</section>
<section class="sec karte" data-karte data-stand="start" data-daten="{daten}" data-texte="{e(json.dumps(K["js"], ensure_ascii=False))}">
<div class="sec-head"><h2>{e(K["h2"])}</h2></div>
<fieldset class="karte-wahl"><legend class="sr">{e(K["wahl"])}</legend>{wahl}</fieldset>
<div class="karte-feld" data-karte-feld>
<div class="karte-start" data-karte-start>
<p>{e(K["einwilligung"])}</p>
<button type="button" class="dest" data-karte-laden hidden><span class="dest-name">{e(K["laden"])}</span></button>
<noscript><p>{e(K["ohne_js"].format(seite=S["gm_h1"].format(**f)))}</p></noscript>
</div>
<div class="karte-info" data-karte-info aria-live="polite" hidden></div>
</div>
<p class="karte-status" data-karte-status role="status"></p>
<div class="karte-ort" hidden><button type="button" class="dest" data-karte-ort aria-pressed="false">{e(K["js"]["standort"])}</button><p>{e(K["standort_hinweis"])}</p></div>
<p class="src">{e(K["nachweis"].format(**f))}</p>
{qlinks([geo["quelle"]], Q, benutzt)}
</section>
{zonenliste(zonen, je, f, Q, benutzt, geo["quelle"])}
<section class="sec">
<div class="sec-head"><h2>{e(K["h2_frei"].format(**f))}</h2><p>{e(K["frei_p"])}</p></div>
<div class="plates liste">{frei}</div>
</section>
<section class="sec">
<div class="sec-head"><h2>{e(K["h2_lesen"])}</h2></div>
<div class="split">
<div class="list-card legende"><h3>{e(K["h3_farben"])}</h3><ul>{farben}</ul></div>
<div class="list-card"><h3>{e(K["h3_grenzen"])}</h3><ul>{grenzen}</ul></div>
</div>
</section>
<section class="sec">
<div class="sec-head"><h2>{e(S["gm_weiter_h2"])}</h2></div>
<p><a class="text-link" href="{seite_g}">{e(K["zurueck"].format(**f))}</a></p>
<p><a class="text-link" href="{k_pfad(LANG, k["id"])}">{e(S["gm_kanton"].format(**f))}</a></p>
<p><a class="text-link" href="{start}">{S["link_suche"]}</a></p>
</section>"""
    pfad = karte_pfad(LANG, g)
    return seite(pfad, K["titel"].format(**f), K["beschr"].format(**f), inhalt,
                 [(S["start"], start), (k["name"], k_pfad(LANG, k["id"])), (g["name"], seite_g), (K["pfad"], pfad)],
                 geo["abgerufen"], benutzt, Q, alt={l: p + "karte/" for l, p in g_sprachen(g["bfs"]).items()},
                 skripte='<script src="/assets/karte.js" defer></script>\n<script src="/assets/zonenliste.js" defer></script>\n')


def zonenliste(zonen, je, f, Q, benutzt, quelle):
    """Alle Flächen der Geodatei als Liste unter der Karte (seit 16. Dezember 2026). Ohne Skript nach Art gruppiert
    (Freilauf, Leinenpflicht, Hundeverbot) in zugeklappten details, mit Skript (assets/zonenliste.js) Suchfeld, Wahl
    der Art und Statuszeile. Braucht weder das Kartenprogramm noch zonen.json. Namen und Bemerkungen sind amtlicher
    Wortlaut der Stadt auf Deutsch und bleiben unübersetzt. Knapp ausgezeichnet: Die Seite bleibt unter 200 kB."""
    K, L = S["karte"], S["karte"]["liste"]
    deutsch = "" if LANG == "de" else f' lang="{HTMLLANG["de"]}"'
    marke_lang = "" if LANG == "de" else f' lang="{HTMLLANG[LANG]}"'
    gruppen = []
    for art in ("frei", "leine", "verbot"):
        zeilen = []
        for i, z in enumerate(zonen):
            if ZONEN_ART[z["z"]] != art:
                continue
            muster = art + (" zeit" if z["z"] in (8, 9, 12) else "")
            name = e(z.get("n") or "")
            name = f'<b>{name}</b>' if name else f'<b class="zl-ohne"{marke_lang}>{e(L["ohne_name"])}</b>'
            bem = f'<i>{e(z["b"])}</i>' if z.get("b") else ""
            zeilen.append(f'<li data-i="{i}"{deutsch}>{name}<span class="zl-m"{marke_lang}><span class="muster {muster}">'
                          f'</span>{e(L["marke"][str(z["z"])])}</span>{bem}</li>')
        gruppen.append(f'<details class="zl-gruppe" data-zl-gruppe="{art}"><summary><span class="muster {art}" aria-hidden="true">'
                       f'</span><span data-zl-zahl data-teil="{e(L["teil"][art].replace("{m}", str(je[art])))}">{e(K["anzahl"][art].format(n=je[art]))}</span></summary><ul class="zl-liste">{"".join(zeilen)}</ul></details>')
    knoepfe = "".join(f'<button type="button" class="q-k zl-k" data-zl-art="{art}" aria-pressed="false">'
                      f'<span class="muster {art}" aria-hidden="true"></span>{e(L["arten"][art])}</button>'
                      for art in ("frei", "leine", "verbot"))
    texte = {k: L[k] for k in ("s_alle", "s_teil", "s_eins", "s_keine", "zeigen")}
    deutsch_p = f'<p>{e(L["deutsch"])}</p>' if L.get("deutsch") else ""
    return f"""<section class="sec zl" id="flaechen">
<div class="sec-head"><h2>{e(L["h2"].format(**f))}</h2><p>{e(L["p"].format(**f))}</p>{deutsch_p}</div>
<p class="src">{e(L["nachweis"].format(**f))}</p>
{qlinks([quelle], Q, benutzt)}
<div class="q-wahl search zl-wahl" data-zonenliste data-texte="{e(json.dumps(texte, ensure_ascii=False))}" hidden>
<label for="zonensuche">{e(L["label"])}</label>
<input id="zonensuche" type="search" autocomplete="off" enterkeyhint="search" placeholder="{e(L["beispiel"])}" aria-describedby="zl-status">
<div class="q-gruppe-wahl" role="group" aria-label="{e(L["wahl"])}"><button type="button" class="q-k q-alle" data-zl-art="" aria-pressed="true">{e(L["alle"])}</button>{knoepfe}</div>
<p class="search-status" id="zl-status" role="status"></p>
</div>
<div class="zl-gruppen" data-zl-liste>{"".join(gruppen)}</div>
</section>"""


# ------------------------------------------------------- Rasse nachschlagen (/thema/rassen/)
# Seit dem 16. Dezember 2026. Die Suche bringt keine neue Angabe auf die Seite: Sie zeigt nur, was in den Karten
# «Rassen» der Kantone schon steht, wörtlich, und sagt nie «erlaubt» oder «nicht betroffen». Durchsucht werden nur
# Kantone, deren Karte «Rassen» den Ton must hat (Liste mit Bewilligung oder Verbot), dort 'text' (Satz für Satz) und
# 'mehr.punkte'. Siehe «Rasse nachschlagen» in handbuch/generator.md.
RS_SKRIPT = '<script src="/assets/rassen.js" defer></script>\n'
# Gleichbedeutende Namen: je Gruppe Schreibweisen derselben Rasse über alle Sprachen, wie sie in den Daten oder im
# Sprachgebrauch vorkommen. Ist die ganze Eingabe eine davon, sucht die Suche auch nach den anderen. Die Tabelle
# erweitert nur die Eingabe, sie ändert keinen Eintrag. Keine verwandten Rassen in eine Gruppe (American Bully ist
# kein Pitbull), keine Namen, die je nach Sprache verschiedene Rassen meinen («Alano»: Deutsche Dogge im Tessin,
# Alano Español im Merkblatt des Thurgaus).
RASSEN_NAMEN = [
    ["Amstaff", "Am'staff", "American Staffordshire Terrier", "American Staffordshire"],
    ["Pitbull", "Pit Bull", "American Pit Bull Terrier", "American Pitbull Terrier", "American Pitbull", "American Pit Bull",
     "Pit Bull Terrier", "Pitbull Terrier"],
    ["Staffie", "Staffy", "Staffordshire Bull Terrier", "Staffordshire Bullterrier"],
    ["Miniatur Bullterrier", "Miniature Bullterrier", "Miniature Bull Terrier", "Bull Terrier Miniature", "Miniatur Bull Terrier"],
    ["Dogo Argentino", "Argentinische Dogge", "Dogue argentin"],
    ["Dobermann", "Doberman"],
    ["Mastino Napoletano", "Neapolitanischer Mastiff", "Mâtin napolitain", "Neapolitan Mastiff"],
    ["Mastín Español", "Spanischer Mastiff", "Mâtin espagnol", "Spanish Mastiff", "Mastino spagnolo"],
    ["Presa Canario", "Dogo Canario"],
    ["Tosa", "Tosa Inu"],
    ["Boerboel", "Boerbull"],
    ["Thai Ridgeback", "Thaï Ridgeback Dog", "Thai Ridgeback Dog"],
    ["Dogue de Bordeaux", "Bordeauxdogge", "Bordeaux Dogge"],
    ["Deutsche Dogge", "Dogue allemand", "Great Dane"],
    ["American Bulldog", "Bulldog americano", "Bouledogue américain"],
    ["Tibet Dogge", "Tibetdogge", "Tibet Mastiff", "Mastino del Tibet", "Tibetan Mastiff", "Dogue du Tibet"],
    ["Deutscher Schäferhund", "Berger allemand", "Pastore tedesco", "German Shepherd"],
    ["Belgischer Schäferhund", "Berger belge", "Pastore belga", "Pastori belga", "Belgian Shepherd", "Belgian Shepherds",
     "Malinois", "Groenendael", "Tervueren", "Laekenois"],
    ["Holländischer Schäferhund", "Hollandse Herder", "Pastore olandese", "Dutch Shepherd", "Berger hollandais"],
    ["Kaukasischer Owtscharka", "Kaukasischer Schäferhund", "Cane pastore del Caucaso", "Caucasian Shepherd Dog",
     "Caucasian Shepherd", "Berger du Caucase"],
    ["Zentralasiatischer Owtscharka", "Zentralasiatischer Schäferhund", "Cane pastore dell'Asia centrale",
     "Central Asian Shepherd Dog", "Berger d'Asie centrale"],
    ["Sarplaninac", "Jugoslawischer Hirtenhund", "Cane pastore della Ciarplanina", "Yugoslavian Shepherd Dog",
     "Berger de Yougoslavie"],
    # Kangal: Die FCI führt den Anatolischen Hirtenhund (Standard Nr. 331) seit 2018 als Kangal-Hirtenhund. Wer «Kangal»
    # eintippt, sieht darum den Eintrag der Tessiner Liste, wörtlich wie sie ihn schreibt.
    ["Anatolischer Hirtenhund", "Cane pastore dell'Anatolia", "Anatolian Shepherd Dog", "Berger d'Anatolie", "Kangal",
     "Kangal Hirtenhund", "Kangal Shepherd Dog", "Chien de berger Kangal", "Cane da pastore Kangal"],
    ["Südrussischer Owtscharka", "Südrussischer Schäferhund", "Pastore della Russia meridionale",
     "South Russian Shepherd Dog", "Berger de Russie méridionale"],
    ["Tatra Schäferhund", "Pastore dei Tatra", "Tatra Shepherd Dog", "Berger des Tatras"],
    ["Tschechoslowakischer Wolfhund", "Cane lupo cecoslovacco", "Czechoslovakian Wolfdog", "Chien-loup tchécoslovaque"],
    ["Saarloos Wolfhond", "Saarlooswolfhond", "Saarloos Wolfhund", "Cane lupo di Saarloos", "Saarloos Wolfdog",
     "Chien-loup de Saarloos"],
    ["Beauceron", "Pastore della Beauce", "Berger de Beauce"],
]
# Beispiele unter dem leeren Feld. Jedes muss in dieser Sprache auf einer Liste stehen (rassensuche_pruefe()).
RS_BEISPIELE = {"de": ["Rottweiler", "Pitbull", "Dobermann"], "fr": ["Rottweiler", "Pitbull", "Dobermann"],
                "it": ["Rottweiler", "Pitbull", "Dobermann"], "en": ["Rottweiler", "Pit Bull", "Dobermann"]}
# Wörter, nach deren Punkt kein Satz endet. Dazu Zahlen («1. Januar», «CHF 10 000.»), einzelne Buchstaben («z. B.»)
# und Wörter mit Punkt darin. Im Zweifel bleiben zwei Sätze zusammen: Gezeigt wird dann mehr, nie weniger.
RS_ABK = {"bzw", "ca", "vgl", "art", "abs", "nr", "st", "lit", "ziff", "inkl", "evtl", "usw", "etc", "resp", "al", "cf",
          "sog", "dr", "prof", "mme", "mm", "no", "ev", "ecc", "fig", "approx", "min", "max", "chf", "rp", "sig"}

TEXTE["de"]["rassensuche"] = {
    "h2": "Rasse nachschlagen",
    "label": "Name der Rasse",
    "hinweis": "Die Suche vergleicht deinen Suchbegriff mit den Listen und Texten der Kantone. Sie beurteilt keinen Hund: "
               "Ob ein Hund als Mischling oder wegen seines Typs unter eine Regel fällt, steht auf der Seite des Kantons.",
    "beispiel": "Zum Beispiel: {b}",
    "ohne_js": "Die Suche braucht JavaScript. Die Angaben aller Kantone stehen darunter.",
    "ohne_js_link": "Zu den Kantonen",
    "s_kurz": "Gib mindestens drei Buchstaben ein.",
    "s_eins": "1 Kanton mit einem passenden Eintrag",
    "s_viele": "{n} Kantone mit einem passenden Eintrag",
    "s_keine": "Kein Eintrag mit «{q}» in den durchsuchten Listen und Texten.",
    "ohne_p": "In der Liste und im Text dieser Kantone steht kein Eintrag mit diesem Namen:",
    "ohne_hinweis": "Mehrere Kantone erfassen auch Mischlinge, Kreuzungen und Rassetypen. "
                    "Massgebend sind die Angaben auf der Seite des Kantons und ihre Quellen.",
    "frei_p": "Diese Kantone durchsucht die Suche nicht. Ihre Angaben zu Rassen auf einen Blick:",
}
TEXTE["fr"]["rassensuche"] = {
    "h2": "Rechercher une race",
    "label": "Nom de la race",
    "hinweis": "La recherche compare votre saisie avec les listes et les textes des cantons. Elle n'évalue aucun chien : "
               "la page du canton indique si un chien croisé ou d'un certain type est visé par une règle.",
    "beispiel": "Par exemple : {b}",
    "ohne_js": "La recherche nécessite JavaScript. Les indications de tous les cantons figurent plus bas.",
    "ohne_js_link": "Vers les cantons",
    "s_kurz": "Saisissez au moins trois lettres.",
    "s_eins": "1 canton avec une entrée correspondante",
    "s_viele": "{n} cantons avec une entrée correspondante",
    "s_keine": "Aucune entrée « {q} » dans les listes et les textes consultés.",
    "ohne_p": "La liste et le texte de ces cantons ne contiennent aucune entrée portant ce nom :",
    "ohne_hinweis": "Plusieurs cantons visent aussi les chiens croisés, les croisements et les types de races. "
                    "Les indications de la page du canton et leurs sources font foi.",
    "frei_p": "La recherche ne consulte pas ces cantons. Leurs indications sur les races en bref :",
}
TEXTE["it"]["rassensuche"] = {
    "h2": "Cerca una razza",
    "label": "Nome della razza",
    "hinweis": "La ricerca confronta il termine che inserisci con gli elenchi e i testi dei Cantoni. Non valuta nessun cane: "
               "se un cane meticcio o di un certo tipo rientra in una regola lo indica la pagina del Cantone.",
    "beispiel": "Per esempio: {b}",
    "ohne_js": "La ricerca richiede JavaScript. Le indicazioni di tutti i Cantoni si trovano più in basso.",
    "ohne_js_link": "Ai Cantoni",
    "s_kurz": "Inserisci almeno tre lettere.",
    "s_eins": "1 Cantone con una voce corrispondente",
    "s_viele": "{n} Cantoni con una voce corrispondente",
    "s_keine": "Nessuna voce «{q}» negli elenchi e nei testi consultati.",
    "ohne_p": "Nell'elenco e nel testo di questi Cantoni non c'è nessuna voce con questo nome:",
    "ohne_hinweis": "Diversi Cantoni comprendono anche meticci, incroci e tipi di razza. "
                    "Fanno stato le indicazioni sulla pagina del Cantone e le loro fonti.",
    "frei_p": "La ricerca non consulta questi Cantoni. Le loro indicazioni sulle razze in breve:",
}
TEXTE["en"]["rassensuche"] = {
    "h2": "Look up a breed",
    "label": "Breed name",
    "hinweis": "The search compares what you type with the cantons' lists and texts. It does not assess any dog: "
               "whether a dog falls under a rule as a crossbreed or because of its type is stated on the canton's page.",
    "beispiel": "For example: {b}",
    "ohne_js": "The search needs JavaScript. The information for every canton is further down.",
    "ohne_js_link": "Go to the cantons",
    "s_kurz": "Type at least three letters.",
    "s_eins": "1 canton with a matching entry",
    "s_viele": "{n} cantons with a matching entry",
    "s_keine": "No entry “{q}” in the lists and texts searched.",
    "ohne_p": "The lists and texts of these cantons have no entry with this name:",
    "ohne_hinweis": "Several cantons also cover crossbreeds and breed types. "
                    "What counts is the information on the canton's page and its sources.",
    "frei_p": "The search does not cover these cantons. What they say about breeds, at a glance:",
}


def rs_norm(text):
    """Wie such_norm() und norm() in assets/rassen.js: klein, ohne Akzente, «ß» als «ss», Satzzeichen als Leerzeichen."""
    return such_norm(text.replace("ß", "ss"))


def rs_saetze(text):
    """Text einer Karte in Sätze geteilt, ohne ein Zeichen zu ändern. Getrennt wird nur nach «.», «!» oder «?» mit
    Leerzeichen und Grossbuchstaben danach, nie nach einer Zahl, einem einzelnen Buchstaben oder einer Abkürzung."""
    teile, start = [], 0
    for m in re.finditer(r"[.!?](?=\s+[A-ZÄÖÜÀ-ÝŒ«“\"(])", text):
        vor = re.search(r"(\S+)$", text[start:m.start()])
        wort = (vor.group(1) if vor else "").lstrip("(«“\"")
        if re.fullmatch(r"[\d'’.,]+", wort) or "." in wort or len(wort) <= 1 or wort.lower() in RS_ABK:
            continue
        teile.append(text[start:m.end()].strip())
        start = m.end()
    if text[start:].strip():
        teile.append(text[start:].strip())
    return teile if " ".join(teile) == " ".join(text.split()) else [text]


def rs_namen():
    """RASSEN_NAMEN normiert, wie sie das Skript bekommt."""
    return [[rs_norm(n) for n in g] for g in RASSEN_NAMEN]


def rs_passt(eingabe, eintrag, satz=False):
    """Wie passt() in assets/rassen.js: Jedes Wort der Eingabe ist Anfang eines Worts im Eintrag, oder die Eingabe
    ohne Leerzeichen steht im Eintrag ohne Leerzeichen. In einem Satz des Texts müssen die Wörter direkt
    hintereinander stehen: Sonst fände «Cane Corso» im Tessin den Satz «… del cane. … un corso riconosciuto».
    Gleichbedeutende Namen aus RASSEN_NAMEN zählen mit."""
    q = rs_norm(eingabe)
    if len(q.replace(" ", "")) < 3:
        return False
    varianten = [q]
    for g in rs_namen():
        if q.replace(" ", "") in (v.replace(" ", "") for v in g):
            varianten += [v for v in g if v not in varianten]
    e_norm = rs_norm(eintrag)
    ew = e_norm.split()

    def woerter(v):
        w = v.split()
        if satz:
            return any(all(ew[i + j].startswith(x) for j, x in enumerate(w)) for i in range(len(ew) - len(w) + 1))
        return all(any(y.startswith(x) for y in ew) for x in w)
    return any(woerter(v) or v.replace(" ", "") in e_norm.replace(" ", "") for v in varianten)


def rs_eintraege(k):
    """Was die Suche in einem Kanton durchsucht, je (Text, ist ein Satz): zuerst die Punkte der Liste, dann die Sätze
    des Texts."""
    c = k["karten"][4]
    return ([(p, False) for p in c["mehr"]["punkte"]] if c.get("mehr") else []) + [(s, True) for s in rs_saetze(c["text"])]


def rassensuche_pruefe(welt):
    """Fehler in RASSEN_NAMEN und RS_BEISPIELE: keine Schreibweise in zwei Gruppen, jedes Beispiel steht in seiner
    Sprache auf mindestens einer Liste."""
    fehler, gesehen = [], {}
    for g in rs_namen():
        for v in g:
            schluessel = v.replace(" ", "")
            if schluessel in gesehen and gesehen[schluessel] is not g:
                fehler.append(f"build.py, RASSEN_NAMEN: «{v}» steht in zwei Gruppen")
            gesehen[schluessel] = g
    for lang in SPRACHEN:
        liste = [k for k in welt[lang]["k"] if k["karten"][4]["ton"] == "must"]
        for b in RS_BEISPIELE[lang]:
            if liste and not any(rs_passt(b, x, s) for k in liste for x, s in rs_eintraege(k)):
                fehler.append(f"build.py, RS_BEISPIELE: «{b}» steht auf keiner Liste der Sprache {lang}")
    return fehler


def rassensuche(kantone):
    """Abschnitt «Rasse nachschlagen» der Themenseite rassen. Alles steht als Text in der Seite, versteckt:
    je Kanton mit Liste die Punkte und Sätze, je Kanton ohne Liste die Zeile mit Marke und Wert. assets/rassen.js
    blendet ein, was zur Eingabe passt, und setzt nur die Statuszeile mit textContent. Ohne Skript: ein Satz mit Link."""
    R = S["rassensuche"]
    liste = [k for k in kantone if k["karten"][4]["ton"] == "must"]
    frei = [k for k in kantone if k["karten"][4]["ton"] != "must"]

    def kopf(k, name="blick-k", wert="blick-t"):
        c = k["karten"][4]
        return (f'<a class="{name}" href="{k_pfad(LANG, k["id"])}#rassen">{e(KANTONSNAMEN[LANG][k["id"]])}</a>'
                f'<span class="chip {e(c["ton"])}">{e(c["marke"])}</span><span class="{wert}">{e(c["wert"])}</span>')

    def eintraege(k):
        return "".join(f'<li data-rs-e{" data-rs-satz" if s else ""} hidden>{e(x)}</li>' for x, s in rs_eintraege(k))

    treffer = "".join(
        f'<li class="rs-kt" data-rs-kt="{k["id"]}" hidden><h3 class="rs-kopf">{kopf(k, "rs-name", "rs-wert")}</h3>'
        f'<ul class="rs-e">{eintraege(k)}</ul></li>' for k in liste)
    ohne = "".join(f'<li class="blick-z" data-rs-ohne="{k["id"]}">{kopf(k)}</li>' for k in liste)
    frei_z = "".join(f'<li class="blick-z">{kopf(k)}</li>' for k in frei)
    frei_block = (f'<div class="rs-block"><p class="rs-p" id="rs-frei-p">{e(R["frei_p"])}</p>'
                  f'<ul class="blick mit-marke" role="list" aria-labelledby="rs-frei-p" data-blick>{frei_z}</ul></div>'
                  if frei else "")
    texte = {key: R[key] for key in ("s_kurz", "s_eins", "s_viele", "s_keine")}
    namen = json.dumps(rs_namen(), ensure_ascii=False, separators=(",", ":"))
    return f"""<section class="sec rs" id="nachschlagen" aria-labelledby="rs-h">
<div class="sec-head"><h2 id="rs-h">{e(R["h2"])}</h2></div>
<noscript><p class="rs-p">{e(R["ohne_js"])} <a class="text-link" href="#kantone">{e(R["ohne_js_link"])}</a></p></noscript>
<div class="search rs-wahl" data-rassensuche data-texte="{e(json.dumps(texte, ensure_ascii=False))}" data-namen="{e(namen)}" hidden>
<label for="rassensuche">{e(R["label"])}</label>
<input id="rassensuche" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search" aria-describedby="rs-hinweis rs-status">
<p class="rs-p" id="rs-hinweis">{e(R["hinweis"])}</p>
<p class="rs-p" data-rs-beispiel>{e(R["beispiel"].format(b=", ".join(RS_BEISPIELE[LANG])))}</p>
<p class="search-status" id="rs-status" role="status" aria-live="polite"></p>
</div>
<div class="rs-ergebnis" data-rs-ergebnis hidden>
<ul class="rs-treffer" role="list" aria-labelledby="rs-status" data-rs-treffer>{treffer}</ul>
<div class="rs-block" data-rs-ohne-block><p class="rs-p" id="rs-ohne-p">{e(R["ohne_p"])}</p>
<ul class="blick mit-marke" role="list" aria-labelledby="rs-ohne-p" data-blick>{ohne}</ul>
<p class="rs-p">{e(R["ohne_hinweis"])}</p></div>
{frei_block}
</div>
</section>
"""


# Titel der Karte zur Hundesteuer in den Originalfassungen der Gemeinden (so, wie sie in data/ vorkommen). Die erste Karte
# mit einem dieser Titel gilt. «Anmeldung und Steuer» (Zürich) und «Halbe Abgabe» (Volketswil) gehören nicht dazu.
STEUER_TITEL = ("Hundetaxe", "Hundesteuer", "Hundeabgabe", "Impôt sur les chiens", "Imposta sui cani")


def steuerkarte(g):
    """Karte zur Hundesteuer einer Gemeinde in ihrer Sprache oder None. Die Stelle bestimmt die Originalfassung, die
    Übersetzungen übernehmen sie (die Titel der Übersetzungen sind frei gewählt)."""
    o = g.get("_original") if "uebersetzt_aus" in g else g
    if not o:
        return None
    for pos, c in enumerate(o["karten"]):
        if c["titel"] in STEUER_TITEL:
            return g["karten"][pos] if pos < len(g["karten"]) else None
    return None


def abschnitt_gemeinden_steuer():
    """Themenseite Hundesteuer: unter der Kantonsliste je Kanton ein Block zum Aufklappen mit den Gemeinden dieser
    Sprache, die eine Karte zur Hundesteuer haben. Je Gemeinde ein Link auf ihre Seite und das Feld 'wert' der Karte,
    wörtlich. Kein Rang und keine Sortierung nach Betrag: Manche Beträge enthalten den Anteil des Kantons, andere nicht."""
    tt = S["themen"]["hundesteuer"]
    bloecke = []
    for k in W[LANG]["k"]:
        zeilen = sorted(((g, steuerkarte(g)) for g in W[LANG]["g"] if g["kanton"] == k["id"]),
                        key=lambda x: (ohne_akzent(x[0]["ort"]), x[0]["id"]))
        zeilen = [(g, c) for g, c in zeilen if c]
        if not zeilen:
            continue
        lis = "".join(f'<li><a href="{g_pfad(LANG, g)}">{e(g["ort"])}</a><span class="gem-wert">{e(c["wert"])}</span></li>'
                      for g, c in zeilen)
        bloecke.append(f'<details class="kt-zeile" id="gem-{k["id"]}" data-gemeinden><summary><span class="kt-name">'
                       f'{e(KANTONSNAMEN[LANG][k["id"]])}</span><span class="kt-kurz">{e(tt["gem_n"].format(n=len(zeilen)))}'
                       f'</span></summary><div class="kt-inhalt"><ul class="gem-liste">{lis}</ul></div></details>')
    if not bloecke:
        return ""
    return (f'<section class="sec" id="gemeinden"><div class="sec-head"><h2>{e(tt["gem_h2"])}</h2><p>{e(tt["gem_p"])}</p></div>\n'
            f'<div class="kt-liste" data-gemeinden-liste>{"".join(bloecke)}</div>\n</section>\n')


def seite_thema(t, Q):
    """Vergleich aller Kantone, die es in der Sprache der Seite gibt, zu einem Thema. Alle Angaben
    stammen aus den Kantonsdateien dieser Sprache. Die übrigen Kantone stehen in einer Zeile darunter."""
    if t.get("bund"):
        return seite_thema_bund(t, Q)
    if t.get("feld"):
        return seite_thema_feld(t, Q)
    benutzt = []
    T, tt = S["thema"], S["themen"][t["id"]]
    kantone = W[LANG]["k"]
    n = len(kantone)
    start = PRAEFIX[LANG] + "/"
    bl, bpfad = bund_ziel()
    if t["karte"] is None:
        saison = [k for k in kantone if k["wald"].get("saison")]
        zeiten = {(k["wald"]["von"], k["wald"]["bis"]) for k in saison}
        zeit = ""
        if len(saison) > 1 and len(zeiten) == 1:
            von, bis = next(iter(zeiten))
            zeit = T["wald_zeit"].format(**daten_wald({"von": von, "bis": bis, "wo": ""}))
        immer = sum(1 for k in kantone if k["wald"].get("ganzjaehrig"))
        zahl = T["wald_zahl"].format(m=len(saison), n=n, zeit=zeit)
        if immer:
            zahl += T["wald_immer_zahl"].format(g=immer, n=n)
        if len(saison) + immer < n:
            zahl += T["wald_rest"]
    elif t.get("zaehlt"):
        zahl = tt["pflicht"].format(m=sum(1 for k in kantone if k["karten"][t["karte"]]["ton"] == "must"), n=n)
    else:
        zahl = tt["sonst"]
    zeilen = []
    for k in kantone:
        if t["karte"] is None:
            c = wald_karte(k["wald"])
        else:
            c = dict(k["karten"][t["karte"]])
        kopf = (f'<span class="kt-marke"><span class="chip {e(c["ton"])}">{e(c["marke"])}</span></span>'
                f'<span class="kt-kurz">{e(k["vergleich"][t["key"]])}</span>')
        mehr = ""
        if c.get("mehr"):
            liste = c["mehr"]["punkte"]
            saetze = ' class="saetze"' if sorted(len(p) for p in liste)[len(liste) // 2] > 50 else ""
            mehr = (f'<details class="more"><summary>{e(c["mehr"]["titel"])}</summary>'
                    f'<ul{saetze}>{"".join(f"<li>{e(p)}</li>" for p in liste)}</ul></details>')
        inhalt = f'<p class="kt-wert">{e(c["wert"])}</p><p>{e(c["text"])}</p>{mehr}'
        zeilen.append(kt_zeile(k, Q, benutzt, kopf, inhalt, quellen=c["quellen"]))
    teil = T["teil"].format(n=n) + " " if len(erfasste()) > n else ""
    bund = T["bund"].format(schweiz=bpfad, in_sprache=in_sprache(bl))
    uebersetzt = (f'\n<p class="transl">{T["uebersetzt"]}</p>'
                  if T["uebersetzt"] and any("uebersetzt_aus" in k for k in kantone) else "")
    pfad = thema_pfad(t["id"])
    rs = t["id"] == "rassen"  # Abschnitt «Rasse nachschlagen» vor dem Vergleich, siehe rassensuche()
    inhalt = f"""<section class="hero thema"><!--KRUMEN-->
<h1>{e(T["h1"].format(name=tt["name"]))}</h1>
<p class="lede">{e(teil)}{e(zahl)} {bund}</p>
{hinweis_seite()}
</section>
{rassensuche(kantone) if rs else ""}<section class="sec">
<div class="sec-head"><h2>{e(T["ueberblick_h2"].format(spalte=tt["spalte"]))}</h2><p>{T["liste_p"]}</p></div>
<div class="kt-liste"{' id="kantone"' if rs else ""} data-kt-liste><div class="kt-kopf" aria-hidden="true"><span>{S["vg_kanton"]}</span><span>{T["blick"]}</span><span>{e(tt["spalte"])}</span></div>{"".join(zeilen)}</div>
{andere_kantone(T["andere"])}{uebersetzt}
</section>
{abschnitt_gemeinden_steuer() if t.get("gemeinden") else ""}<section class="sec">
<div class="sec-head"><h2>{T["weitere_h2"]}</h2></div>
{themenleiste(t["id"])}
<p><a class="text-link" href="{start}">{S["bund"]["suche"]}</a></p>
</section>"""
    return seite(pfad, tt.get("titel") or T["titel"].format(name=tt["name"]), tt["beschr"], inhalt,
                 [(S["start"], start), (tt["name"], pfad)], min(k["geprueft"] for k in kantone), benutzt, Q,
                 alt=thema_alt(t), skripte=AUFKLAPPEN + (RS_SKRIPT if rs else ""))


def seite_thema_feld(t, Q):
    """Themenseite zu einem wahlweisen Feld der Kantone ('vermisst', 'gewerbe'). Zuoberst die Karte des Bundes
    mit derselben id, darunter jeder Kanton dieser Sprache, der das Feld hat. Kein Vergleich, keine Zahl."""
    benutzt = []
    tt = S["themen"][t["id"]]
    start = PRAEFIX[LANG] + "/"
    bund = W[LANG].get("b")
    kantone = [k for k in W[LANG]["k"] if k.get(t["feld"])]
    bl, bpfad = bund_ziel()
    oben = ""
    # Bei Themen mit 'ruht' ist die Karte des Bundes wahlweise, bei den anderen prüft pruefe(), dass es sie gibt.
    c = next((c for c in bund["karten"] if c.get("id") == t["id"]), None) if bund else None
    if c:
        oben = (f'<section class="sec"><div class="sec-head"><h2>{tt["bund_h2"]}</h2></div>'
                f'<div class="cards">{karte(c, Q, benutzt, link=bpfad)}</div></section>')
    zeilen = []
    for k in kantone:
        v = k[t["feld"]]
        punkte = ("<ul>" + "".join(f"<li>{e(p)}</li>" for p in v["punkte"]) + "</ul>") if v.get("punkte") else ""
        zeilen.append(kt_zeile(k, Q, benutzt, "", f'<p>{e(v["text"])}</p>{punkte}', attr=f" data-{t['feld']}",
                               quellen=v["quellen"]))
    uebersetzt = (f'\n<p class="transl">{S["thema"]["uebersetzt"]}</p>'
                  if S["thema"]["uebersetzt"] and any("uebersetzt_aus" in k for k in kantone) else "")
    ohne = uebrige_kantone([k for k in W[LANG]["k"] if not k.get(t["feld"])])
    unten = (f'<section class="sec"><div class="sec-head"><h2>{tt["kt_h2"]}</h2><p>{tt["kt_p"]}</p></div>'
             f'<div class="kt-liste nur-name" data-kt-liste>{"".join(zeilen)}</div>'
             f'{ohne}{uebersetzt}</section>') if kantone else \
        (f'<section class="sec"><div class="sec-head"><h2>{tt["kt_h2"]}</h2></div>'
         f'{uebrige_kantone(W[LANG]["k"], alle=True)}</section>')
    pfad = thema_pfad(t["id"])
    inhalt = f"""<section class="hero thema"><!--KRUMEN-->
<h1>{e(tt["h1"])}</h1>
<p class="lede">{e(tt["lede"])}</p>
{hinweis_seite()}
</section>
{oben}
{unten}
<section class="sec">
<div class="sec-head"><h2>{S["thema"]["weitere_h2"]}</h2></div>
{themenleiste(t["id"])}
<p><a class="text-link" href="{start}">{S["bund"]["suche"]}</a></p>
</section>"""
    stand = min([k["geprueft"] for k in kantone] + ([bund["geprueft"]] if c else [])
                or [min(k["geprueft"] for k in W[LANG]["k"])])
    return seite(pfad, tt["titel"], tt["beschr"], inhalt, [(S["start"], start), (tt["name"], pfad)],
                 stand, benutzt, Q, alt=thema_alt(t),
                 skripte=AUFKLAPPEN)


def seite_thema_bund(t, Q):
    """Themenseite nur des Bundes ('reisen'): die Karten aus dem Block 'themen.<bund>' der schweiz.json dieser Sprache,
    in zwei Spalten wie auf /schweiz/, davor wahlweise der Text des Blocks. Keine Kantone, keine Zahl. Darunter der Satz,
    dass Kantone und Gemeinden die Einreise nicht regeln, mit Link zur Startseite. Nur bauen, wenn thema_da(t)."""
    benutzt = []
    tt = S["themen"][t["id"]]
    start = PRAEFIX[LANG] + "/"
    bund = W[LANG]["b"]
    block = bund["themen"][t["bund"]]
    text = f'<p>{e(block["text"])}</p>' if block.get("text") else ""
    karten = "".join(karte(c, Q, benutzt) for c in block["karten"])
    pfad = thema_pfad(t["id"])
    inhalt = f"""<section class="hero thema"><!--KRUMEN-->
<h1>{e(tt["h1"])}</h1>
<p class="lede">{e(tt["lede"])}</p>
{hinweis_seite()}
</section>
<section class="sec" data-thema-bund>
<div class="sec-head"><h2>{tt["bund_h2"]}</h2>{text}</div>
<div class="cards">{karten}</div>
<p>{e(tt["ort_p"])}</p>
<p><a class="text-link" href="{start}">{tt["ort_link"]}</a></p>
</section>
<section class="sec">
<div class="sec-head"><h2>{S["thema"]["weitere_h2"]}</h2></div>
{themenleiste(t["id"])}
</section>"""
    return seite(pfad, tt["titel"], tt["beschr"], inhalt, [(S["start"], start), (tt["name"], pfad)],
                 bund["geprueft"], benutzt, Q, alt=thema_alt(t))


def seite_ueber(Q):
    u = S["ueber"]
    start = PRAEFIX[LANG] + "/"
    mail = f'<a href="mailto:{KONTAKT}">{KONTAKT}</a>'
    swisstopo = f'<a href="{e(Q["ch_swisstopo_orte"]["url"])}" target="_blank" rel="noopener">'
    teile = "\n".join(f"<h2>{h2}</h2>\n<p>{p.replace('{swisstopo}', swisstopo).replace('{mail}', mail)}</p>"
                      for h2, p in u["teile"])
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{u["h1"]}</h1>
<p class="lede">{u["lede"]}</p>
{hinweis_seite()}
</section>
<section class="prose">
{teile}
<p>{u["schluss"]}</p>
</section>"""
    ZITIERT.setdefault(LANG, {}).setdefault("ch_swisstopo_orte", []).append((f"{start}ueber/", S["nav_ueber"]))
    return seite(f"{start}ueber/", u["titel"], u["beschr"],
                 inhalt, [(S["start"], start), (S["nav_ueber"], f"{start}ueber/")], None, [], Q,
                 alt={l: p + "ueber/" for l, p in startseiten().items()})


def quellen_von(obj):
    """Alle Quellen, die eine Datendatei zitiert (Felder, deren Name auf «quellen» endet)."""
    gefunden = set()
    if isinstance(obj, dict):
        for key, wert in obj.items():
            if key.startswith("_"):
                continue
            if key.endswith("quellen") and isinstance(wert, list):
                gefunden.update(wert)
            else:
                gefunden |= quellen_von(wert)
    elif isinstance(obj, list):
        for wert in obj:
            gefunden |= quellen_von(wert)
    return gefunden


def seite_quellen(Q):
    """Quellenverzeichnis der Sprache: jede Quelle, die eine Seite dieser Sprache zitiert (ZITIERT, gefüllt beim
    Bauen der anderen Seiten). Geltungsbereich aus dem Schlüssel und den Dateien, die sie zitieren: Bund, Kanton oder,
    wenn nur die Datei einer Gemeinde sie zitiert, diese Gemeinde. Ohne Skript steht die Liste nach Kanton geordnet da,
    assets/quellen.js filtert, sucht und sortiert."""
    qv = S["qv"]
    start = PRAEFIX[LANG] + "/"
    pfad = f"{start}quellen/"
    namen = KANTONSNAMEN[LANG]
    bund = W[LANG].get("b")
    dateien = ([("b", None, bund)] if bund else []) + [("k", k["id"], k) for k in W[LANG]["k"]] + \
        [("g", g["kanton"], g) for g in W[LANG]["g"]]
    zitiert_von = {}  # Quelle: [(Art, Kanton, Datei)]
    eigen = {}        # Adresse einer Gemeindeseite oder Karte: Quellen, die ihre eigene Datei zitiert
    for art, kt, d in dateien:
        qs = quellen_von(d)
        for key in qs:
            zitiert_von.setdefault(key, []).append((art, kt, d))
        if art == "g":
            eigen[g_pfad(LANG, d)] = qs
            geo = karten_geo(d)
            if geo:
                eigen[karte_pfad(LANG, d)] = {geo["quelle"]}
    themen = {thema_pfad(t["id"]) for t in THEMEN}
    eintraege = []
    for key, seiten in ZITIERT.get(LANG, {}).items():
        von = zitiert_von.get(key, [])
        praefix = key.split("_")[0]
        kantone = {kt for art, kt, _ in von if art == "k"}
        gemeinden = [d for art, _, d in von if art == "g"]
        if praefix == "ch" or any(art == "b" for art, _, _ in von):
            kt, wo, gm = "ch", qv["bund"], None
        elif kantone:
            kt = praefix if praefix in kantone else sorted(kantone)[0]
            wo, gm = qv["kanton"], None
        elif len(gemeinden) == 1:
            kt, gm = gemeinden[0]["kanton"], gemeinden[0]
            wo = gm["name"]
        else:
            kt = praefix if praefix in namen else (gemeinden[0]["kanton"] if gemeinden else "ch")
            wo, gm = (qv["kanton"], None) if kt != "ch" else (qv["bund"], None)
        # Gemeindeseiten zeigen auch die Quellen ihres Kantons: «zitiert auf» nennt nur die Seiten, deren Datei
        # die Quelle selbst zitiert, dazu Themenseiten, die Seite des Bundes und «Über diese Seite».
        ziele, gesehen = [], set()
        for sp, name in seiten:
            if sp in gesehen or (sp in eigen and key not in eigen[sp]):
                continue
            gesehen.add(sp)
            ziele.append((1 if sp in themen or sp.endswith("/ueber/") else 0, sp, name))
        ziele.sort(key=lambda z: z[0])
        daten = [d["geprueft"] for _, _, d in von if d.get("geprueft")]
        kanton_name = qv["bund"] if kt == "ch" else namen[kt]
        such = such_norm(" ".join([Q[key]["kurz"], Q[key]["lang"], kanton_name, kt, gm["name"] if gm else "",
                                   gm["ort"] if gm else ""]))
        eintraege.append({"key": key, "kt": kt, "wo": wo, "gm": gm, "ziele": ziele, "datum": max(daten) if daten else None,
                          "such": such, "name": ohne_akzent(Q[key]["kurz"]).lower()})
    gruppen = ["ch"] + sorted({x["kt"] for x in eintraege} - {"ch"}, key=lambda kid: ohne_akzent(namen[kid]))
    eintraege.sort(key=lambda x: (gruppen.index(x["kt"]), x["gm"] is not None,
                                  ohne_akzent(x["gm"]["ort"]).lower() if x["gm"] else "", x["name"]))
    nach_name = sorted(range(len(eintraege)), key=lambda i: (eintraege[i]["name"], eintraege[i]["key"]))
    rang = {i: r for r, i in enumerate(nach_name)}
    zeilen, gruppe = [], None
    for i, x in enumerate(eintraege):
        if x["kt"] != gruppe:
            gruppe = x["kt"]
            titel = qv["bund"] if gruppe == "ch" else kanton_titel(gruppe)
            zeilen.append(f'<li class="q-gruppe" data-gruppe="{gruppe}"><h2>{e(titel)}</h2></li>')
        c = Q[x["key"]]
        auf = "".join(f'<a href="{sp}">{e(name)}</a>' for _, sp, name in x["ziele"])
        meta = e(x["wo"]) + (" · " + e(qv["abgeglichen"].format(d=de_datum(x["datum"]))) if x["datum"] else "")
        zeilen.append(
            f'<li class="q" data-kt="{x["kt"]}" data-s="{e(x["such"])}" data-n="{rang[i]}">'
            f'<div class="q-kopf"><span class="q-code">{x["kt"].upper()}</span><span class="q-kurz">{e(c["kurz"])}</span></div>'
            f'<p class="q-lang"><a href="{e(c["url"])}" target="_blank" rel="noopener">{e(c["lang"])}</a></p>'
            f'<div class="src q-auf"><span>{qv["zitiert"]}</span>{auf}</div><p class="q-datum">{meta}</p></li>')
    knoepfe = "".join(f'<button type="button" class="q-k" data-kt="{kid}" aria-pressed="false" '
                      f'title="{e(qv["bund"] if kid == "ch" else namen[kid])}">{kid.upper()}</button>' for kid in
                      ["ch"] + sorted(set(gruppen) - {"ch"}))
    texte = {k: qv[k] for k in ("s_alle", "s_teil", "s_eins", "s_keine", "g_eins", "g_viele")}
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{qv["h1"]}</h1>
<div class="q-wahl search" data-quellen data-texte="{e(json.dumps(texte, ensure_ascii=False))}" hidden>
<label for="quellensuche">{qv["label"]}</label>
<input id="quellensuche" type="search" autocomplete="off" enterkeyhint="search" placeholder="{e(qv["beispiel"])}" aria-describedby="q-status">
<div class="q-gruppe-wahl" role="group" aria-label="{e(qv["wahl"])}"><button type="button" class="q-k q-alle" data-kt="" aria-pressed="true">{qv["alle"]}</button>{knoepfe}</div>
<div class="q-sort" role="group" aria-label="{e(qv["sort"])}"><span>{qv["sort"]}</span><button type="button" data-sort="kanton" aria-pressed="true">{qv["nach_kanton"]}</button><button type="button" data-sort="name" aria-pressed="false">{qv["nach_name"]}</button></div>
<p class="search-status" id="q-status" role="status"></p>
</div>
<p class="lede">{qv["lede"]}</p>
{hinweis_seite()}
</section>
<section class="sec">
<ul class="q-liste" data-q-liste>{"".join(zeilen)}</ul>
</section>"""
    return seite(pfad, qv["titel"], qv["beschr"], inhalt, [(S["start"], start), (qv["pfad"], pfad)], None, [], Q,
                 alt={l: p + "quellen/" for l, p in startseiten().items()},
                 skripte='<script src="/assets/quellen.js" defer></script>\n')


# ------------------------------------------------ Zwei Kantone vergleichen (/vergleich/, gebaut am 16. Dezember 2026)
# Eine Seite je Sprache, sobald es in dieser Sprache mindestens VG_MIN Kantone gibt (vorher gibt es nichts zu
# vergleichen, und die Kantonsseiten verlinken sie nicht). Nur Angaben aus 'karten', 'vergleich' und 'wald'.
# Einen Unterschied vermerkt die Seite nur bei den Zeilen in VG_SICHER, wo der Generator ihn sicher kennt:
# Leine im Wald (saison, ganzjaehrig, von, bis) und der ton von Haftpflicht, Kurs und Rassen. Sie schreibt nie «gleich».
VG_MIN = 2
VG_SICHER = {None, 0, 1, 4}  # None: Leine im Wald, sonst Position der Karte
VG_SKRIPT = '<script src="/assets/vergleich.js" defer></script>\n'

TEXTE["de"]["vergleich"] = {
    "pfad": "Vergleich",
    "h1": "Zwei Kantone vergleichen",
    "titel": "Zwei Kantone vergleichen: Hunderegeln nebeneinander | Gassi-Kompass",
    "beschr": "Umzug mit Hund in einen anderen Kanton: Wähle zwei Kantone und sieh Leinenpflicht im Wald, Haftpflicht, Kurs, Anmeldung, Hundesteuer und Rassen nebeneinander, mit Link zu den amtlichen Quellen.",
    "lede": "Du ziehst mit deinem Hund in einen anderen Kanton? Wähle zwei Kantone, und die Seite zeigt ihre Regeln nebeneinander. Einzelheiten und Quellen stehen auf der Seite jedes Kantons.",
    "label_a": "Kanton", "label_b": "Vergleichen mit", "waehle": "Kanton wählen",
    "thema": "Thema", "unterschied": "unterschiedlich geregelt", "details": "Einzelheiten und Quellen",
    "doppelt": "Wähle zwei verschiedene Kantone.",
    "s_keine": "Bei keinem Thema ist ein Unterschied vermerkt. Die Einzelheiten können trotzdem abweichen.",
    "s_eins": "Bei 1 von {m} Themen ist ein Unterschied vermerkt.",
    "s_viele": "Bei {n} von {m} Themen ist ein Unterschied vermerkt.",
    "hinweis": "Ein Unterschied ist nur vermerkt, wo er sich aus den Angaben sicher ergibt: bei Haftpflicht, Kurs, Rassen und der Leinenzeit im Wald. Auch ohne Vermerk können die Einzelheiten abweichen. Gemeinden können zusätzliche Regeln haben.",
    "suche": "Regeln deiner Gemeinde suchen",
    "themen_h2": "Alle Kantone je Thema im Vergleich",
    "link": "Mit einem anderen Kanton vergleichen",
    "kachel": "Zwei Kantone wählen und ihre Regeln nebeneinander sehen, zum Beispiel vor einem Umzug.",
}
TEXTE["fr"]["vergleich"] = {
    "pfad": "Comparer",
    "h1": "Comparer deux cantons",
    "titel": "Comparer deux cantons : règles pour chiens côte à côte | Gassi-Kompass",
    "beschr": "Déménager avec un chien dans un autre canton : choisissez deux cantons et voyez côte à côte la laisse en forêt, la responsabilité civile, le cours, l'annonce, l'impôt sur les chiens et les races, avec un lien vers les sources officielles.",
    "lede": "Vous déménagez avec votre chien dans un autre canton ? Choisissez deux cantons, et la page montre leurs règles côte à côte. Les détails et les sources figurent sur la page de chaque canton.",
    "label_a": "Canton", "label_b": "Comparer avec", "waehle": "Choisir un canton",
    "thema": "Thème", "unterschied": "réglé différemment", "details": "Détails et sources",
    "doppelt": "Choisissez deux cantons différents.",
    "s_keine": "Aucune différence n'est signalée. Les détails peuvent tout de même varier.",
    "s_eins": "Une différence est signalée pour 1 thème sur {m}.",
    "s_viele": "Une différence est signalée pour {n} thèmes sur {m}.",
    "hinweis": "Une différence n'est signalée que là où elle ressort avec certitude des données : responsabilité civile, cours, races et période de laisse en forêt. Même sans mention, les détails peuvent varier. Les communes peuvent avoir des règles supplémentaires.",
    "suche": "Chercher les règles de votre commune",
    "themen_h2": "Tous les cantons par thème",
    "link": "Comparer avec un autre canton",
    "kachel": "Choisir deux cantons et voir leurs règles côte à côte, par exemple avant un déménagement.",
}
TEXTE["it"]["vergleich"] = {
    "pfad": "Confronto",
    "h1": "Confrontare due Cantoni",
    "titel": "Confrontare due Cantoni: le regole per i cani affiancate | Gassi-Kompass",
    "beschr": "Trasloco con il cane in un altro Cantone: scegli due Cantoni e vedi affiancati guinzaglio nel bosco, responsabilità civile, corso, notifica, imposta sui cani e razze, con il link alle fonti ufficiali.",
    "lede": "Ti trasferisci con il tuo cane in un altro Cantone? Scegli due Cantoni e la pagina mostra le loro regole affiancate. Dettagli e fonti sono sulla pagina di ogni Cantone.",
    "label_a": "Cantone", "label_b": "Confronta con", "waehle": "Scegli un Cantone",
    "thema": "Tema", "unterschied": "regolato diversamente", "details": "Dettagli e fonti",
    "doppelt": "Scegli due Cantoni diversi.",
    "s_keine": "Per nessun tema è segnalata una differenza. I dettagli possono comunque divergere.",
    "s_eins": "Per 1 tema su {m} è segnalata una differenza.",
    "s_viele": "Per {n} temi su {m} è segnalata una differenza.",
    "hinweis": "Una differenza è segnalata solo dove risulta con certezza dai dati: responsabilità civile, corso, razze e periodo di guinzaglio nel bosco. Anche senza segnalazione i dettagli possono divergere. I Comuni possono avere regole supplementari.",
    "suche": "Cerca le regole del tuo Comune",
    "themen_h2": "Tutti i Cantoni per tema",
    "link": "Confronta con un altro Cantone",
    "kachel": "Scegli due Cantoni e vedi le loro regole affiancate, per esempio prima di un trasloco.",
}
TEXTE["en"]["vergleich"] = {
    "pfad": "Compare",
    "h1": "Compare two cantons",
    "titel": "Compare two cantons: dog rules side by side | Gassi-Kompass",
    "beschr": "Moving to another canton with your dog: choose two cantons and see the leash in the forest, liability insurance, course, registration, dog tax and breeds side by side, with a link to the official sources.",
    "lede": "Moving to another canton with your dog? Choose two cantons and the page shows their rules side by side. Details and sources are on the page of each canton.",
    "label_a": "Canton", "label_b": "Compare with", "waehle": "Choose a canton",
    "thema": "Topic", "unterschied": "rules differ", "details": "Details and sources",
    "doppelt": "Choose two different cantons.",
    "s_keine": "No difference is marked for any topic. The details may still differ.",
    "s_eins": "A difference is marked for 1 of {m} topics.",
    "s_viele": "A difference is marked for {n} of {m} topics.",
    "hinweis": "A difference is only marked where it follows with certainty from the data: liability insurance, course, breeds and the leash period in the forest. Even without a mark, the details may differ. Municipalities may have additional rules.",
    "suche": "Find the rules of your municipality",
    "themen_h2": "All cantons by topic",
    "link": "Compare with another canton",
    "kachel": "Choose two cantons and see their rules side by side, for example before a move.",
}


def vergleich_da(lang=None):
    """Gibt es die Seite /vergleich/ in dieser Sprache (Vorgabe: Sprache der Seite)?"""
    return len(W[lang or LANG]["k"]) >= VG_MIN


def vergleich_pfad(kid=""):
    return f"{PRAEFIX[LANG]}/vergleich/" + (f"#{kid}" if kid else "")


def vergleich_verweis(k, bei_umzug):
    """Kantonsseite: Link auf den Vergleich mit diesem Kanton vorgewählt. Steht beim Kasten zum Umzug
    (bei_umzug=True) oder, hat der Kanton keinen, unter der Liste der Themen (bei_umzug=False)."""
    if not vergleich_da() or bool(k.get("umzug")) != bei_umzug:
        return ""
    return (f'<p><a class="text-link" href="{vergleich_pfad(k["id"])}" data-vergleich-link>'
            f'{e(S["vergleich"]["link"])}</a></p>')


def vergleich_zeilen(k):
    """Die sieben Zeilen eines Kantons: [Marke, Ton, Kurztext, Ziel auf der Kantonsseite, Vergleichswert].
    Vergleichswert nur bei VG_SICHER, sonst None (kein Vermerk möglich)."""
    w = k["wald"]
    c = wald_karte(w)
    wert = "|".join([str(bool(w.get("saison"))), str(bool(w.get("ganzjaehrig"))),
                     w.get("von", "") if w.get("saison") else "", w.get("bis", "") if w.get("saison") else ""])
    zeilen = [[c["marke"], c["ton"], k["vergleich"]["wald"], k_pfad(LANG, k["id"]) + "#wald", wert]]
    for i, c in enumerate(k["karten"]):
        key = VERGLEICH_POS[i]
        zeilen.append([c.get("marke", ""), c["ton"], k["vergleich"][key] if key else c["wert"],
                       f'{k_pfad(LANG, k["id"])}#{KARTEN_ANKER[i]}', c["ton"] if i in VG_SICHER else None])
    return zeilen


def seite_vergleich(Q):
    """Zwei Kantone dieser Sprache nebeneinander. Die Daten stehen als JSON in der Seite, assets/vergleich.js baut
    daraus das Ergebnis. Ohne Skript: Titel, Einleitung und die Liste der Themenseiten."""
    v = S["vergleich"]
    start = PRAEFIX[LANG] + "/"
    pfad = vergleich_pfad()
    kantone = sorted(W[LANG]["k"], key=lambda k: ohne_akzent(KANTONSNAMEN[LANG][k["id"]]))
    daten = {"t": [S["neu_wald"]] + KARTEN_TITEL[LANG],
             "k": {k["id"]: {"n": KANTONSNAMEN[LANG][k["id"]], "f": k["name"], "z": vergleich_zeilen(k)} for k in kantone}}
    roh = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    optionen = f'<option value="">{e(v["waehle"])}</option>' + "".join(
        f'<option value="{k["id"]}">{e(KANTONSNAMEN[LANG][k["id"]])}</option>' for k in kantone)
    texte = {key: v[key] for key in ("thema", "unterschied", "details", "doppelt", "s_keine", "s_eins", "s_viele")}
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{e(v["h1"])}</h1>
<p class="lede">{e(v["lede"])}</p>
{hinweis_seite()}
<div class="vg-wahl" data-vergleich data-texte="{e(json.dumps(texte, ensure_ascii=False))}" hidden>
<div class="vg-feld"><label for="vg-a">{v["label_a"]}</label><select id="vg-a">{optionen}</select></div>
<div class="vg-feld"><label for="vg-b">{v["label_b"]}</label><select id="vg-b">{optionen}</select></div>
<p class="search-status vg-status" id="vg-status" role="status"></p>
</div>
<script type="application/json" id="vg-daten">{roh}</script>
</section>
<section class="sec vg-ergebnis vg-teil" data-vg-ergebnis aria-labelledby="vg-paar" hidden>
<h2 class="vg-paar" id="vg-paar"></h2>
<div class="vg-liste" data-vg-liste></div>
<p class="vg-hinweis">{e(v["hinweis"])}</p>
<p><a class="text-link" href="{start}">{v["suche"]}</a></p>
</section>
<section class="sec vg-teil">
<div class="sec-head"><h2>{v["themen_h2"]}</h2></div>
{themenleiste()}
</section>"""
    return seite(pfad, v["titel"], v["beschr"], inhalt, [(S["start"], start), (v["pfad"], pfad)],
                 min(k["geprueft"] for k in kantone), [], Q,
                 alt={l: PRAEFIX[l] + "/vergleich/" for l in SPRACHEN if vergleich_da(l)}, skripte=VG_SKRIPT)


# ------------------------------------------------------------ Frage stellen (/frage/, Entwurf Chatbot Stufe 1)
# Besucherinnen und Besucher schreiben oder sprechen eine Frage («Muss mein Hund in Worben an die Leine?»).
# assets/frage.js erkennt darin Ort (über /assets/orte.json) und Thema (Wörter unten) und zeigt die passenden Karten
# wörtlich aus /assets/frage-<Sprache>.json, mit Link auf die Seite und die amtliche Quelle. Es antwortet kein
# Sprachmodell, nichts wird gesendet. Findet das Skript nichts, sagt es das und verweist auf die Suche.
FR_SKRIPT = '<script src="/assets/frage.js" defer></script>\n'
# Themen der Fragen: id, Themenseite (oder None). Reihenfolge = Vorrang, wenn eine Frage mehrere nennt.
FR_THEMEN = [("wald", "leinenpflicht-wald"), ("freilauf", None), ("leine", "leinenpflicht-wald"), ("zutritt", None),
             ("steuer", "hundesteuer"), ("anmeldung", "anmeldung"), ("kot", None), ("bussen", None),
             ("haft", "haftpflicht"), ("kurs", "hundekurs"), ("maulkorb", "rassen"), ("rassen", "rassen"),
             ("vermisst", "vermisst"), ("gewerbe", "gewerbe"), ("laerm", None), ("wild", "wild"),
             ("aufgabe", "aufgabe"), ("reisen", "reisen"), ("umzug", None)]
# Titel einer Karte (normiert wie such_norm) → Themen. Gilt für Karten der Gemeinden und des Bundes in allen Sprachen.
FR_TITEL = [
    ("steuer", r"steuer|taxe|abgabe|gebuhr|impot|imposta|tassa|tasse|\btax\b|\bfees?\b|emolument|befreiung|ermassigung|"
               r"exoneration|reduction|esenzione|riduzione|exemption|mahngebuhr|rappel|sollecito|reminder"),
    ("anmeldung", r"anmeld|melde|annonce|notific|registr|hundekontrolle|controle des chiens|controllo dei cani|"
                  r"reporting|annuncio|anderungen|chip|puce|enregistrement"),
    ("leine", r"leine|laisse|guinzaglio|leash|aufsicht|surveillance|sorveglianza|supervision|unattended|incustoditi|"
              r"halsband|collar"),
    ("freilauf", r"freilauf|auslauf|liberte|svago|off leash|dog zones"),
    ("zutritt", r"zutritt|acces|accesso|no dogs|friedhof|cimeti|pflanzg|jardins|\borti\b|allotment|wiesen|\bpres\b|prati|"
                r"meadow|kulturland|terres|terreni|farmland|naturschutz|protegees|protette|nature reserve|wegegebot|"
                r"chemins|sentieri|paths|landschaftspark"),
    ("kot", r"\bkot\b|hundekot|crotte|excrement|escrement|\bmess\b|urin"),
    ("bussen", r"busse|amende|\bmulte\b|\bfines\b"),
    ("vermisst", r"entlauf|vermisst|gefunden|verloren|perdu|egare|trouve|echappe|fuite|smarrit|trovato|fuggito|\bfuga\b|"
                 r"\blost\b|missing|found|run away|escaping"),
    ("laerm", r"larm|bruit|rumore|noise|barking|aboiement|abbaiare"),
    ("rassen", r"gefahrlich|dangereux|pericolosi|dangerous"),
    ("haft", r"versicherung|assurance|assicurazione|insurance"),
    ("kurs", r"\bkurs\b|\bcours\b|\bcorso\b|\bcourse\b"),
    ("reisen", r"ausland|etranger|estero|abroad|\breisen\b|voyages|viaggi|travel"),
    ("wild", r"\bwild\b|faune|selvaggina|wildlife"),
    ("gewerbe", r"beruf|professionnel|professione|profession"),
    ("vermisst", r"vermisst oder gefunden|perdu ou trouve|smarrito o trovato|lost or found"),
]
FR_TEXT_KOT = r"\bkot\b|hundekot|crottes?\b|dejections|excrements|escrementi|deiezioni|\bfaeces\b|dog mess|droppings"
FR_TEXT_MAULKORB = r"maulkorb|museliere|museruola|muzzle"
# Wörter der Fragen je Thema und Sprache, normiert. «*» am Ende: Wortanfang genügt. Sonst das ganze Wort.
FR_WOERTER = {
    "de": {
        "leine": ["leine", "leinen", "leinenpflicht*", "leinenzwang*", "anlein*", "angeleint", "hundeleine*"],
        "wald": ["wald", "walde", "walder", "waldrand*", "brutzeit*", "setzzeit*"],
        "freilauf": ["freilauf*", "frei", "auslauf*", "hundezone*", "hundewiese*", "hundepark*", "rennen"],
        "zutritt": ["zutritt*", "verbot", "verboten", "spielplatz*", "friedhof*", "schulanlage*", "schulhaus*",
                    "pausenplatz*", "badi", "badeanstalt*", "strandbad*", "schwimmbad*", "betreten"],
        "steuer": ["steuer*", "hundesteuer*", "taxe", "hundetaxe*", "abgabe*", "gebuhr*", "kostet", "kosten", "preis",
                   "zahlen", "bezahlen", "teuer", "hundemarke*"],
        "anmeldung": ["anmeld*", "registr*", "chip*", "mikrochip*", "amicus", "ummeld*", "abmeld*"],
        "kot": ["kot", "hundekot*", "haufen", "haufchen", "gack*", "robidog*", "kotsack*", "kotbeutel*", "sackli",
                "aufnehmen", "aufheben", "entsorgen"],
        "bussen": ["busse", "bussen", "bussgeld*", "strafe*", "bestraft", "ordnungsbusse*"],
        "haft": ["haftpflicht*", "versicher*", "haftung"],
        "kurs": ["kurs", "kurse", "hundekurs*", "kurspflicht*", "hundeschule*", "sachkunde*", "skn", "welpenkurs*"],
        "rassen": ["rasse*", "listenhund*", "kampfhund*", "pitbull*", "rottweiler*", "gefahrlich*", "dobermann*",
                   "amstaff*", "staffordshire*", "bullterrier*"],
        "maulkorb": ["maulkorb*", "beisskorb*"],
        "vermisst": ["vermisst*", "entlaufen*", "weggelaufen*", "verloren", "gefunden", "zugelaufen*", "findel*",
                     "fundhund*", "abgehauen"],
        "gewerbe": ["hundepension*", "tierpension*", "pension", "hundesitter*", "sitter", "dogwalker*", "walker",
                    "gassiservice*", "hundebetreuung*", "zucht", "zuchter*", "zuchten", "hundezucht*", "gewerb*", "beruf*"],
        "laerm": ["bellen", "bellt", "gebell", "larm*", "heulen"],
        "wild": ["wild", "wildtier*", "rehe", "reh", "weide*", "kuh", "kuhe", "schafe", "herdenschutz*", "wildruhe*",
                 "jagen", "jagt"],
        "aufgabe": ["assistenzhund*", "blindenhund*", "fuhrhund*", "diensthund*", "rettungshund*", "therapiehund*",
                    "jagdhund*", "hundesport*", "agility"],
        "reisen": ["reise*", "ausland*", "ferien", "urlaub", "einreise*", "zoll", "tollwut*", "heimtierpass*", "grenze"],
        "umzug": ["umzug*", "umzieh*", "zuzug*", "zuzieh*", "zugezogen"],
    },
    "fr": {
        "leine": ["laisse*", "attache*", "tenu", "tenir"],
        "wald": ["foret*", "bois", "lisiere*", "nidification", "reproduction"],
        "freilauf": ["liberte", "libre*", "lacher", "detache*", "courir", "ebats", "caniparc*"],
        "zutritt": ["acces", "interdit*", "interdiction*", "cimetiere*", "jeux", "piscine*", "plage*", "entrer"],
        "steuer": ["impot*", "taxe*", "coute", "cout*", "prix", "payer", "combien", "emolument*", "medaille*"],
        "anmeldung": ["annonce*", "annoncer", "inscri*", "enregistr*", "puce*", "amicus", "declarer", "declaration*",
                      "identification"],
        "kot": ["crotte*", "dejection*", "excrement*", "caca", "ramasser", "sachet*"],
        "bussen": ["amende*", "contravention*", "sanction*", "penalite*", "puni*"],
        "haft": ["assurance*", "rc", "responsabilite*", "assurer"],
        "kurs": ["cours", "formation*", "education*", "educateur*", "attestation*"],
        "rassen": ["race*", "dangereux", "dangereuse*", "molosse*", "combat", "pitbull*", "rottweiler*"],
        "maulkorb": ["museliere*", "museler", "muselee*"],
        "vermisst": ["perdu*", "disparu*", "egare*", "fugue*", "trouve*", "echappe*", "errant*"],
        "gewerbe": ["pension*", "garde", "gardien*", "dogsitter*", "promeneur*", "professionnel*", "elevage*", "eleveur*"],
        "laerm": ["aboie*", "aboiement*", "bruit*", "hurle*"],
        "wild": ["faune", "gibier", "sauvage*", "paturage*", "betail", "troupeau*", "vache*", "mouton*", "chasser"],
        "aufgabe": ["assistance", "aveugle*", "sauvetage", "avalanche*", "therapie", "agility", "chasse", "guide"],
        "reisen": ["voyage*", "voyager", "passeport*", "douane*", "rage", "etranger", "vacances", "frontiere*"],
        "umzug": ["demenage*", "demenagement*", "emmenage*"],
    },
    "it": {
        "leine": ["guinzaglio", "guinzagli", "legato", "legare", "tenuto"],
        "wald": ["bosco", "boschi", "foresta*", "nidificazione", "riproduzione"],
        "freilauf": ["svago", "sgambamento", "sgambatura", "liberta", "libero", "libera", "correre"],
        "zutritt": ["accesso", "vietato", "vietati", "divieto*", "cimitero*", "giochi", "piscina*", "spiaggia*", "lido",
                    "entrare"],
        "steuer": ["imposta*", "tassa*", "tasse", "costa", "costo*", "prezzo", "pagare", "quanto", "contrassegno",
                   "medaglietta"],
        "anmeldung": ["notifica*", "notificare", "registr*", "annunci*", "iscri*", "microchip", "chip", "amicus"],
        "kot": ["escrementi", "deiezion*", "feci", "bisogni", "cacca", "raccogliere", "sacchett*"],
        "bussen": ["multa", "multe", "contravvenzion*", "sanzion*"],
        "haft": ["assicurazion*", "rc", "responsabilita", "assicurare"],
        "kurs": ["corso", "corsi", "formazione", "educazione", "attestato"],
        "rassen": ["razza", "razze", "pericolos*", "pitbull*", "rottweiler*", "combattimento"],
        "maulkorb": ["museruola*"],
        "vermisst": ["smarrit*", "scomparso", "scomparsa", "fuggit*", "scappat*", "perso", "persa", "trovato", "trovata",
                     "ritrovato"],
        "gewerbe": ["pensione*", "asilo", "dogsitter*", "petsitter*", "accudimento", "custodia", "professione*",
                    "professionale*", "allevamento*", "allevatore*"],
        "laerm": ["abbaia*", "rumore*", "ululare"],
        "wild": ["selvaggina", "selvatic*", "fauna", "pascol*", "bestiame", "gregge", "mandria", "mucche", "pecore"],
        "aufgabe": ["assistenza", "ciechi", "guida", "salvataggio", "valanga", "valanghe", "terapia", "agility", "caccia"],
        "reisen": ["viaggio", "viaggi", "viaggiare", "passaporto", "dogana", "rabbia", "estero", "vacanze", "vacanza",
                   "frontiera"],
        "umzug": ["trasloco", "traslocare", "trasferi*"],
    },
    "en": {
        "leine": ["leash*", "lead", "leashed"],
        "wald": ["forest*", "woods", "woodland*", "nesting"],
        "freilauf": ["off", "offleash", "free", "run", "running", "loose"],
        "zutritt": ["allowed", "banned", "ban", "forbidden", "prohibited", "access", "cemetery", "playground*",
                    "pool", "beach", "enter"],
        "steuer": ["tax*", "fee", "fees", "cost*", "price", "pay", "much"],
        "anmeldung": ["regist*", "microchip*", "chip", "amicus"],
        "kot": ["poo*", "mess", "faeces", "feces", "droppings", "excrement", "bag", "bags", "pick"],
        "bussen": ["fine", "fines", "fined", "penalty", "penalties"],
        "haft": ["insurance", "insured", "liability", "insure"],
        "kurs": ["course*", "training", "trainer", "certificate", "class", "classes"],
        "rassen": ["breed", "breeds", "dangerous", "pitbull*", "rottweiler*", "listed", "fighting"],
        "maulkorb": ["muzzle*"],
        "vermisst": ["lost", "missing", "runaway", "stray", "found", "escaped"],
        "gewerbe": ["boarding", "kennel*", "daycare", "sitter*", "sitting", "walker*", "professional*", "business",
                    "breeder*", "breeding"],
        "laerm": ["bark*", "noise", "howl*"],
        "wild": ["wildlife", "wild", "grazing", "livestock", "cattle", "herd*", "sheep", "cows", "deer"],
        "aufgabe": ["assistance", "guide", "rescue", "avalanche", "therapy", "agility", "hunting"],
        "reisen": ["travel*", "passport", "rabies", "customs", "abroad", "holiday*", "border", "import*"],
        "umzug": ["moving", "move", "relocat*"],
    },
}
# Wörter vor einem Ort («in Wald») und vor einem Kanton («Kanton Bern»), normiert.
FR_VOR_ORT = {"de": ["in", "nach", "bei", "aus", "fur"], "fr": ["a", "en", "pour", "dans"],
              "it": ["a", "in", "per"], "en": ["in", "at", "for"]}
# Artikel: Danach ist ein einzelnes Wort keine Gemeinde («im Zug», «am See»), wohl aber ein Kanton («im Aargau»).
FR_ARTIKEL = {"de": ["im", "am", "beim", "vom", "zum", "zur", "ins", "ans", "dem", "den", "der", "die", "das"],
              "fr": ["le", "la", "les", "du", "au", "aux"], "it": ["il", "lo", "la", "nel", "al", "sul", "dal"],
              "en": ["the"]}
FR_VOR_KANTON = ["kanton", "kantons", "canton", "cantone", "cantons", "cantoni"]
# Anschlussfragen: «Und in Bern?» übernimmt das Thema, «Und die Hundesteuer?» den Ort der letzten Frage.
FR_UND = {"de": ["und"], "fr": ["et"], "it": ["e"], "en": ["and", "what", "about"]}
# Weitere Wörter, die in einer Frage kein Ort sind (zu STOPPWOERTER): «ins Ausland» ist nicht die Gemeinde Ins.
# Nach einem Wort aus FR_VOR_ORT gilt ein solches Wort doch als Ort («Hundesteuer in Ins»).
FR_STOPP = {"de": ["ins", "ans", "aufs", "beim", "brauche", "braucht", "habe", "hat", "soll", "viel", "hoch", "welche",
                   "welcher", "wer", "wenn", "nicht", "kein", "keine", "bitte", "hier", "dort", "jetzt", "heute"],
            "fr": ["au", "aux", "est", "ce", "doit", "dois", "faut", "il", "elle", "y", "ici", "pas", "ne"],
            "it": ["al", "ai", "nel", "serve", "deve", "devo", "qui", "non", "c", "e"],
            "en": ["need", "does", "is", "are", "here", "not", "no", "about", "much", "many"]}
# Findet sich zu einem Thema keine Karte, gilt das verwandte Thema: Maulkorb steht meist bei den Rassen,
# Freilauf und Wald bei der Leine.
FR_ERSATZ = {"maulkorb": "rassen", "freilauf": "leine", "wald": "leine"}

TEXTE["de"]["frage"] = {
    "kontext_thema": "Thema aus deiner letzten Frage: {thema}.",
    "mehr_karten": "Weitere passende Angaben stehen auf der Seite.",
    "start_link": "Lieber eine Frage stellen",
    "ersatz": "Zu «{thema}» gibt es keine eigene Angabe. Verwandt ist «{verwandt}».",
    "pfad": "Frage stellen",
    "h1": "Frag den Gassi-Kompass",
    "titel": "Frag den Gassi-Kompass: Hunderegeln für deinen Ort | Gassi-Kompass",
    "beschr": "Stell eine Frage zu Leine, Hundesteuer, Anmeldung, Hundekot oder Bussen an deinem Ort. Die Antwort kommt aus den geprüften Angaben, mit Link zur amtlichen Quelle.",
    "lede": "Frag nach einer Regel an deinem Ort, zum Beispiel zu Leine, Hundesteuer oder Hundekot. Die Antwort kommt Wort für Wort aus den geprüften Angaben dieser Seite, mit Link zur amtlichen Quelle.",
    "label": "Deine Frage", "beispiel": "Muss mein Hund in Worben an die Leine?", "senden": "Fragen",
    "beispiele_h": "Zum Beispiel",
    "beispiele": ["Muss mein Hund in Worben an die Leine?", "Was kostet die Hundesteuer in Vezia?",
                  "Hundekot Winterthur", "Brauche ich im Kanton Zürich einen Hundekurs?"],
    "verlauf": "Fragen und Antworten", "du": "Du fragst", "wir": "Antwort",
    "hinweis": "Es antwortet kein Sprachmodell. Die Seite sucht in deiner Frage einen Ort und ein Thema und zeigt die passenden geprüften Angaben unverändert. Massgebend ist die amtliche Quelle. Deine Frage verlässt den Browser nicht.",
    "lade": "Die Angaben werden geladen.",
    "fehler": "Die Angaben lassen sich gerade nicht laden. Versuch es später noch einmal oder nutze die Suche.",
    "ort_fehlt": "Für welchen Ort? Nenne eine Gemeinde, eine Postleitzahl oder einen Kanton, zum Beispiel «{beispiel}».",
    "je_ort": "Das ist je nach Kanton und Gemeinde verschieden.",
    "thema_link": "Alle Kantone im Vergleich: {name}",
    "nichts": "Dazu finde ich in den geprüften Angaben nichts. Nenne einen Ort und ein Thema, zum Beispiel «Hundesteuer Lyss», oder nutze die Suche.",
    "zur_suche": "Zur Suche",
    "ohne_thema": "Das gilt {in_ort}. Frag nach einem Thema, zum Beispiel Leine oder Hundesteuer.",
    "keine_seite": "Für {ort} gibt es keine eigenen Angaben. Es gilt, was der Kanton regelt. Die Gemeinde kann zusätzliche Regeln haben.",
    "lokal_nichts": "Zu diesem Thema steht bei {ort} keine lokale Regel.",
    "im_kanton": "Dazu {im}:",
    "bund": "Dazu die Regeln des Bundes:",
    "keine_angabe": "Zu diesem Thema gibt es hier keine geprüfte Angabe.",
    "zur_seite": "Zur Seite {name}",
    "quelle": "Quelle:",
    "kontext": "Ort aus deiner letzten Frage: {ort}.",
    "mehrdeutig": "Mehrere Gemeinden passen dazu. Gemeint ist hier {ort}, {kt}. Nenne sonst den Kanton dazu, zum Beispiel «Wald ZH».",
    "mic": "Frage sprechen", "mic_stop": "Aufnahme beenden", "hoert": "Sprich jetzt. Die Aufnahme endet von selbst.",
    "mic_h": "Bevor du sprichst",
    "mic_text": "Die Spracheingabe nutzt die Spracherkennung deines Browsers. Dafür schickt der Browser die Aufnahme meist an einen Dienst seines Herstellers, in Chrome an Google. Gassi-Kompass selbst erhält und speichert nichts davon. Du kannst die Frage auch eintippen.",
    "mic_ja": "Einverstanden, aufnehmen", "mic_nein": "Lieber tippen",
    "mic_fehler": "Die Spracheingabe hat nicht geklappt. Tippe deine Frage bitte ein.",
    "mic_verboten": "Der Browser hat das Mikrofon nicht freigegeben. Tippe deine Frage bitte ein.",
    "themen": {"leine": "Leine", "wald": "Leine im Wald", "freilauf": "Freilauf", "zutritt": "Zutritt",
               "steuer": "Hundesteuer", "anmeldung": "Anmeldung", "kot": "Hundekot", "bussen": "Bussen",
               "haft": "Haftpflicht", "kurs": "Kurs", "rassen": "Rassen", "maulkorb": "Maulkorb",
               "vermisst": "Hund vermisst oder gefunden", "gewerbe": "Hunde als Beruf", "laerm": "Lärm",
               "wild": "Wild und Weiden", "aufgabe": "Hunde mit besonderer Aufgabe", "reisen": "Reisen",
               "umzug": "Umzug"},
    "kachel": "Schreib oder sprich deine Frage, die Seite zeigt die passende Regel mit Quelle.",
}
TEXTE["fr"]["frage"] = {
    "kontext_thema": "Thème repris de votre dernière question : {thema}.",
    "mehr_karten": "D'autres indications sur ce thème figurent sur la page.",
    "start_link": "Plutôt poser une question",
    "ersatz": "Il n'y a pas d'indication propre sur « {thema} ». Thème voisin : « {verwandt} ».",
    "pfad": "Poser une question",
    "h1": "Posez votre question",
    "titel": "Posez votre question : règles pour chiens dans votre commune | Gassi-Kompass",
    "beschr": "Posez une question sur la laisse, l'impôt sur les chiens, l'annonce, les crottes ou les amendes dans votre commune. La réponse vient des indications vérifiées, avec un lien vers la source officielle.",
    "lede": "Demandez une règle dans votre commune, par exemple sur la laisse, l'impôt sur les chiens ou les crottes. La réponse reprend mot pour mot les indications vérifiées de ce site, avec un lien vers la source officielle.",
    "label": "Votre question", "beispiel": "Mon chien doit-il être en laisse à Lausanne ?", "senden": "Demander",
    "beispiele_h": "Par exemple",
    "beispiele": ["Mon chien doit-il être en laisse à Lausanne ?", "Combien coûte l'impôt sur les chiens à Genève ?",
                  "Crottes de chien Neuchâtel", "Faut-il une assurance dans le canton de Vaud ?"],
    "verlauf": "Questions et réponses", "du": "Votre question", "wir": "Réponse",
    "hinweis": "Aucun modèle de langage ne répond. Le site cherche un lieu et un thème dans votre question et affiche les indications vérifiées correspondantes sans les modifier. La source officielle fait foi. Votre question ne quitte pas le navigateur.",
    "lade": "Chargement des indications.",
    "fehler": "Les indications ne peuvent pas être chargées pour le moment. Réessayez plus tard ou utilisez la recherche.",
    "ort_fehlt": "Pour quel lieu ? Indiquez une commune, un numéro postal ou un canton, par exemple « {beispiel} ».",
    "je_ort": "Cela varie selon le canton et la commune.",
    "thema_link": "Tous les cantons comparés : {name}",
    "nichts": "Je ne trouve rien à ce sujet dans les indications vérifiées. Indiquez un lieu et un thème, par exemple « impôt chiens Lausanne », ou utilisez la recherche.",
    "zur_suche": "Vers la recherche",
    "ohne_thema": "Voici ce qui s'applique {in_ort}. Demandez un thème, par exemple la laisse ou l'impôt sur les chiens.",
    "keine_seite": "Il n'y a pas d'indications propres pour {ort}. Les règles du canton s'appliquent. La commune peut avoir des règles supplémentaires.",
    "lokal_nichts": "Aucune règle locale sur ce thème pour {ort}.",
    "im_kanton": "À ce sujet {im} :",
    "bund": "À ce sujet, les règles de la Confédération :",
    "keine_angabe": "Il n'y a ici aucune indication vérifiée sur ce thème.",
    "zur_seite": "Vers la page {name}",
    "quelle": "Source :",
    "kontext": "Lieu repris de votre dernière question : {ort}.",
    "mehrdeutig": "Plusieurs communes correspondent. Il s'agit ici de {ort}, {kt}. Sinon, ajoutez le canton, par exemple « Corcelles BE ».",
    "mic": "Poser la question à voix haute", "mic_stop": "Arrêter l'enregistrement",
    "hoert": "Parlez maintenant. L'enregistrement s'arrête tout seul.",
    "mic_h": "Avant de parler",
    "mic_text": "La saisie vocale utilise la reconnaissance vocale de votre navigateur. Pour cela, le navigateur envoie le plus souvent l'enregistrement à un service de son fabricant, à Google dans Chrome. Gassi-Kompass ne reçoit et n'enregistre rien. Vous pouvez aussi taper votre question.",
    "mic_ja": "D'accord, enregistrer", "mic_nein": "Plutôt taper",
    "mic_fehler": "La saisie vocale n'a pas fonctionné. Veuillez taper votre question.",
    "mic_verboten": "Le navigateur n'a pas autorisé le micro. Veuillez taper votre question.",
    "themen": {"leine": "Laisse", "wald": "Laisse en forêt", "freilauf": "Espaces de liberté", "zutritt": "Accès",
               "steuer": "Impôt sur les chiens", "anmeldung": "Annonce", "kot": "Crottes de chien", "bussen": "Amendes",
               "haft": "Responsabilité civile", "kurs": "Cours", "rassen": "Races", "maulkorb": "Muselière",
               "vermisst": "Chien perdu ou trouvé", "gewerbe": "Chiens et profession", "laerm": "Bruit",
               "wild": "Faune et pâturages", "aufgabe": "Chiens avec une tâche particulière", "reisen": "Voyages",
               "umzug": "Déménagement"},
    "kachel": "Écrivez ou dites votre question, le site affiche la règle correspondante avec sa source.",
}
TEXTE["it"]["frage"] = {
    "kontext_thema": "Tema ripreso dalla tua ultima domanda: {thema}.",
    "mehr_karten": "Altre indicazioni su questo tema sono sulla pagina.",
    "start_link": "Preferisci fare una domanda",
    "ersatz": "Non c'è un'indicazione propria su «{thema}». Tema affine: «{verwandt}».",
    "pfad": "Fai una domanda",
    "h1": "Chiedi al Gassi-Kompass",
    "titel": "Chiedi al Gassi-Kompass: regole per cani nel tuo Comune | Gassi-Kompass",
    "beschr": "Fai una domanda su guinzaglio, imposta sui cani, notifica, escrementi o multe nel tuo Comune. La risposta viene dalle indicazioni verificate, con il link alla fonte ufficiale.",
    "lede": "Chiedi una regola nel tuo Comune, per esempio su guinzaglio, imposta sui cani o escrementi. La risposta riprende parola per parola le indicazioni verificate di questo sito, con il link alla fonte ufficiale.",
    "label": "La tua domanda", "beispiel": "Il mio cane deve stare al guinzaglio a Lugano?", "senden": "Chiedi",
    "beispiele_h": "Per esempio",
    "beispiele": ["Il mio cane deve stare al guinzaglio a Lugano?", "Quanto costa l'imposta sui cani a Vezia?",
                  "Escrementi Bellinzona", "Serve un corso nel Cantone Ticino?"],
    "verlauf": "Domande e risposte", "du": "La tua domanda", "wir": "Risposta",
    "hinweis": "Non risponde un modello linguistico. Il sito cerca nella tua domanda un luogo e un tema e mostra senza modifiche le indicazioni verificate corrispondenti. Fa fede la fonte ufficiale. La tua domanda non lascia il browser.",
    "lade": "Caricamento delle indicazioni.",
    "fehler": "Le indicazioni non si possono caricare in questo momento. Riprova più tardi o usa la ricerca.",
    "ort_fehlt": "Per quale luogo? Indica un Comune, un numero postale o un Cantone, per esempio «{beispiel}».",
    "je_ort": "Dipende dal Cantone e dal Comune.",
    "thema_link": "Tutti i Cantoni a confronto: {name}",
    "nichts": "Non trovo nulla su questo nelle indicazioni verificate. Indica un luogo e un tema, per esempio «imposta cani Lugano», oppure usa la ricerca.",
    "zur_suche": "Alla ricerca",
    "ohne_thema": "Ecco cosa vale {in_ort}. Chiedi un tema, per esempio guinzaglio o imposta sui cani.",
    "keine_seite": "Per {ort} non ci sono indicazioni proprie. Valgono le regole del Cantone. Il Comune può avere regole supplementari.",
    "lokal_nichts": "Su questo tema non c'è una regola locale per {ort}.",
    "im_kanton": "In merito {im}:",
    "bund": "In merito, le regole della Confederazione:",
    "keine_angabe": "Su questo tema non c'è qui un'indicazione verificata.",
    "zur_seite": "Alla pagina {name}",
    "quelle": "Fonte:",
    "kontext": "Luogo ripreso dalla tua ultima domanda: {ort}.",
    "mehrdeutig": "Corrispondono più Comuni. Qui si intende {ort}, {kt}. Altrimenti aggiungi il Cantone, per esempio «Wald ZH».",
    "mic": "Fai la domanda a voce", "mic_stop": "Ferma la registrazione",
    "hoert": "Parla ora. La registrazione si ferma da sola.",
    "mic_h": "Prima di parlare",
    "mic_text": "L'immissione vocale usa il riconoscimento vocale del tuo browser. Per questo il browser invia di solito la registrazione a un servizio del suo produttore, a Google in Chrome. Gassi-Kompass non riceve e non salva nulla. Puoi anche scrivere la domanda.",
    "mic_ja": "D'accordo, registra", "mic_nein": "Preferisco scrivere",
    "mic_fehler": "L'immissione vocale non ha funzionato. Scrivi la tua domanda, per favore.",
    "mic_verboten": "Il browser non ha autorizzato il microfono. Scrivi la tua domanda, per favore.",
    "themen": {"leine": "Guinzaglio", "wald": "Guinzaglio nel bosco", "freilauf": "Aree di svago", "zutritt": "Accesso",
               "steuer": "Imposta sui cani", "anmeldung": "Notifica", "kot": "Escrementi", "bussen": "Multe",
               "haft": "Responsabilità civile", "kurs": "Corso", "rassen": "Razze", "maulkorb": "Museruola",
               "vermisst": "Cane smarrito o trovato", "gewerbe": "Cani e professione", "laerm": "Rumore",
               "wild": "Selvaggina e pascoli", "aufgabe": "Cani con un compito particolare", "reisen": "Viaggi",
               "umzug": "Trasloco"},
    "kachel": "Scrivi o di' la tua domanda, il sito mostra la regola corrispondente con la fonte.",
}
TEXTE["en"]["frage"] = {
    "kontext_thema": "Topic taken from your last question: {thema}.",
    "mehr_karten": "More matching information is on the page.",
    "start_link": "Rather ask a question",
    "ersatz": "There is no separate information on “{thema}”. Related topic: “{verwandt}”.",
    "pfad": "Ask a question",
    "h1": "Ask Gassi-Kompass",
    "titel": "Ask Gassi-Kompass: dog rules for your place | Gassi-Kompass",
    "beschr": "Ask about the leash, dog tax, registration, dog mess or fines where you live. The answer comes from the checked information, with a link to the official source.",
    "lede": "Ask about a rule where you live, for example the leash, dog tax or dog mess. The answer repeats the checked information of this site word for word, with a link to the official source.",
    "label": "Your question", "beispiel": "Does my dog need a leash in Zurich?", "senden": "Ask",
    "beispiele_h": "For example",
    "beispiele": ["Does my dog need a leash in Zurich?", "How much is the dog tax in Bern?", "Dog mess Basel",
                  "Do I need insurance in Geneva?"],
    "verlauf": "Questions and answers", "du": "You asked", "wir": "Answer",
    "hinweis": "No language model answers. The site looks for a place and a topic in your question and shows the matching checked information unchanged. The official source applies. Your question does not leave the browser.",
    "lade": "Loading the information.",
    "fehler": "The information cannot be loaded right now. Try again later or use the search.",
    "ort_fehlt": "For which place? Name a municipality, a postcode or a canton, for example “{beispiel}”.",
    "je_ort": "This differs from canton to canton and from municipality to municipality.",
    "thema_link": "All cantons compared: {name}",
    "nichts": "I cannot find anything on this in the checked information. Name a place and a topic, for example “dog tax Lyss”, or use the search.",
    "zur_suche": "Go to the search",
    "ohne_thema": "This applies {in_ort}. Ask about a topic, for example the leash or dog tax.",
    "keine_seite": "There is no separate information for {ort}. The rules of the canton apply. The municipality may have additional rules.",
    "lokal_nichts": "There is no local rule on this topic for {ort}.",
    "im_kanton": "On this {im}:",
    "bund": "On this, the federal rules:",
    "keine_angabe": "There is no checked information on this topic here.",
    "zur_seite": "Go to the page {name}",
    "quelle": "Source:",
    "kontext": "Place taken from your last question: {ort}.",
    "mehrdeutig": "Several municipalities match. This answer is for {ort}, {kt}. Otherwise add the canton, for example “Wald ZH”.",
    "mic": "Speak your question", "mic_stop": "Stop recording", "hoert": "Speak now. Recording stops by itself.",
    "mic_h": "Before you speak",
    "mic_text": "Voice input uses your browser's speech recognition. For this, the browser usually sends the recording to a service of its maker, to Google in Chrome. Gassi-Kompass itself receives and stores nothing. You can also type your question.",
    "mic_ja": "OK, start recording", "mic_nein": "I'd rather type",
    "mic_fehler": "Voice input did not work. Please type your question.",
    "mic_verboten": "The browser did not allow the microphone. Please type your question.",
    "themen": {"leine": "Leash", "wald": "Leash in the forest", "freilauf": "Off-leash areas", "zutritt": "Access",
               "steuer": "Dog tax", "anmeldung": "Registration", "kot": "Dog mess", "bussen": "Fines",
               "haft": "Liability insurance", "kurs": "Course", "rassen": "Breeds", "maulkorb": "Muzzle",
               "vermisst": "Dog lost or found", "gewerbe": "Dogs as a profession", "laerm": "Noise",
               "wild": "Wildlife and pastures", "aufgabe": "Dogs with a special task", "reisen": "Travel",
               "umzug": "Moving"},
    "kachel": "Type or say your question, the site shows the matching rule with its source.",
}


def frage_da(lang=None):
    """Gibt es die Seite /frage/ in dieser Sprache? Wie der Vergleich: sobald es dort Kantone gibt."""
    return bool(W[lang or LANG]["k"])


def frage_link():
    """Startseite: Link auf «Frage stellen» direkt unter dem Suchfeld."""
    if not frage_da():
        return ""
    return f'<p class="fr-start"><a class="text-link" href="{frage_pfad()}">{e(S["frage"]["start_link"])}</a></p>'


def frage_fuss():
    """Fuss jeder Seite: Link auf «Frage stellen» nach «Ort oder Stichwort suchen»."""
    return f'<a href="{frage_pfad()}">{e(S["frage"]["pfad"])}</a>' if frage_da() else ""


def frage_pfad():
    return f"{PRAEFIX[LANG]}/frage/"


def fr_titel_themen(titel):
    t = such_norm(titel)
    return sorted({tid for tid, muster in FR_TITEL if re.search(muster, t)})


def frage_verzeichnis(Q):
    """assets/frage-<Sprache>.json: alle Karten der Kantone, Gemeinden und des Bundes dieser Sprache mit ihren Themen,
    Wort für Wort, dazu Kurzname und Adresse jeder Quelle. Kompakt als Listen:
    Karte [Themen, Titel, Wert, Text, [Quellen-Nr.], Anker auf der Seite]."""
    quellen, nr = [], {}

    def qn(keys):
        aus = []
        for key in keys:
            if key not in nr:
                nr[key] = len(quellen)
                quellen.append([Q[key]["kurz"], Q[key]["url"]])
            aus.append(nr[key])
        return aus

    def kt(c, themen, anker):
        return [themen, c["titel"], c.get("wert", ""), c["text"], qn(c["quellen"]), anker]

    def ue(d, art):
        aus = d.get("uebersetzt_aus")
        if not aus:
            return 0
        ziel = {"k": lambda: k_pfad(aus, d["id"]), "g": lambda: g_pfad(aus, d),
                "b": lambda: PRAEFIX[aus] + "/schweiz/"}[art]()
        return [S["ueb"][aus], S["ueb_link"][aus], ziel]

    kantone = {}
    for k in W[LANG]["k"]:
        w = wald_karte(k["wald"])
        karten = [[["wald", "leine"], S["neu_wald"], w["wert"], w["text"], qn(w["quellen"]), "wald"],
                  [["leine"], S["leine_h3"], "", "; ".join(k["leine"]["punkte"]) + ".", qn(k["leine"]["quellen"]), "leine"],
                  [["zutritt"], S["verbot_h3"], "",
                   " ".join(filter(None, [k["verbot"].get("einleitung", ""), "; ".join(k["verbot"]["punkte"]) + "."])),
                   qn(k["verbot"]["quellen"]), "leine"]]
        eigene = [["haft"], ["kurs"], ["anmeldung"], ["steuer"], ["rassen"], ["unterwegs"]]
        for i, c in enumerate(k["karten"]):
            th = list(eigene[i])
            text = such_norm(c["text"] + " " + c["wert"])
            if re.search(FR_TEXT_MAULKORB, text):
                th.append("maulkorb")
            if i == 5 and re.search(FR_TEXT_KOT, text):
                th.append("kot")
            karten.append(kt(c, th, KARTEN_ANKER[i]))
        if k.get("umzug"):
            karten.append([["umzug"], S["umzug"].format(name=k["name"], im=k["im"]).rstrip(" :"), "", k["umzug"]["text"],
                           qn(k["umzug"]["quellen"]), "umzug"])
        for feld in FELDER:
            if k.get(feld):
                f = k[feld]
                text = " ".join([f["text"]] + f.get("punkte", []))
                karten.append([[feld], S[feld + "_h2"].format(im=k["im"]), "", text, qn(f["quellen"]), feld])
        kantone[k["id"]] = [k["name"], k["im"], k_pfad(LANG, k["id"]), karten, ue(k, "k")]
    gemeinden = {}
    for g in W[LANG]["g"]:
        karten = []
        if g.get("freilaufzonen"):
            karten.append([["freilauf"], S["freilauf"], ", ".join(z["name"] for z in g["freilaufzonen"]),
                           " ".join(f'{z["name"]}: {z["text"]}' for z in g["freilaufzonen"]),
                           qn(g["freilaufzonen_quellen"]), "freilauf"])
        for i, c in enumerate(g["karten"]):
            th = fr_titel_themen(c["titel"])
            text = such_norm(c["text"])  # ein Thema, das nur im Text steht, zählt nach denen aus dem Titel
            if "kot" not in th and re.search(FR_TEXT_KOT, text):
                th.append("kot")
            if re.search(FR_TEXT_MAULKORB, text):
                th.append("maulkorb")
            karten.append(kt(c, th, f"lokal-{i + 1}"))
        gemeinden[g_pfad(LANG, g)] = [g["name"], g["kanton"], g["in_ort"], karten, ue(g, "g")]
    bund = None
    b = W[LANG].get("b")
    if b:
        ids = [c.get("id") or f"karte-{i + 1}" for i, c in enumerate(b["karten"])]
        karten = []
        for i, c in enumerate(b["karten"]):
            th = set(fr_titel_themen(c["titel"]))
            if c.get("id"):
                th.add(c["id"])
            karten.append(kt(c, sorted(th), ids[i]))
        bund = [bund_ziel()[1], karten, ue(b, "b")]
    themen = {}
    for tid, seite in FR_THEMEN:
        t = next((t for t in THEMEN if t["id"] == seite), None)
        link = [thema_pfad(seite), S["themen"][seite]["name"]] if t and thema_da(t) else 0
        if tid == "umzug" and vergleich_da():
            link = [vergleich_pfad(), S["vergleich"]["h1"]]
        themen[tid] = [S["frage"]["themen"][tid], link]
    daten = {"q": quellen, "t": themen, "o": [tid for tid, _ in FR_THEMEN], "w": FR_WOERTER[LANG],
             "stop": STOPPWOERTER[LANG] + FR_STOPP[LANG], "ersatz": FR_ERSATZ, "vor": FR_VOR_ORT[LANG], "artikel": FR_ARTIKEL[LANG], "vork": FR_VOR_KANTON, "und": FR_UND[LANG],
             "k": kantone, "g": gemeinden, "b": bund}
    return json.dumps(daten, ensure_ascii=False, separators=(",", ":"))


def seite_frage(Q):
    """Frage stellen: Feld, Mikrofon-Knopf, Beispiele und Verlauf. Ohne Skript: Titel, Einleitung und Link zur Suche."""
    f = S["frage"]
    start = PRAEFIX[LANG] + "/"
    pfad = frage_pfad()
    texte = {key: f[key] for key in ("lade", "fehler", "ort_fehlt", "je_ort", "thema_link", "nichts", "zur_suche",
                                     "ohne_thema", "keine_seite", "lokal_nichts", "im_kanton", "bund", "keine_angabe",
                                     "zur_seite", "quelle", "kontext", "mehrdeutig", "mic", "mic_stop", "hoert",
                                     "mic_fehler", "mic_verboten", "du", "wir", "beispiel", "ersatz", "kontext_thema", "mehr_karten")}
    texte["kt"] = S["suche"]["kt"]
    beispiele = "".join(f'<li><button type="button" class="fr-bsp" data-frage-bsp>{e(b)}</button></li>'
                        for b in f["beispiele"])
    inhalt = f"""<section class="hero"><!--KRUMEN-->
<h1>{e(f["h1"])}</h1>
<p class="lede">{e(f["lede"])}</p>
<div class="fr" data-frage data-lang="{LANG}" data-sprache="{HTMLLANG[LANG]}" data-start="{start}" data-texte="{e(json.dumps(texte, ensure_ascii=False))}" hidden>
<form class="fr-form" data-frage-form>
<label for="frage-feld">{e(f["label"])}</label>
<div class="fr-zeile">
<input id="frage-feld" type="text" autocomplete="off" enterkeyhint="send" maxlength="200" placeholder="{e(f["beispiel"])}" aria-describedby="frage-status">
<button type="button" class="fr-mic" data-frage-mic aria-pressed="false" aria-label="{e(f["mic"])}" title="{e(f["mic"])}" hidden><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="22" height="22"><path fill="currentColor" d="M12 15a3 3 0 0 0 3-3V6a3 3 0 1 0-6 0v6a3 3 0 0 0 3 3Zm5-3a5 5 0 0 1-10 0H5a7 7 0 0 0 6 6.92V21h2v-2.08A7 7 0 0 0 19 12h-2Z"/></svg></button>
<button type="submit" class="fr-senden">{e(f["senden"])}</button>
</div>
<p class="search-status" id="frage-status" role="status"></p>
</form>
<div class="fr-mic-hinweis" data-frage-mic-hinweis role="dialog" aria-labelledby="frage-mic-h" hidden>
<p class="such-h" id="frage-mic-h">{e(f["mic_h"])}</p>
<p>{e(f["mic_text"])}</p>
<p class="fr-knoepfe"><button type="button" class="fr-senden" data-frage-mic-ja>{e(f["mic_ja"])}</button>
<button type="button" class="fr-text" data-frage-mic-nein>{e(f["mic_nein"])}</button></p>
</div>
<div class="fr-bsp-box"><p class="such-h" id="frage-bsp-h">{e(f["beispiele_h"])}</p>
<ul class="fr-bsp-liste" aria-labelledby="frage-bsp-h">{beispiele}</ul></div>
<div class="fr-verlauf" data-frage-verlauf role="log" aria-label="{e(f["verlauf"])}"></div>
<p class="fr-hinweis">{e(f["hinweis"])}</p>
</div>
<noscript><p><a class="text-link" href="{start}">{e(f["zur_suche"])}</a></p></noscript>
</section>"""
    return seite(pfad, f["titel"], f["beschr"], inhalt, [(S["start"], start), (f["pfad"], pfad)],
                 None, [], Q, alt={l: PRAEFIX[l] + "/frage/" for l in SPRACHEN if frage_da(l)}, skripte=FR_SKRIPT)


def kanton_titel(kid):
    """Name des Kantons als Zwischenüberschrift: «Kanton Zürich», «Canton de Vaud», aus den Formen der Seiten."""
    return kantonsformen(LANG, kid)["name"]


def seite_404(Q):
    """Eine Fehlerseite für alle Sprachen: deutsch mit Suche, darunter je eine Zeile auf Französisch und
    Italienisch mit dem Link zur Startseite dieser Sprache."""
    nf = S["nf"]
    andere = "".join(f'<p lang="{HTMLLANG[l]}">{TEXTE[l]["nf"]["kurz"]} <a class="text-link" href="{pfad}" '
                     f'hreflang="{HTMLLANG[l]}">{TEXTE[l]["nf"]["start"]}</a></p>'
                     for l, pfad in startseiten().items() if l != LANG)
    inhalt = f"""<section class="hero">
<h1>{nf["h1"]}</h1>
<p class="lede">{nf["lede"]}</p>
{suche()}
<p><a class="text-link" href="/">{nf["start"]}</a></p>
<div class="other-lang">{andere}</div>
</section>"""
    return seite("/404.html", nf["titel"], nf["kurz"], inhalt, None, None, [], Q, index=False)


# ---------------------------------------------------------------------- Bauen

def inhalt_summe(titel, beschr, inhalt, benutzt, Q):
    """Prüfsumme über das, was an einer Seite zählt: Titel, Beschreibung, Text und Linkziele des Inhalts und die
    Quellen im Fuss. Kopf, Fuss, Navigation und Auszeichnung zählen nicht: Eine neue Klasse oder ein neuer Link im
    Fuss aller Seiten ist keine Änderung der Seite. Daraus entsteht <lastmod> in der Sitemap."""
    inhalt = re.sub(r"<use [^>]*>", "", inhalt)  # Punktkarte: Schmuck, keine Änderung der Seite
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", inhalt))).strip()
    ziele = " ".join(re.findall(r'href="([^"]*)"', inhalt))
    quellen = " ".join(Q[key]["url"] + " " + Q[key]["lang"] for key in benutzt)
    roh = "\n".join((titel, beschr, text, ziele, quellen))
    return hashlib.sha256(roh.encode("utf-8")).hexdigest()[:12]


def lastmod_lesen():
    """{Adresse: [(Prüfsumme, Tag), ...]} aus data/lastmod.json. Gelesen wird Zeile für Zeile: Stehen nach einem
    Konflikt beim Zusammenführen beide Fassungen untereinander, bleibt die Datei brauchbar, und der nächste Bau
    schreibt sie wieder sauber."""
    alt = {}
    if LASTMOD.exists():
        for zeile in LASTMOD.read_text("utf-8").splitlines():
            m = re.match(r'\s*"([^"]+)":\s*\["([0-9a-f]+)",\s*"(\d{4}-\d{2}-\d{2})"\]', zeile)
            if m:
                alt.setdefault(m.group(1), []).append((m.group(2), m.group(3)))
    return alt


def lastmod_stand(pfade):
    """Tag der letzten Änderung je Adresse, für <lastmod> der Sitemap. Google und Bing nutzen den Wert nur, wenn er
    stimmt: Darum zählt nicht das Prüfdatum, sondern ob sich Titel, Beschreibung, Text, Links oder Quellen der Seite
    seit dem letzten Bau geändert haben (inhalt_summe()). Unverändert: Der Tag bleibt. Geändert oder neu: heute.
    Der Stand liegt in data/lastmod.json und gehört in jeden Commit. GK_HEUTE setzt den Tag für Proben."""
    alt, tag = lastmod_lesen(), os.environ.get("GK_HEUTE") or heute().isoformat()
    neu = {}
    for pfad in pfade:
        gleich = [d for s, d in alt.get(pfad, []) if s == SUMMEN[pfad]]
        neu[pfad] = (SUMMEN[pfad], min(gleich) if gleich else tag)
    zeilen = ",\n".join(f'{json.dumps(pfad)}: ["{s}", "{d}"]' for pfad, (s, d) in sorted(neu.items()))
    LASTMOD.write_text("{\n" + zeilen + "\n}\n", "utf-8")
    return {pfad: d for pfad, (s, d) in neu.items()}


def schreibe(rel, text):
    ziel = ROOT / rel.lstrip("/")
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(text, "utf-8")


def baue(Q, orte):
    for ordner in ROOT.iterdir():
        if ordner.is_dir() and (ordner / MARKE).exists():
            shutil.rmtree(ordner)
    ch_svg = ch_vorbereiten(orte)
    ZITIERT.clear()
    SUMMEN.clear()
    urls = []
    for lang in SPRACHEN:
        kantone, gemeinden, bund = W[lang]["k"], W[lang]["g"], W[lang].get("b")
        if lang != "de" and not kantone:
            continue  # Seiten in einer Sprache erst ab dem ersten Kanton in dieser Sprache
        sprache(lang)
        start = PRAEFIX[lang] + "/"
        nach_id = {k["id"]: k for k in kantone}
        aeltester = min(k["geprueft"] for k in kantone)
        such = []

        def mit_suche(pfad, art, text):
            such.append(such_eintrag(pfad, art, text))
            return text
        urls.append((start, min([aeltester] + ([bund["geprueft"]] if bund else []))))
        urls.append((f"{start}ueber/", None))
        schreibe(f"{start}index.html", seite_start(Q))
        schreibe(f"{start}ueber/index.html", mit_suche(f"{start}ueber/", "ueber", seite_ueber(Q)))
        if bund:
            urls.append((f"{start}schweiz/", bund["geprueft"]))
            schreibe(f"{start}schweiz/index.html", mit_suche(f"{start}schweiz/", "bund", seite_schweiz(Q)))
        for t in themen_da():  # ein ruhendes Thema hat in dieser Sprache keine Seite
            schreibe(f'{start}thema/{t["id"]}/index.html', mit_suche(f'{start}thema/{t["id"]}/', "thema", seite_thema(t, Q)))
            urls.append((f'{start}thema/{t["id"]}/', aeltester))
        sprache(lang)
        schreibe(f"{start}thema/index.html", seite_themen(Q))  # Übersicht der Themenseiten (vorher 404)
        urls.append((f"{start}thema/", aeltester))
        schreibe(f"{start}gemeinden/index.html", seite_gemeinden(Q))  # alle Gemeinden von A bis Z
        urls.append((f"{start}gemeinden/", aeltester))
        if lang == "de":
            schreibe(f"gemeinden/{MARKE}", "")
        if vergleich_da(lang):  # Zwei Kantone vergleichen: erst ab zwei Kantonen in dieser Sprache
            schreibe(f"{start}vergleich/index.html", mit_suche(f"{start}vergleich/", "ueber", seite_vergleich(Q)))
            urls.append((f"{start}vergleich/", aeltester))
            if lang == "de":
                schreibe(f"vergleich/{MARKE}", "")
        if gk_da(lang):  # Gassi-Karte der Schweiz: Seite und Daten dieser Sprache
            schreibe(f"{start}karte/index.html", mit_suche(f"{start}karte/", "ueber", seite_gassikarte(Q)))
            schreibe(f"{start}karte/daten.json", gk_daten())
            urls.append((f"{start}karte/", aeltester))
            if lang == "de":
                schreibe(f"karte/{MARKE}", "")
        if frage_da(lang):  # Frage stellen: Seite und Verzeichnis der Karten dieser Sprache
            schreibe(f"{start}frage/index.html", seite_frage(Q))
            schreibe(f"assets/frage-{lang}.json", frage_verzeichnis(Q))
            urls.append((f"{start}frage/", None))
            if lang == "de":
                schreibe(f"frage/{MARKE}", "")
        if lang == "de":
            schreibe("404.html", seite_404(Q))
            for ordner in ("ueber", "schweiz", "thema", "quellen"):
                schreibe(f"{ordner}/{MARKE}", "")
        else:
            schreibe(f"{start}{MARKE}", "")  # der ganze Sprachordner wird beim Neubau ersetzt
        for k in kantone:
            schreibe(f'{k_pfad(lang, k["id"])}index.html', mit_suche(k_pfad(lang, k["id"]), "kanton", seite_kanton(k, Q)))
            if lang == "de":
                schreibe(f'{k["id"]}/{MARKE}', "")
            urls.append((k_pfad(lang, k["id"]), k["geprueft"]))
        for g in gemeinden:
            k = nach_id[g["kanton"]]
            schreibe(f"{g_pfad(lang, g)}index.html", mit_suche(g_pfad(lang, g), "gemeinde", seite_gemeinde(g, k, Q)))
            urls.append((g_pfad(lang, g), min(g["geprueft"], k["geprueft"])))
            geo = karten_geo(g)
            if geo:
                schreibe(f"{karte_pfad(lang, g)}index.html", seite_karte(g, k, geo, Q))
                urls.append((karte_pfad(lang, g), geo["abgerufen"]))
        # Zuletzt: Das Quellenverzeichnis braucht die Quellen aller anderen Seiten dieser Sprache (ZITIERT).
        schreibe(f"{start}quellen/index.html", mit_suche(f"{start}quellen/", "ueber", seite_quellen(Q)))
        urls.append((f"{start}quellen/", None))
        schreibe(f"assets/suche-{lang}.json", such_verzeichnis(lang, such))
    sprache("de")
    for name, geo in GEO.items():  # die Flächen einmal für alle Sprachen, unter der deutschen Adresse
        kt, _, gid = name.partition("-")
        schreibe(f"{kt}/{gid}/karte/zonen.json",
                 json.dumps({"stand": geo["stand"], "zonen": geo["zonen"]}, ensure_ascii=False, separators=(",", ":")))
    index, koord = ortsindex(orte)
    schreibe("assets/orte.json", index)
    schreibe("assets/orte-koord.json", koord)
    schreibe("assets/schweiz.svg", ch_svg)
    geaendert = lastmod_stand([pfad for pfad, _ in urls])
    eintraege = "".join(f"  <url><loc>{SITE}{pfad}</loc><lastmod>{geaendert[pfad]}</lastmod></url>\n" for pfad, _ in urls)
    schreibe("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + eintraege + "</urlset>\n")
    schreibe("robots.txt", "User-agent: *\nAllow: /\nDisallow: /data/\nDisallow: /build.py\n"
             "Disallow: /tests/\nDisallow: /tools/\nDisallow: /graphify-out/\nDisallow: /.claude/\nDisallow: /handbuch/\nDisallow: /backlog/\nDisallow: /changelog/\nDisallow: /CLAUDE.md\nDisallow: /BACKLOG.md\nDisallow: /CHANGELOG.md\nDisallow: /README.md\n\n"
             f"Sitemap: {SITE}/sitemap.xml\n")
    return len(urls)


def main():
    if "--pruefsumme" in sys.argv:
        dateien = [a for a in sys.argv[1:] if not a.startswith("--")]
        for a in dateien:
            print(pruefsumme(json.loads(Path(a).read_text("utf-8"))), a)
        if not dateien:
            print("Aufruf: python3 build.py --pruefsumme data/kantone/zh.json")
        return 0 if dateien else 1
    quellen, welt, bund, orte = lade()
    fehler = pruefe(quellen, welt, bund, orte)
    GEO.update(lade_geo(quellen, welt, fehler))
    fehler += rassensuche_pruefe(welt)
    fehler += partner_pruefe(welt)
    if fehler:
        print(f"FEHLER ({len(fehler)}). Nichts wurde geschrieben:")
        for f in fehler:
            print("  -", f)
        return 1
    W.update(welt)
    if "--partner-probe" in sys.argv:  # nur für tests/seiten.js: Seiten im Speicher, nichts wird geschrieben
        print(json.dumps(partner_probe(quellen, orte), ensure_ascii=False))
        return 0
    benutzt = set()

    def sammle(obj):
        if isinstance(obj, dict):
            for key, wert in obj.items():
                if key.endswith("quellen") and isinstance(wert, list):
                    benutzt.update(wert)
                else:
                    sammle(wert)
        elif isinstance(obj, list):
            for wert in obj:
                sammle(wert)

    sammle({l: {art: [{k: v for k, v in d.items() if not k.startswith("_")} for d in welt[l][art]]
                    for art in ("k", "g")} | {"b": welt[l]["b"]} for l in SPRACHEN})
    benutzt.add("ch_swisstopo_orte")  # steht auf der Seite «Über diese Seite»
    benutzt.add("ch_bafu_wrz")  # steht auf der Gassi-Karte (/karte/)
    benutzt.update(q for *_, qs in GK_EBENEN for q in qs)  # Ebenen der Gassi-Karte
    benutzt.update(geo["quelle"] for geo in GEO.values())
    ZAHLEN["quellen"] = len(benutzt & set(quellen))
    unbenutzt = sorted(set(quellen) - benutzt)
    if unbenutzt:
        print("Hinweis: unbenutzte Quellen:", ", ".join(unbenutzt))
    # Ein Kanton oder eine Gemeinde zählt einmal, auch mit Seiten in zwei Sprachen.
    kantone = len(erfasste())
    gemeinden = len({g["bfs"] for l in SPRACHEN for g in welt[l]["g"]})

    def je_sprache(l):
        k, g = welt[l]["k"], welt[l]["g"]
        uk, ug = (sum(1 for d in x if "uebersetzt_aus" in d) for x in (k, g))
        return (f"{l}: {len(k)} Kantone und {len(g)} Gemeinden"
                + (f", davon {uk} und {ug} übersetzt" if uk or ug else ""))

    je = "; ".join(je_sprache(l) for l in SPRACHEN)
    offen = fehlende(welt)
    veraltet = sum(1 for z in offen if z[0] == "veraltet")
    if "--fehlend" in sys.argv:
        for stand, _, l, ziel, aus, original, summe in offen:
            print(f"{stand:<9}{l}  {ziel}  aus {aus}: {original}  Prüfsumme {summe}")
        print(f"{len(offen) - veraltet} Übersetzungen fehlen, {veraltet} sind veraltet." if offen
              else "Alle Übersetzungen sind da und aktuell.")
        return 0
    if "--check" in sys.argv:
        print(f"Daten in Ordnung: {kantone} Kantone, {gemeinden} Gemeinden, {len(quellen)} Quellen ({je}). "
              f"Übersetzungen: {len(offen) - veraltet} fehlen, {veraltet} veraltet. Karten der Hundezonen: {len(GEO)}.")
        return 0
    anzahl = baue(quellen, orte)
    print(f"Gebaut: {anzahl} Seiten ({kantone} Kantone, {gemeinden} Gemeinden, {len(quellen)} Quellen; {je}). "
          f"Ortssuche: {len(orte['gemeinden'])} Gemeinden, {len(orte['orte'])} Orte mit Postleitzahl.")
    return 0


if __name__ == "__main__":
    try:  # «python3 build.py --fehlend | head» soll ohne Fehlermeldung enden
        import signal
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    except (ImportError, AttributeError, ValueError):
        pass
    sys.exit(main())
