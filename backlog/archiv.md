# Ausbauliste, Archiv

Abgehakte Punkte aus `BACKLOG.md` und den Dateien unter `backlog/`. Entsteht mit `python3 tools/archiv.py`. Nicht ganz lesen: mit grep suchen.

## Archiviert am 2026-11-27, von Hand

### BACKLOG.md, Kette

Die «Kette Übersetzungen» (von Joss am 18. November 2026 um 11:55 Uhr freigegeben, höchstens 8 Glieder) ist mit Glied 7 am 18. November 2026 erledigt: Alle 26 Kantone und 45 Gemeinden gibt es auf Deutsch, Französisch und Italienisch, `python3 build.py --fehlend` meldet nichts mehr.

- [x] a) Übersetzungen der Kantone (erledigt mit Glied 4 am 18.11.2026)
- [x] b) Übersetzungen der Gemeinden (erledigt mit Glied 7 am 18.11.2026)

Was die Glieder in Originalfassungen bemerkt haben, steht in `CHANGELOG.md` unter «Aufgefallen» und gehört in die nächste Nachprüfung.

## Archiviert am 2026-11-27

### BACKLOG.md, 1. Deutschsprachige Kantone

- [x] Aargau (`ag`), 2026-11-17
- [x] St. Gallen (`sg`), 2026-11-17, mit Stadt St. Gallen
- [x] Basel-Stadt (`bs`), 2026-11-17, mit Stadt Basel
- [x] Basel-Landschaft (`bl`), 2026-11-17, mit Allschwil
- [x] Thurgau (`tg`), 2026-11-17, mit Stadt Frauenfeld
- [x] Solothurn (`so`), 2026-11-17, mit Stadt Olten
- [x] Graubünden (`gr`), 2026-11-18, mit Stadt Chur
- [x] Schwyz (`sz`), 2026-11-17, mit Bezirk Küssnacht
- [x] Zug (`zg`), 2026-11-18, ohne Gemeinde (Stadt Zug zurückgestellt)
- [x] Schaffhausen (`sh`), 2026-11-18, mit Stadt Schaffhausen
- [x] Appenzell Ausserrhoden (`ar`), 2026-11-18, ohne Gemeinde (Herisau zurückgestellt)
- [x] Nidwalden (`nw`), 2026-11-18, ohne Gemeinde (Stans zurückgestellt)
- [x] Glarus (`gl`), 2026-11-18, mit Gemeinde Glarus
- [x] Obwalden (`ow`), 2026-11-18, mit Gemeinde Sarnen. Haftpflicht steht weder im Hundegesetz (GDB 818.3, Stand 2007) noch im Veterinärgesetz. Der Nachtrag zum Veterinärgesetz (Art. 26, Massnahmen bei Hunden) ist seit 1. Dezember 2024 in Kraft.
- [x] Uri (`ur`), 2026-11-18, mit Gemeinde Silenen (Altdorf zurückgestellt)
- [x] Appenzell Innerrhoden (`ai`), 2026-11-17, ohne Gemeinde (Bezirk Appenzell zurückgestellt)

### BACKLOG.md, 2. Französisch und Italienisch

- [x] Waadt (`vd`), französisch, 2026-11-18, mit Lausanne (`/fr-ch/vd/`)
- [x] Genf (`ge`), französisch, 2026-11-18, mit Ville de Genève (`/fr-ch/ge/`)
- [x] Wallis (`vs`), französisch und deutsch, 2026-11-18, mit Ville de Sion französisch und Brig-Glis deutsch (`/vs/`, `/fr-ch/vs/`)
- [x] Freiburg (`fr`), französisch und deutsch, 2026-11-18, mit Ville de Fribourg französisch (`/fr/`, `/fr-ch/fr/`)
- [x] Tessin (`ti`), italienisch, 2026-11-18, mit Città di Lugano (`/it-ch/ti/`)
- [x] Neuenburg (`ne`), französisch, 2026-11-18, mit Ville de Neuchâtel (`/fr-ch/ne/`)
- [x] Jura (`ju`), französisch, 2026-11-18, ohne Gemeinde (Delémont zurückgestellt) (`/fr-ch/ju/`)
- [x] Bern (`be`), französische Fassung des Kantons, 2026-11-18 (`/fr-ch/be/`). Biel/Bienne französisch steht in Abschnitt 3.
- [x] Graubünden (`gr`), italienische Fassung, 2026-11-18, ohne Gemeinde (`/it-ch/gr/`)

### BACKLOG.md, Tote Links

- [x] `ai_vob` (Kanton Appenzell Innerrhoden), 2026-11-20: ersetzt durch den Anhang 1 der VOB im Stand 31. März 2025 (`ai.clex.ch/api/annex_document_dictionaries/2903`). Beträge unverändert (CHF 50 und CHF 100). Die Adresse ist wieder ein Dateipfad der Gesetzessammlung: Die nächste Link-Prüfung zeigt, ob sie hält.
- [x] `ar_brosch` (Kanton Appenzell Ausserrhoden), 2026-11-19: ersetzt durch die Broschüre Version 02/2025 (`…/Informationsbroschuere_zur_Hundehaltung_AR_250224_.pdf`)
- [x] `be_oce_fr` (Kanton Bern, französische Fassung), 2026-11-27: ersetzt nach drei Läufen ohne Ersatz. Im Browser von Joss auf belex.sites.be.ch im Volltext gelesen: OCE (RSB 916.51, Stand 1. August 2026, Art. 13 und 13a) und Loi sur les chiens (RSB 916.31, Stand 1. April 2021). Neue Adresse `belex.sites.be.ch/app/fr/texts_of_law/916.51`, neue Quelle `be_lchiens_fr` (`…/app/fr/texts_of_law/916.31`). Beide Angaben der Karte «Annonce» und der Karte «Impôt sur les chiens» stimmen. Die Gesetzessammlung entsteht erst im Browser: Das Abrufwerkzeug sieht dort nur einen leeren Rahmen, und die Link-Prüfung merkt nur, ob die Adresse antwortet.
- [x] `ne_laisse` (Kanton Neuenburg), 2026-11-19: Der Flyer war nicht mehr zu finden. Ersetzt durch die Mitteilung des DDTE vom 12. April 2024 (`ne.ch/medias/Pages/Chiens-en-laisse-.aspx`, nachgeführt am 9. März 2026)
- [x] `zg_steinhausen_steuer` (Kanton Zug), 2026-11-20: Merkblatt Hundesteuer 2025 ersetzt durch das Reglement über das Halten von Hunden der Gemeinde Steinhausen (Nr. 52.1, § 11, `…/copy_of_dokumente/regl-halten-von-hunden.pdf/download`). Die Adresse liegt im selben Ordner wie die tote: Die nächste Link-Prüfung zeigt, ob sie hält.
- [x] `zh_winterthur_merkblatt` (Winterthur), 2026-11-21: ersetzt durch die Seite «Hund an- oder abmelden» der Einwohnerkontrolle (neuer Schlüssel `zh_winterthur_anmeldung`). Das neue Merkblatt «Hundewesen Gebühren» (stadt.winterthur.ch/download/media/657/…, Dateiname mit 20250603) war nicht abrufbar und ist ein Dateipfad, darum die Seite.
- [x] `ne_scav` (Kanton Neuenburg), 2026-11-20: Adresse ersetzt durch die Seite «S'occuper d'animaux» des SCAV, auf die die alte Adresse führte (`ne.ch/themes/vie-quotidienne-et-famille/animaux/soccuper-danimaux`).
- [x] `ur_silenen_hhv` (Silenen), 2026-11-21: Der Verdacht vom 20.11.2026 hat sich in zwei Durchgängen (20.11. um 11:30 Uhr, 21.11.) nicht wiederholt. Nichts geändert.

### BACKLOG.md, 5. Umbauten am Generator

- [x] Themenseiten, 2026-11-17
- [x] Mehrsprachigkeit (Französisch und Italienisch), 2026-11-18
- [x] Darstellung überarbeiten: Startseite ohne Vergleichstabelle, Gemeindeverzeichnis, Thementafeln, Karten in zwei Spalten (18.11.2026)
- [x] Übersetzungen im Generator: Kennzeichnung, Prüfsumme, Zahlenvergleich, `--fehlend`. Probe: Kanton und Stadt Zürich auf Französisch und Italienisch (18.11.2026)
- [x] Bund, Themenseiten und Fehlerseite in drei Sprachen (18.11.2026)
- [x] Link-Prüfung: `tools/links.py` und die Action «Quellen-Links prüfen» fragen jede Adresse aus den Quellendateien mit einem echten Abruf ab (18.11.2026). Anlass: Das Veterinäramt Thurgau meldete einen toten Link (Error 404), den WebFetch noch auslieferte. Erster Durchgang: 264 Quellen, 253 in Ordnung, 6 tot, 1 Verdacht, 4 unklar. Die Liste steht in Abschnitt 4.
- [x] 2026-11-27, gebaut im Lauf: **Themenfeld «Hund vermisst oder gefunden»** (Entscheid von Joss vom 27.11.2026: «Kern», neue Themen). Abweichung von Punkt 4: Art. 720a ZGB war nicht lesbar (fedlex.admin.ch liefert dem Abrufwerkzeug nur eine leere Rahmenseite), die Karte des Bundes stützt sich darum nur auf ch.ch, siehe Abschnitt 4. Der Sonderlauf baut nur das Folgende, die Kantone folgen danach nach Abschnitt 9:
  1. Neues wahlweises Feld im Kanton, in jeder Sprachfassung: `vermisst: {"text": "...", "punkte": ["..."], "quellen": [...]}`. `text` sagt in ein bis zwei Sätzen, wo man einen entlaufenen oder einen gefundenen Hund im Kanton meldet. `punkte` ist wahlweise und nennt die Schritte. Übersetzungen führen das Feld wie jedes andere: gleicher Aufbau, gleiche Quellen, gleiche Zahlen.
  2. Kantonsseite: eigener Abschnitt nach dem Abschnitt zum Zuzug, nur wenn das Feld da ist. Überschrift «Hund vermisst oder gefunden {im}», französisch und italienisch entsprechend. Alle festen Texte in `TEXTE` in drei Sprachen. Vorhandene Bausteine und Farben, keine neuen.
  3. Siebte Themenseite unter `/thema/vermisst/`, `/fr-ch/thema/vermisst/` und `/it-ch/thema/vermisst/`: zuoberst, was beim Bund gilt, darunter je Kanton der Text mit seinen Quellen und dem Link zur Kantonsseite. Die Seite zählt keine Kantone. Kantone ohne Feld erscheinen nicht. Sie steht in der Sitemap, auf der Startseite und auf den Kantonsseiten wie die anderen Themen. Bestehende Adressen bleiben.
  4. Bund: in den drei Fassungen von `schweiz.json` eine Karte zum Verlust und Fund eines Tieres. Einstieg: Art. 720a ZGB auf fedlex.admin.ch und die Seiten des BLV in der jeweiligen Sprache. Nur schreiben, was die abgerufene Quelle sagt.
  5. Probe: das Feld für den Kanton Zürich belegen und in beide Sprachen übersetzen. Test erweitern: Die Themenseite führt jeden Kanton mit Feld samt Quelle, eine Kantonsseite ohne Feld zeigt den Abschnitt nicht.
  6. Jede neue Seitenart bei 390 und 1280 Pixeln als Bild ansehen, Handbuch im selben Commit nachführen (Aufbau, Datenfelder Kanton, Themenseiten).

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Zürich, 2026-11-27 (Probe im Sonderlauf, deutsch, französisch und italienisch)
- [x] Bern (deutsch und französisch), 2026-11-27 (in der Sitzung, dazu italienisch)
- [x] Waadt, 2026-11-27 (in der Sitzung, französisch, deutsch und italienisch)
- [x] Aargau, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] St. Gallen, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] Genf, 2026-11-27 (in der Sitzung, französisch, deutsch und italienisch)
- [x] Luzern, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] Basel-Landschaft, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] Thurgau, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] Schaffhausen, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] Nidwalden, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)
- [x] Glarus, 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch)

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Aarau (AG), 2026-11-27 (in der Sitzung, deutsch, französisch und italienisch). Am 17.11.2026 zurückgestellt, weil die geltende Polizeiverordnung nicht lesbar war. Im Browser von Joss gelesen: Polizeiverordnung in der Fassung vom 1. Januar 2023, Bau- und Nutzungsordnung, Badeverordnung, Merkblätter und Online-Schalter der Stadt.
- [x] Wettingen (AG), 2026-11-19
- [x] Baden (AG), 2026-11-19
- [x] Muttenz (BL), 2026-11-19
- [x] Liestal (BL), 2026-11-20
- [x] Kreuzlingen (TG), 2026-11-17
- [x] Arbon (TG), 2026-11-17
- [x] Zuchwil (SO), 2026-11-21
- [x] Einsiedeln (SZ), 2026-11-18
- [x] Schwyz (SZ), 2026-11-17
- [x] Arth (SZ), 2026-11-18
- [x] Davos (GR), 2026-11-18
- [x] Landquart (GR), 2026-11-18
- [x] Domat/Ems (GR), 2026-11-21
- [x] Riehen (BS), 2026-11-21
- [x] Gossau (SG), 2026-11-21
- [x] Winterthur (ZH), 2026-11-18
- [x] Biel/Bienne (BE), 2026-11-27, Adresse `biel-bienne`, deutsch und französisch als Originalfassungen, im Browser von Joss gelesen
- [x] Thun (BE), 2026-11-21
- [x] Köniz (BE), 2026-11-21
- [x] Uster (ZH), 2026-11-18
- [x] Emmen (LU), 2026-11-18
- [x] Dübendorf (ZH), 2026-11-18
- [x] Dietikon (ZH), 2026-11-18
- [x] Wetzikon (ZH), 2026-11-18
- [x] Wädenswil (ZH), 2026-11-18
- [x] Burgdorf (BE), 2026-11-21
- [x] Bülach (ZH), 2026-11-18
- [x] Horw (LU), 2026-11-18
- [x] Ebikon (LU), 2026-11-18
- [x] Steffisburg (BE), 2026-11-21
- [x] Ostermundigen (BE), 2026-11-21
- [x] Opfikon (ZH), 2026-11-18
- [x] Thalwil (ZH), 2026-11-18
- [x] Adliswil (ZH), 2026-11-18
- [x] Sursee (LU), 2026-11-18
- [x] Regensdorf (ZH), 2026-11-18
- [x] Illnau-Effretikon (ZH), 2026-11-18
- [x] Schlieren (ZH), 2026-11-21 (Hundeabgabe, Anmeldung, Hundeverbot auf dem Friedhof)
- [x] Volketswil (ZH), 2026-11-18
- [x] Risch (ZG), 2026-11-25. Hundereglement unter zg.ch/behoerden/gemeinden/risch-rotkreuz/…/101-hundereglement.
- [x] Steinhausen (ZG), 2026-11-25. Nicht übernommen: § 9 des Reglements von 1976 (Leine im Wald, am Waldrand und nachts), weil das kantonale Recht den Wald seit 2024 anders regelt. Reglement über das Halten von Hunden und Merkblatt Hundesteuer 2025 auf zg.ch.
- [x] Glarus (GL), 2026-11-18
- [x] Schaffhausen (SH), 2026-11-18
- [x] Neuhausen am Rheinfall (SH), 2026-11-21
- [x] La Chaux-de-Fonds (NE), französisch, 2026-11-25. Ohne Anmeldestelle: Die Seite «Impôts, taxes, amendes» der Stadt lieferte nur eine Fehlerseite. Das Règlement de police liegt im Stand 1. Juni 2015 vor: bei der nächsten Nachprüfung eine neuere Fassung suchen.
- [x] Sarnen (OW), 2026-11-18
- [x] Silenen (UR), 2026-11-18
- [x] Sion (VS), französisch, 2026-11-18
- [x] Brig-Glis (VS), deutsch, 2026-11-18

### backlog/luecken.md, Offene Lücken

- [x] 2026-11-27: Stadt Zürich, Karte «Hundeabgabe» ergänzt: CHF 130 an die Stadt, dazu der Kantonsbeitrag, den die Vollzugsvorschriften mit CHF 30 nennen, Einschreibegebühr CHF 20, verspätet CHF 40 (Vollzugsvorschriften zum Hundegesetz, in Kraft seit 1. September 2017). Dazu die Frist von 10 Tagen für die Anmeldung.
- [x] 2026-11-27: Stadt Zürich, Hundeabgabe: Ermässigung nach freiwilligem Kurs und Erlass am Volltext der Vollzugsvorschriften gelesen und ergänzt. § 24 des kantonalen Hundegesetzes erlaubt die Ermässigung auch in der Fassung, die seit 1. Juni 2025 gilt.
- [x] 2026-11-27: Kanton Zürich, Karten Hundesteuer und Anmeldung aus dem Volltext des Hundegesetzes ergänzt (LS 554.5, Nachtrag 129, Stand 1. Juli 2025, §§ 21 und 23 bis 26). Neue Quelle `zh_hundeg`: die Seite des Erlasses in der Gesetzessammlung. Ihre Adresse trägt die Nummer des Nachtrags: Bei der nächsten Änderung des Gesetzes bleibt sie erreichbar, zeigt aber die frühere Fassung. Beim Nachprüfen von Zürich nachsehen, ob dort noch «129 (aktuell)» steht. § 15 (die Polizei fängt streunende Hunde ein und meldet sie der Meldestelle für gefundene Tiere nach Art. 720a Abs. 2 ZGB) ist gelesen, aber nicht eingetragen: Das Feld `vermisst` stützt sich auf die Seiten des Veterinäramts.
- [x] 2026-11-27: Stadt Zürich, die 7 Freilaufzonen mit Namen aufgeführt und in der Karte «Zonen» die 69 Flächen mit Leinenpflicht nach Zeit geordnet (Datensatz «Hundezonen», 728 Flächen, Stand der Daten 14.07.2026, im Browser von Joss gelesen).
- [x] 2026-11-27: Stadt Bern, Hundetaxe CHF 150 pro Hund und Jahr für Hunde ab 6 Monaten, Rechnung im August, Befreiung für Assistenz-, Begleit-, Therapie- und Rettungshunde (Seite der Stadt, geändert am 8. Oktober 2026).
- [x] 2026-11-27: Stadt Luzern, Bussen: gestützt auf die Kantonale Ordnungsbussenverordnung (`lu_kobv`, Stand 1. November 2026). Die Broschüre der Stadt nennt dieselben Beträge.
- [x] 2026-11-27: Kanton Bern, «keine Kurspflicht» belegt mit dem Hundegesetz (kennt keinen Pflichtkurs, Kurse nur als Massnahme im Einzelfall, Art. 12) und der Seite «Einen Hund kaufen und halten» des Amts für Veterinärwesen (empfiehlt einen Kurs). Die Quelle der Gemeinde Büren entfällt.
- [x] 2026-11-27: Kanton Aargau, Hundeverordnung (SAR 393.411) in der Fassung vom 1. März 2024 gelesen und eingearbeitet: Deckungssumme CHF 1 Million, Fristen für Kurs und Prüfung, Stichtag der Taxe, Befreiungen. Die halbe Taxe gibt es nicht mehr (§ 21 Abs. 3 bis 5 sind seit 1. März 2024 aufgehoben).
- [x] 2026-11-27: Kanton Aargau, die vier Seiten auf www.ag.ch (Hunde, Listenhunde, Leinenpflicht, Kantonspolizei) im Browser von Joss gegengelesen, nachdem er die Domain freigegeben hat. Die Angaben stimmen. Die Adresse der Quelle `ag_vet` leitete auf eine neue Adresse um, die Quelle zeigt jetzt direkt dorthin.
- [x] 2026-11-27: Kanton Aargau, Ordnungsbusse für Hundekot (CHF 100) bestätigt. Die OBVV (SAR 251.213) gilt unverändert in der Fassung vom 1. Juli 2021, Anhang 1 Ziffer 2.2. Derselbe Anhang nennt CHF 100 für die Leinen- und Führpflicht der Listenhunde und in den Schutzgebieten an der Reuss.
- [x] 2026-11-27: Kanton St. Gallen, Verordnung über die Jagdvorschriften (sGS 853.111, Fassung vom 1. Juni 2024) gelesen: Sie regelt nur Jagdhunde, eine Leinenpflicht im Wald steht nicht darin. Hundegesetz, Hundeverordnung, Jagdgesetz und Jagdverordnung in der Gesetzessammlung des Kantons gegengelesen. Die Quellen zeigen jetzt dorthin (alt: PDF auf sg.lexwork.naz.ch).
- [x] 2026-11-27: Kanton Basel-Landschaft, Seiten des Veterinärwesens und des Amts für Wald und Wild auf baselland.ch im Browser gelesen und mit den Gesetzen verglichen. AMICUS ist ergänzt. «Waldesnähe» erklärt das Amt mit «an Waldrändern und auf angrenzenden Wiesen».
- [x] 2026-11-27: Kanton Thurgau, Hundegesetz (RB 641.2) und Hundeverordnung (RB 641.21) im Rechtsbuch des Kantons gelesen, im Browser von Joss, beide im ganzen Wortlaut und mit Stand 1. Mai 2025. Eine Meldefrist bei der Gemeinde nennt das Gesetz nicht (§ 8 und § 9 verweisen auf das Bundesrecht), eine Übergangsregel beim Kurs steht nicht im geltenden Text, das Merkblatt mit der Gebühr von CHF 500 trägt kein Datum.
- [x] 2026-11-27: Muttenz, Reglement über das Halten von Hunden (Nr. 11.600, Fassung 17. Oktober 2024) und Gebührenordnung (Nr. 11.609, Fassung 8. Mai 2024) im Browser von Joss gelesen. Neu auf der Seite: Gebühr, Orte mit Leinenpflicht, Hundekot, Strafrahmen. Eine Meldefrist nennt die Gemeinde nicht, das Reglement verweist auf die Tierseuchenverordnung.
- [x] 2026-11-27: Kanton Nidwalden, geltende Fassungen im Browser von Joss in der Erlass-Sammlung des Kantons (gesetze.nw.ch) gelesen: Hundegesetz (NG 826.3, Stand 1. Januar 2016), Hundeverordnung (NG 826.31, Stand 1. Januar 2012), Verordnung über die Wildruhegebiete (NG 841.15, Stand 1. Januar 2020), Ordnungsbussenverordnung, Jagdgesetz und Jagdverordnung, Waldgesetz und Waldverordnung. Alle Angaben verglichen, die Hinweise «Fassung von 2005» und «Stand 2019» entfernt. Neu: die 14 Wildruhegebiete mit Namen und Daten der Leinenpflicht, Busse CHF 150, Jagdbanngebiet Huetstock. Waldgesetz und Waldverordnung nennen Hunde nicht.
- [x] 2026-11-27: Kanton Schaffhausen, geltende Fassung von SHR 455.200 (Stand 1. Januar 2010) und SHR 455.201 (Stand 1. Januar 2017) im Browser von Joss auf rechtsbuch.sh.ch gelesen, alle Angaben verglichen, Stand-Hinweise entfernt. Karte Kurs geklärt mit der Seite des Veterinäramts: keine generelle Ausbildungspflicht. Die Kontrollmarke steht nicht mehr in der Verordnung und ist gestrichen.
- [x] 2026-11-27: Stadt Schaffhausen, Betrag der Hundesteuer (Stadtratsbeschluss vom 8. Mai 2018) und Anmeldung bei der Einwohnerkontrolle (Seite «Hundekontrolle») belegt, beides im Browser von Joss gelesen.
- [x] 2026-11-27: Kanton Glarus, im Browser von Joss in der Erlass-Sammlung (gesetze.gl.ch) gelesen: Einführungsgesetz zum Tierschutzgesetz und zum Tierseuchengesetz (GS IV G/3/2, Stand 1. Januar 2026), Veterinärverordnung, Jagdverordnung, Wildruhezonenverordnung, Ordnungsbussenverordnung, EG ZGB. Leinenpflicht im öffentlichen Raum (Art. 31) steht jetzt mit dem Gesetz als Quelle, Deckungssumme («ausreichend», kein Betrag), Bussen (CHF 100 Ordnungsbusse, Busse bis CHF 10 000), Wildruhezonen, Schutzgebiet Hüttenböschen-Seeflechsen. Karte Kurs: `ton` auf `must`, die Pflicht für Ersthundehalter steht in Art. 26a. Eine Pflicht, Hundekot aufzunehmen, nennen Gesetz und Verordnung nicht. Merkblatt (Version 9 vom 12. Februar 2025) gelesen.
- [x] 2026-11-27: Kanton Waadt, LPolC (BLV 133.75) und RLPolC (BLV 133.75.1) in der Base législative vaudoise gegengeprüft: Beide gelten unverändert in der Fassung vom 1. Mai 2014, der Stand von LexFind war der geltende. Die Leinenpflicht im Wald steht seit 1. Juni 2024 in Art. 7b RLFaune (BLV 922.03.1, gelesen in der Fassung vom 1. Januar 2026), nicht mehr in Art. 2a. Das Faltblatt der DGE nennt noch Art. 2a.
- [x] 2026-11-27: Kanton Bern, beide Originalfassungen am geltenden Recht geprüft und ergänzt: Hundegesetz, Verordnung über den Tierschutz und die Hunde, Tierseuchenverordnung, Verordnung über den Wildtierschutz, Ordnungsbussenverordnung, deutsch und französisch auf belex.sites.be.ch im Browser von Joss gelesen, dazu Broschüre und Seite des Amts für Veterinärwesen in beiden Sprachen. Maulkorb, Bussen (CHF 100 Ordnungsbusse, bis CHF 5000 bei hinterzogener Taxe), Regeln im Wald und Feld, Wildschutzgebiete, Rudel-Ausnahmen, Feld `vermisst`. `geprueft` in beiden Fassungen gesetzt.
- [x] 2026-11-27: Ville de Neuchâtel, Namen der Freilauf- und Badezonen belegt. Der «Arrêté concernant les modalités d'accès des chiens aux espaces publics» vom 15. Juni 2020 (Bild-PDF, 9 Seiten) im Browser von Joss Seite für Seite als Bild gelesen: sechs Freilaufzonen und die Badezonen, Flächen aus den Plänen im Anhang. Er gilt laut Art. 94 des Polizeireglements vom 11. Mai 2026 weiter, die Seite der Stadt nennt ihn «l'arrêté communal en vigueur».
- [x] 2026-11-27: Acht Gemeinden vom 21.11.2026 (Thun, Steffisburg, Ostermundigen, Burgdorf, Schlieren, Neuhausen am Rheinfall, Domat/Ems, Gossau) an den Dokumenten gegengelesen, im Browser von Joss: Seiten der Gemeinden und die Erlasse als PDF-Text. Alle acht tragen `geprueft` 2026-11-27. Einzig die Seite «Hunde melden» von Domat/Ems kam über WebFetch, weil www.domat-ems.ch im Chrome von Joss nicht freigegeben ist.
- [x] 2026-11-27: Thun, Verordnung über die Benützung des Seeuferbereichs (733.10, in Kraft seit 1. April 2026) und Situationsplan gelesen. Art. 7: Leine in den speziell markierten Bereichen laut Plan, sonst und auf dem Hundespielplatz frei. Art. 2 Abs. 3: Hundeverbot im Strandbadareal das ganze Jahr. Art. 11: Hundekot. Die Bereiche stehen nur als Zeichnung im Plan, die Seite verlinkt ihn.
- [x] 2026-11-27: Köniz, Betrag der Hundetaxe (CHF 100, Verordnung 916.311 und Reglement 916.31), Friedhöfe, Schwimmbad Weiermatt, Liebefeld Park und Schlosspark belegt, im Browser von Joss als PDF-Text gelesen. Die Übersicht der Erlasse steht unter `koeniz.ch/verwaltung/reglementeverordnungen.page/952`. Dort stehen auch zwei Erlasse, die nicht eingetragen sind, weil sie nur wiederholen, was Kanton und Ortspolizeireglement schon sagen: Areal Villa Bernau (731.42, Leinenpflicht) und Schul- und Sportanlagen (430.61, Leinenpflicht, kein Versäubern, keine Tiere im Lehrschwimmbad).
- [x] 2026-11-27: Steffisburg, Friedhof- und Bestattungsreglement von 2015 gelesen (Hunde auf dem Friedhof an der Leine) und als Quelle eingetragen. Die Verordnung dazu nennt Hunde nicht.
- [x] 2026-11-27: Ostermundigen, Kinderspielplätze geklärt, so weit es die Dokumente erlauben. Das Ortspolizeireglement von 1984 (Art. 49 Abs. 1) verbietet den Zutritt. Das Reglement über die Park- und Grünanlagen (Nr. 230, in Kraft seit 1. Mai 2007) gilt auch für Spielplätze, verbietet dort das freie Laufenlassen (Art. 3 Bst. h) und hebt frühere widersprechende Vorschriften auf (Art. 11 Abs. 2). Seite und Merkblatt der Gemeinde (2020) nennen für öffentliche Spielplätze die Leine. Die Seite zeigt jetzt beides und verweist auf die Tafeln vor Ort. Ob die Leine von 22.00 bis 06.00 Uhr noch durchgesetzt wird, sagt kein Dokument: Der Satz steht weiter als Inhalt des Reglements von 1984.
- [x] 2026-11-27: Burgdorf, Hundereglement (Ausgabe August 2021), Gebührenverordnung (Ausgabe Januar 2026, Ziffer 8.14.2), Anlagenutzungsverordnung (Ausgabe Mai 2026), Gemeindepolizeireglement und Bestattungsreglement gelesen. Das Hundereglement regelt nur die Taxe und die Befreiungen. Eigene Leinenorte, Verbote oder Bussen zu Hunden kennt Burgdorf ausser dem Friedhof nicht: Die Anlagenutzungsverordnung verweist auf das kantonale Hundegesetz (Art. 6 Abs. 6), das Gemeindepolizeireglement behält die Vorschriften über das Halten von Tieren vor.
- [x] 2026-11-27: Schlieren, Betrag von CHF 170 am Gebührentarif SKR 9.11 vom 17. Juni 2026 (in Kraft seit 1. August 2026, § 36) bestätigt. Neu auf der Seite: die Meldegebühren aus demselben Paragrafen.
- [x] 2026-11-27: Neuhausen am Rheinfall, Reglement über die Abgabe für das Halten von Hunden (644.101, in Kraft seit 1. Januar 2018) gelesen: CHF 160 und CHF 200 bestätigt, dazu Pauschale für Zuchten, halbe Abgabe und Erlass. Badeordnung der Rhyfallbadi Otterstall gelesen und eingetragen.
- [x] 2026-11-27: Domat/Ems, Kommunales Polizeigesetz (SRS 5.1-1, Fassung vom 1. November 2025), Steuergesetz (SRS 6.3-1) und Friedhofverordnung (SRS 8.2-1.1) auf domat-ems.tlex.ch gelesen: Leine im besiedelten Gebiet, kein Zutritt zu öffentlichen Gebäuden, Sport- und Kinderspielplätzen und zum Friedhof, Verunreinigungen, Bussen, Meldefrist von 14 Tagen. Der Online-Schalter der Gemeinde nennt weiter CHF 90 und CHF 210.
- [x] 2026-11-27: Domat/Ems, www.domat-ems.ch im Browser von Joss gelesen (ab 16:32 Uhr, in der Seitenleiste von Claude in Chrome, die Joss auf dem Tab der Gemeinde geöffnet hat). Seite «Hunde melden» bestätigt. Ordnungsbussenliste des Gemeinderats gefunden (SRS 5.1-2, Fassung in Kraft seit 1. Januar 2023) und eingetragen: CHF 100 für liegen gelassenen Hundekot, je CHF 50 für die missachtete Aufsichtspflicht und die missachtete Leinenpflicht im Siedlungsgebiet. Neu belegt: Landwirtschaftsgesetz (SRS 9.2-1, Art. 10: Tiere vom 15. März bis 15. November nicht frei über Wiesen und Weiden) und die Mitteilungen der Gemeinde «Hundemeldepflicht» (1. Mai 2026) und «Betreten der Flure» (18. März 2026).
- [x] 2026-11-27: Gossau, Polizeireglement mit beiden Nachträgen gelesen. Es hat keinen Hundeartikel: eingetragen sind Art. 9 (Haustiere dürfen Dritte nicht erheblich stören), die Ruhezeiten, Art. 13 (Verunreinigung öffentlicher Anlagen) und Art. 29 (Busse, ohne Betrag). Befreiungen von der Taxe und das Einwohneramt als zuständiges Amt stehen auf der Seite «Hundekontrolle» und sind eingetragen. Friedhofreglement samt Ausführungsbestimmungen und das Reglement über die Nutzung städtischer Bauten und Anlagen nennen Hunde nicht.
- [x] 2026-11-27: Kanton Bern, französische Fassung an den französischen Texten geprüft: Loi sur les chiens (RSB 916.31), OPAC (RSB 916.812), OCE (RSB 916.51), OPFS (RSB 922.63) und OCAO (RSB 324.111). Befreiungen von der Taxe, Zutrittsverbote der Gemeinden und Bussen stimmen und sind ergänzt. Französische Quelle zum Wald: Art. 7 OPFS.
- [x] 2026-11-27: Kanton Genf, LChiens (M 3 45) und RChiens (M 3 45.01) im Volltext auf silgeneve.ch gelesen, beide «dernières modifications au 17 novembre 2026». Die Änderung vom 17. November 2026 berichtigt nur den Namen der Stelle, die grosse Revision gilt seit 29. April 2023. RChiens Art. 13 Bst. l (Ufer und Wasser, Oktober bis März) ist jetzt in der Liste der Verbote, Art. 14 Bst. d und e stimmen mit der Seite überein, die Liste in Art. 17 nennt dieselben 15 Rassen. Bussenbeträge nennt das Gesetz nicht (Art. 40).
- [x] 2026-11-27: Kanton Thurgau, `data/kantone/tg.json` gegen das geltende Hundegesetz geprüft. Die Busse von CHF 50 steht jetzt in der Liste der Ordnungsbussen. «Betreuen» und der Gentest unter 50 Prozent stehen im Gesetz (§ 3a). Für Auswärtige gilt § 69 Abs. 3 der Verordnung über das Veterinärwesen: keine Bewilligung, aber Leine von höchstens 2,5 m und Maulkorb. Die Karte war falsch und ist berichtigt. Bullmastiff und Alano nennt die Hundeverordnung weiterhin nicht, sie stehen im Merkblatt, Alano auch auf der Seite des Veterinäramts.
- [x] 2026-11-27: Regensdorf, Betrag der Hundesteuer aus dem Gebührenreglement (CHF 100 pro Hund und Jahr, dazu der Kantonsbeitrag) und Polizeiverordnung im Browser von Joss gelesen. Die Polizeiverordnung von 2024 nennt Hunde nicht eigens: keine Orte mit Leinenpflicht oder Hundeverbot, kein eigener Artikel zum Hundekot, keine Bussenbeträge. Offen bleibt die Höhe des Kantonsbeitrags (siehe Lücke Kanton Zürich).
- [x] 2026-11-27: Luzern, Karte Rassen: Die Quelle `srf` ist ersetzt durch das Hundegesetz und die Hundeverordnung im geltenden Text (srl.lu.ch). Beide enthalten keine Rasseliste, der Veterinärdienst ordnet Massnahmen im Einzelfall an (§ 7a HuV). Die Karte sagt jetzt «keine Rasseliste» statt «keine Einschränkungen».
- [x] 2026-11-27 abgehakt, die Datei trägt schon `ganzjaehrig: true` und die Seite titelt «Leinenpflicht im Wald das ganze Jahr»: Glarus, Feld `wald`: `saison` ist `false`, die Leine gilt aber ganzjährig. Die Seite titelt «Keine Saisonregel im Wald». Titel oder Daten so anpassen, dass niemand «keine Pflicht» liest (aufgefallen in der Kette Übersetzungen, 18.11.2026)
- [x] 2026-11-27: Waadt, Genf und Neuenburg französisch, `vergleich.wald`: Schreibweise überall «du 1.4. au 15.7.» (Neuenburg am 2026-11-19, Waadt und Genf am 2026-11-27 beim Nachprüfen)

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] `data/fr-ch/kantone/ne.json`, Feld `vergleich.wald`: «15.4 au 30.6» ohne Punkt nach dem Monat, wie schon bei VD und GE gemeldet. Die Übersetzungen schreiben «15.4. bis 30.6.» und «dal 15.4. al 30.6.». Erledigt am 2026-11-19.
- [x] 2026-11-27: `data/gemeinden/lu/luzern.json` hat jetzt vier Karten (Hundetaxe, Leine, Anmeldung, Bussen). «CHF 100 bis 150 (Naturschutzgebiete)» ist geklärt: CHF 150 gilt nur für den Leinenzwang in Naturschutzgebieten, sonst CHF 100 (Kantonale Ordnungsbussenverordnung).
- [x] 2026-11-27, in der Sitzung erledigt für ZH, BS, FR (deutsch und französisch), NE, VS (deutsch und französisch) und TI, Übersetzungen nachgeführt. LU: Das Merkblatt des Veterinärdiensts nennt keine Liste, nur «geeignete Kurse» und die Website des NHB, darum kein Zusatz. TG: keine amtliche Liste gefunden, kein Zusatz. Ursprünglicher Eintrag: Kurs-Karte in den acht Kantonen mit Kurspflicht: sagen, wo man die anerkannten Kursanbieter findet, mit der amtlichen Seite als Quelle. Am 27.11.2026 gefunden, im Lauf neu abrufen. ZH: zwei Listen der bewilligten Hundeausbildenden auf zh.ch/hunde, alphabetisch und nach Postleitzahl, Stand 30.10.2026. FR: Liste und Karte auf der Seite «Hundeausbildnerinnen und Hundeausbildner», Liste vom 9.11.2026. NE: Liste des SCAV vom 12.3.2026. BS: Die Seite «Hundekurse» verweist auf den Verband VKAS. VS: «Affaires canines» verlinkt die Liste der NHB-Fachpersonen. TI: «Corso teorico obbligatorio» verweist für Kursliste und Anmeldung auf die Associazione Ticinese Istruttori Cinofili. LU: Das Merkblatt von 2023 nennt keine Liste. TG: keine Liste, das «Merkblatt Ausbildungsstätten für Hundehalter» des Veterinäramts prüfen.

## Archiviert am 2026-11-27

### backlog/spaeter.md, Ideen für später

- [x] 2026-11-27: Handbuch und Backlog verschlankt (Entscheid von Joss um 23:24 Uhr an Claude übertragen). `CLAUDE.md` von 107 auf 46 KB, `BACKLOG.md` von 117 auf 14 KB, `CHANGELOG.md` von 280 auf 24 KB. Nichts gelöscht: Nachschlageteile unter `handbuch/`, lange Listen unter `backlog/`, Archiv mit `tools/archiv.py`.

## Archiviert am 2026-11-27

### BACKLOG.md, 5. Umbauten am Generator

- [x] 2026-11-27 (Sonderlauf, siehe Protokoll): **Änderungswächter für Quellen** (Frage von Joss vom 27.11.2026, 01:59 Uhr: Wie bleiben die Angaben aktuell, bei so vielen Quellen?). Heute prüft der Lauf blind die ältesten Dateien, 4 pro Lauf. Bei 96 Originalfassungen dauert eine Runde mit zwei Läufen pro Woche 12 Wochen, die Schwelle ist aber 60 Tage. Der Wächter sagt stattdessen, welche Quelle sich geändert hat. Er läuft wie die Link-Prüfung als GitHub Action und kostet kein Guthaben.
  1. `tools/wandel.py` ruft jede Adresse aus den Quellendateien ab, mit denselben Kopfzeilen und Zeitgrenzen wie `tools/links.py`. Aus HTML nimmt es den sichtbaren Text ohne `script`, `style`, `nav`, `header`, `footer` und Formulare, fasst Leerraum zusammen und bildet davon eine Prüfsumme. Bei PDF und anderen Dateien bildet es die Prüfsumme der Bytes.
  2. Der Stand liegt nicht auf `main`, sondern auf dem Zweig `wandel` in der Datei `wandel.json`: je Schlüssel die Prüfsumme, das Datum des letzten Abrufs, das Datum der letzten Änderung und die Daten der letzten Änderungen. Eine Änderung zählt nur, wenn es schon eine Prüfsumme gab und die neue anders ist. Antwortet eine Adresse nicht, bleibt der Eintrag stehen.
  3. `.github/workflows/wandel.yml`: jeden Montag früh und auf Befehl (`workflow_dispatch`), mit `permissions: contents: write`. Sie holt den Zweig `wandel` (und legt ihn beim ersten Mal an), lässt das Werkzeug laufen und schreibt den Stand zurück. Sie wird nie rot und fasst `main` nie an.
  4. `python3 tools/wandel.py --faellig` für den Lauf: liest `wandel.json` vom Zweig `wandel` (`git fetch origin wandel`, `git show origin/wandel:wandel.json`) und nennt jede Originalfassung, die eine Quelle zitiert, deren letzte Änderung nach dem `geprueft` der Datei liegt. Quellen mit mehr als drei Änderungen in vier Wochen gelten als unruhig und zählen nicht.
  5. Handbuch, Schritt 2 «Nachprüfen»: Nach den toten Links kommen die Dateien, die der Wächter nennt, dann die ältesten. Die Obergrenze von 4 Dateien bleibt. Die Schwelle für das blinde Nachprüfen steigt von 60 auf 120 Tage, das schafft der Lauf auch mit zwei Tagen pro Woche. Dazu ein Kalender: im März alle Felder `wald`, im Januar alle Karten zu Hundesteuer und Hundetaxe, unabhängig vom Alter der Datei.
  6. Erster Durchgang: Action auslösen und im Protokoll festhalten, wie viele Quellen erreichbar waren. Dieses Handbuch im selben Commit nachführen (Aufbau, neuer Abschnitt «Änderungswächter» nach «Link-Prüfung»).
  7. Grenze, aufgefallen am 27.11.2026 in Neuenburg: Die Stadt hat seit dem 21. Oktober 2026 ein neues Polizeireglement. Das alte PDF blieb unverändert online, die Link-Prüfung zeigte «in Ordnung», und ein Wächter auf dieser Adresse hätte nichts gemerkt. Gefunden wurde es erst über die Übersicht der Reglemente. Darum beobachtet der Wächter bei Quellen, die ein einzelnes Dokument sind (PDF oder Adresse mit der Nummer der Fassung), zusätzlich die Übersichtsseite, die das Dokument verlinkt, wenn der Quelleneintrag eine nennt (neues wahlweises Feld `uebersicht`, `build.py` muss es zulassen). Ändert sich dort die Liste der verlinkten Dokumente, meldet er die Quelle. Erste Einträge: `ne_ville_police` und `ne_ville_taxes` (neuchatelville.ch/votre-commune/reglementation), `zh_hundeg` (die Seite des Erlasses trägt die Nummer des Nachtrags), `sh_stadt_hundesteuer`, `bl_muttenz_hundereglement`. Weitere kommen beim Nachprüfen dazu. Umgesetzt am 27.11.2026 für die ersten vier. `bl_muttenz_hundereglement` ohne Übersicht: Die Suche fand keine Übersichtsseite der Reglemente, und die Quelle ist selbst eine Webseite, deren Text der Wächter ohnehin vergleicht.

## Archiviert am 2026-11-28

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Tessin 2026-11-27
- [x] Wallis (deutsch und französisch) 2026-11-27
- [x] Freiburg (deutsch und französisch) 2026-11-27
- [x] Solothurn 2026-11-27

## Archiviert am 2026-11-28

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Zug 2026-11-28

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Spiez (BE) 2026-11-28
- [x] Lyss (BE) 2026-11-28
- [x] Münsingen (BE) 2026-11-28
- [x] Düdingen (FR) 2026-11-28
- [x] Bulle (FR) 2026-11-28
- [x] Yverdon-les-Bains (VD) 2026-11-28
- [x] Nyon (VD) 2026-11-28
- [x] Vernier (GE) 2026-11-28
- [x] Lancy (GE) 2026-11-28
- [x] Meyrin (GE) 2026-11-28
- [x] Carouge (GE) 2026-11-28
- [x] Visp (VS) 2026-11-28
- [x] Naters (VS) 2026-11-28
- [x] Martigny (VS) 2026-11-28

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] **«Neu einen Hund»: die Schritte je Kanton, dazu der Sprunglink** (erledigt 28.11.2026, Sonderlauf) (Abschnitt 10, Punkt 5. Vorgabe aus der Sitzung vom 28.11.2026). Wer einen Hund übernimmt, sieht auf der Seite seines Kantons, was der Reihe nach zu tun ist. Tierheime können direkt darauf verlinken. Alles entsteht aus den vorhandenen Angaben: keine Recherche, keine neuen Datenfelder, kein Wort an den Daten ändern. Keine neue Seitenart, keine neue Adresse.
  1. Anker. Die sechs Karten der Kantonsseite bekommen feste `id`, in jeder Sprache dieselben: `haftpflicht`, `kurs`, `anmeldung`, `hundesteuer`, `rassen`, `unterwegs` (nach der Position der Karte, nicht nach ihrem Titel). Der Kasten zur Leine im Wald bekommt `wald`, falls er noch keine `id` hat. Nur auf der Kantonsseite, nicht auf Themenseiten und Gemeindeseiten: Dort stünden sonst dieselben `id` mehrfach. Springt man einen Anker an, darf die Überschrift nicht unter dem Kopf der Seite verschwinden (`scroll-margin-top`, falls nötig).
  2. Abschnitt auf jeder Kantonsseite, nach den Pflichten (samt Kasten zum Umzug) und vor «Hund vermisst oder gefunden», mit `id="neuer-hund"`. Überschrift: «Neu einen Hund {im}: die Schritte». Darunter ein Satz: «Du hast einen Hund übernommen oder holst bald einen zu dir? Hier stehen die Angaben dieser Seite in der Reihenfolge, in der sie für dich wichtig werden. Einzelheiten und Quellen findest du beim jeweiligen Punkt.» Dann eine nummerierte Liste (`<ol>`) mit genau sechs Schritten in dieser Reihenfolge: Rassen (Karte 5, `vergleich.rassen`), Anmeldung (Karte 3, `vergleich.anm`), Haftpflicht (Karte 1, `vergleich.haft`), Kurs (Karte 2, `vergleich.kurs`), Hundesteuer (Karte 4, `vergleich.steuer`), Leine im Wald (`vergleich.wald`). Jeder Schritt zeigt: den Titel der Karte in der Sprache der Seite als Link auf ihren Anker, die Marke der Karte als Chip in ihrem Ton (wie in den Tabellen der Themenseiten) und den Text aus `vergleich`, unverändert. Beim Wald: Titel aus `TEXTE` («Leine im Wald», «Laisse en forêt», «Guinzaglio nel bosco»), Chip und Ton wie in `seite_thema()` für das Thema `leinenpflicht-wald`, Link auf `#wald`. Die festen Texte behaupten nie eine Pflicht: Ob etwas Pflicht ist, sagen nur Chip und Text des Kantons.
  3. Darstellung mit den vorhandenen Bausteinen und Farben (`assets/site.css`, `DESIGN.md`), ruhig und knapp: eine Zeile je Schritt, auf dem Handy untereinander. Keine neuen Farben, keine neue Schrift.
  4. Sprunglink «Zum Inhalt» am Anfang jeder Seite, für Tastatur und Screenreader, in drei Sprachen («Zum Inhalt», «Aller au contenu», «Vai al contenuto»): erstes Element im `body`, sichtbar erst bei Fokus, Ziel ist der Hauptinhalt (`id` am `main` oder am ersten Abschnitt). Kleiner Umbau in `seite()` und `assets/site.css`.
  5. Texte in `TEXTE` für `de`, `fr`, `it`. Französisch und Italienisch nach `handbuch/uebersetzungen.md` (Anrede, Wortwahl). In der Fusszeile oder Themenleiste ändert sich nichts.
  6. Test (`tests/seiten.js`): Jede Kantonsseite in jeder Sprache hat genau einen Abschnitt `#neuer-hund` mit genau sechs Schritten. Jeder Link eines Schritts führt auf eine `id`, die es auf derselben Seite genau einmal gibt. Keine `id` kommt auf einer Seite doppelt vor. Jede Seite hat den Sprunglink, und sein Ziel gibt es.
  7. Ansehen: die Kantonsseiten Zürich (deutsch), Genf (französisch) und Tessin (italienisch) als Bild, einmal breit und einmal mit 390 Pixeln Breite. Erst pushen, wenn der Abschnitt ordentlich aussieht und nichts überläuft.
  8. Handbuch: `handbuch/generator.md` bekommt den Abschnitt «Neu einen Hund und Sprunglink» (wie es gebaut ist, die festen `id`). In `CLAUDE.md` nur ein Satz bei «Datenfelder Kanton», dass die Kantonsseite aus `karten` und `vergleich` den Abschnitt «Neu einen Hund» baut und `vergleich` darum auch dort erscheint. Lehnt die Umgebung die Änderung an `CLAUDE.md` ab: nicht wiederholen, im Protokoll festhalten, der Umbau gilt trotzdem als erledigt.
  9. Danach in Abschnitt 10 den Punkt 5 abhaken. Im Bericht die Adresse nennen, die ein Tierheim verlinken kann: `https://gassi-kompass.ch/<kt>/#neuer-hund`.

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] **Rechtstexte für den Wächter und für den Lauf** 2026-11-28: gebaut vom Lauf, Handbuch in der Sitzung nachgeführt. Entscheid von Joss vom 28.11.2026, 02:43 Uhr: Ein Erlass vom Zweig `wandel` gilt als im Lauf abgerufen, wenn sein Abruf höchstens 8 Tage alt ist (Qualitätsregel 2, `handbuch/freigaben.md`).

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Schwyz 2026-11-28
- [x] Jura 2026-11-28
- [x] Obwalden 2026-11-28
- [x] Uri 2026-11-28

## Archiviert am 2026-11-28

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Graubünden (deutsch und italienisch) 2026-11-28
- [x] Neuenburg 2026-11-28
- [x] Basel-Stadt 2026-11-28

### backlog/luecken.md, Offene Lücken

- [x] Riehen: Orte mit Hundeverbot und mit Leinenpflicht aus der Liste «Hundeverbots- und Leinenpflichtzonen» des Gesundheitsdepartements (`bs_zonen`) als Karten «Kein Zutritt» und «Leine» ergänzen. Die Liste nennt für Riehen elf Orte mit Hundeverbot und sieben mit Leinenpflicht (abgerufen am 26.11.2026). Erledigt 2026-11-28 (Auftrag `luecken-1`): elf Orte mit Hundeverbot, sieben mit Leinenpflicht, in der Sitzung an der Liste gegengelesen.
- [x] Kanton Genf: Zuschlagsrappen der Gemeinden zur Hundesteuer nachtragen, auch für die Stadt Genf. Die Liste ist ein PDF (ge.ch/document/impots-chiens-centimes-additionnels, Stand 17. März 2025). Im Browser war sie am 27.11.2026 nicht lesbar (ge.ch lässt das Leseprogramm nicht zu), der Download-Link ist für WebFetch nicht freigegeben. Die Seite verlinkt das Dokument als Quelle. Das PDF «Liste des races» ist nicht gelesen, massgebend ist Art. 17 RChiens. Stand 28.11.2026: WebFetch liest die Tabelle über den Link «télécharger» der Seite (`ge.ch/document/110/telecharger`). Gelesen: Genève-Ville 100, Carouge 100, Lancy 50, Vernier 50, je für 2021 bis 2025. Die Zeile Meyrin hat nur vier Werte. Lancy, Vernier und Carouge nennen ihren Zuschlag schon auf ihrer Seite, Kanton und Stadt Genf noch nicht. Erledigt 2026-11-28 (Auftrag `luecken-1`): Die Stadt Genf hat eine Karte zur Hundesteuer mit 100 centimes additionnels, die Karte des Kantons nennt den Zuschlag schon.

## Archiviert am 2026-11-28

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] Kanton Tessin, Abschnitt «Hund vermisst oder gefunden»: Legge sui cani (RL 482.300) Art. 7 Abs. 3 (Flucht sofort der Polizei melden) und Art. 3 Abs. 3 (Übergabe an einen anerkannten Tierschutzverein auf Kosten des Kantons, Kosten später beim Eigentümer) ergänzen. Text am 28.11.2026 auf m3.ti.ch abgerufen, Atto 479. `ti_lcani` zeigt noch auf LexFind. Erledigt 2026-11-28 (Auftrag `luecken-2`), Quelle `ti_lcani_rl`, Stand der Fassung 15. Mai 2026.

## Archiviert am 2026-11-28

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Val-de-Ruz (NE), französisch: erledigt am 2026-11-28 (Auftrag gemeinden-rest-2)
- [x] Monthey (VS), französisch: erledigt am 2026-11-28 (Auftrag gemeinden-rest-1)
- [x] Porrentruy (JU), französisch: erledigt am 2026-11-28 (Auftrag gemeinden-rest-2)

## Archiviert am 2026-11-28

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Sachseln (OW): erledigt am 2026-11-28 (Auftrag gemeinden-rest-4)
- [x] Andermatt (UR): erledigt am 2026-11-28 (Auftrag gemeinden-rest-4)

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 28.11.2026, Kette «Benutzerführung», Glied 1) **Gemeindeseite: Antwort zuerst.** Unter dem Titel eine Liste «Auf einen Blick» mit den lokalen Angaben, die Tafel zum Wald kürzer, der Kanton als Kurzfassung mit den Karten zum Aufklappen. Vorgabe war `backlog/vorgabe-gemeindeseite.md` (gelöscht), Beschreibung in `handbuch/generator.md`.

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 28.11.2026, Lauf von 08:23 Uhr) **Übersicht und Sprungmarken** für Kanton und Bund: Sprungleiste unter der Einleitung, Übersicht vor den Karten, Karten mit Überschrift, Quellen am Telefon grösser und 44px hoch, `viewport-fit=cover`. Vorgabe war `backlog/vorgabe-sprungmarken.md`, gelöscht.

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] **Themenseiten: ein Kanton, eine Zeile zum Aufklappen.** (erledigt 2026-11-28, Lauf von 14:09 Uhr: `https://gassi-kompass.ch/thema/hundesteuer/#kt-zh`, Seiten am Telefon 12 statt 31 bis 39 Bildschirme)

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 28.11.2026, Sonderlauf) **Suche über die ganze Website** (Wunsch von Joss vom 28.11.2026: «Vor allem Suche Seite»). Das Suchfeld findet neben Orten auch Stichworte auf allen Seiten, auf der Startseite, mit dem Suchfeld direkt unter dem Titel. Keine eigene Suchseite. Vorgabe: `backlog/vorgabe-suche.md`.

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 28.11.2026, Sonderlauf: `https://gassi-kompass.ch/quellen/`) **Quellenverzeichnis** (Wunsch von Joss vom 28.11.2026). Eine Seite `/quellen/` mit allen Quellen zum Filtern, Sortieren und Durchsuchen. Beschreibung in `handbuch/generator.md`, «Quellenverzeichnis».

## Archiviert am 2026-11-28

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 2026-11-28, Sonderlauf: `https://gassi-kompass.ch/thema/gewerbe/`) **Themenfeld 2 «Hunde betreuen und ausbilden als Beruf» (Feld `gewerbe`)** (Vorgabe aus der Sitzung vom 28.11.2026, Reihenfolge der Themen in Abschnitt 9). Wer Hunde gegen Entgelt betreut, ausführt oder ausbildet, soll auf der Seite seines Kantons finden, welche Bewilligung es braucht und wo man sie beantragt. Dieser Sonderlauf baut nur das Gerüst und die Karte des Bundes. Die Kantone folgen danach nach Abschnitt 9.4.
  1. Datenfeld. Kantone bekommen wahlweise `gewerbe: {"text", "punkte", "quellen"}`, gebaut und geprüft wie `vermisst` (`pruefe()`, Übersetzungen, Prüfsumme).
  2. Bund. In den drei Fassungen von `schweiz.json` genau eine neue Karte mit `"id": "gewerbe"`, jede aus den Seiten des Bundes in ihrer Sprache (Bundesamt für Lebensmittelsicherheit und Veterinärwesen, Tierschutzverordnung). Zu belegen: wann das Betreuen von Hunden gegen Entgelt (Tierheim, Pension, Tagesstätte) eine Bewilligung braucht, wer sie erteilt, welche Ausbildung verlangt ist, und was für Zucht und Handel gilt. Nur was im Lauf im Wortlaut gelesen ist. Der Text der Tierschutzverordnung liegt nicht auf dem Zweig `wandel`: Es zählen die Seiten des Bundesamts. Findet sich für eine der drei Sprachen nach zwei Suchanläufen keine Quelle des Bundes: den Sonderlauf abbrechen, alles zurücknehmen und es im Protokoll festhalten.
  3. Kantonsseite. Abschnitt mit `id="gewerbe"` nach «Hund vermisst oder gefunden», nur wenn der Kanton das Feld hat. Dafür `abschnitt_vermisst()` so verallgemeinern, dass beide Felder dieselbe Funktion benutzen. Die Sprungleiste der Kantonsseite (`sprungleiste()`, Texte unter `sprung`) bekommt den Eintrag nur, wenn der Kanton das Feld hat, wie bei `vermisst`. Kein Kanton hat das Feld in diesem Lauf: Nach dem Bau `git diff --stat` der erzeugten Seiten ansehen. Es ändern sich nur die Seiten des Bundes, die neue Themenseite, die Liste der Themen (Startseite, Kantonsseiten «Ein Thema, alle Kantone», Themenseiten «Weitere Themen») um den einen Eintrag, die Sitemap, das Verzeichnis der Suche (`assets/suche-*.json`) und das Quellenverzeichnis (neue Quellen des Bundes). Ändert sich an einer Kantons- oder Gemeindeseite mehr als der Eintrag in der Liste der Themen, stimmt etwas nicht.
  4. Themenseite `/thema/gewerbe/` in drei Sprachen über `seite_thema_feld()`, wie `/thema/vermisst/`: zuoberst die Karte des Bundes, darunter jeder Kanton mit dem Feld, für die übrigen der Verweis auf die Kantonsseite wie dort. Eintrag in `THEMEN` am Schluss.
  5. Texte in `TEXTE` für `de`, `fr`, `it`. Name des Themas: «Hunde betreuen und ausbilden als Beruf», «Garder et éduquer des chiens à titre professionnel», «Custodire ed educare cani per professione». Titel und Beschreibung der Seite nennen, wonach gesucht wird: Hundepension, Hundetagesstätte, Hundesitter, Hundeschule, Bewilligung. Französisch und Italienisch nach `handbuch/uebersetzungen.md`. Kein fester Text behauptet eine Pflicht, die nicht in der Karte des Bundes belegt ist.
  6. Test (`tests/seiten.js`) wie bei `vermisst`: Die Kantonsseite zeigt den Abschnitt genau dann, wenn ihre Datei das Feld hat. Die Themenseite gibt es in drei Sprachen, die Karte des Bundes steht zuoberst. Die Suche der Startseite findet mit «Hundepension» die neue Themenseite. `tests/tippflaechen.js` muss weiter ohne Ziel unter 40 Pixeln durchlaufen.
  7. Ansehen: die Themenseite in drei Sprachen als Bild, breit und mit 390 Pixeln Breite.
  8. Handbuch: `handbuch/generator.md` und der Punkt bei «Datenfelder Kanton» in `CLAUDE.md`. Lehnt die Umgebung die Änderung an `CLAUDE.md` ab: nicht wiederholen, im Protokoll festhalten, der Umbau gilt trotzdem als erledigt.
  9. Suche auf den Seiten (seit 28.11.2026, `handbuch/generator.md`): In `SYNONYME` je Sprache eine Gruppe für das Thema, mit den Wörtern, die Leute tippen, auch wenn sie auf keiner Seite stehen. Deutsch etwa hundepension, tierpension, hundetagesstatte, hundehort, hundesitter, hundesitting, hundebetreuung, dogwalker, hundezucht, zuchter, bewilligung. Französisch und Italienisch entsprechend (pension, garderie, élevage; pensione, asilo, allevamento), normiert ohne Akzente. Kein Wort, das als Wortanfang Fremdes trifft: dann mit «=» davor. Der neue Abschnitt der Kantonsseite kommt von selbst ins Verzeichnis (`h2`), prüfe es an der Themenseite.
  10. Startseite: Der Satz `start_vg_p` nennt die Zahl der Themen («Sieben Themen», «Sept thèmes», «Sette temi»). Mit dem achten Thema stimmt er nicht mehr: in allen drei Sprachen anpassen, am besten so, dass er keine Zahl mehr nennt.
  11. Telefon: Die Themenseite zeigt je Kanton eine Zeile zum Aufklappen wie `/thema/vermisst/`. Miss ihre Länge bei 390 Pixeln und nenne sie im Protokoll.
  12. Danach in Abschnitt 9.4 den Vermerk «wartet auf den Sonderlauf» streichen.

## Archiviert am 2026-11-28

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Zürich (2026-11-28)
- [x] Bern (deutsch und französisch) (2026-11-28)
- [x] Waadt (2026-11-28)
- [x] Aargau (2026-11-28)

## Archiviert am 2026-11-28

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] St. Gallen (2026-11-28)
- [x] Genf (2026-11-28)
- [x] Luzern (2026-11-28)
- [x] Tessin (2026-11-28)

## Archiviert am 2026-11-28

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Wallis (deutsch und französisch) (2026-11-28)
- [x] Freiburg (deutsch und französisch) (2026-11-28)
- [x] Thurgau (2026-11-28)

## Archiviert am 2026-11-28

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Solothurn (2026-11-28)
- [x] Graubünden, deutsch und italienisch (2026-11-28)
- [x] Basel-Stadt (2026-11-28)
- [x] Neuenburg (2026-11-28, nur Hundeerziehende für den obligatorischen Kurs)

## Archiviert am 2026-11-28

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Schwyz (2026-11-28)
- [x] Jura (2026-11-28)

## Archiviert am 2026-11-28

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Appenzell Ausserrhoden (2026-11-28)
- [x] Nidwalden (2026-11-28)
- [x] Obwalden (2026-11-28)

## Archiviert am 2026-11-29

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Appenzell Ausserrhoden: belegt am 2026-11-28 in einer Sitzung im Browser. Quelle: Seite «Tierschutzmeldungen und Findeltiere» des Veterinäramts beider Appenzell (`ar_vet_findeltiere`): Meldestelle für Findeltiere ist die Kantonspolizei.

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Basel-Landschaft: belegt am 2026-11-28 in einer Sitzung im Browser. Quelle: Seite «Tierschutz» des ALV, Abschnitt «Bewilligungspflichtige Tätigkeiten und Betriebe» (`bl_vet_tierschutz`), dazu `bl_hug` und `bl_vet_hunde`.

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Rheinfelden (AG): angelegt am 2026-11-28 in einer Sitzung im Browser. Quellen: Polizeireglement der Regionalpolizei Unteres Fricktal (Stand 1. September 2026) auf rheinfelden.tlex.ch, gelesen über die Schnittstelle der Sammlung, und die Seite «Hund an- und abmelden». Der Betrag der Hundetaxe fehlt noch. Hinweis: § 13 verlangt die Leine im Wald ohne Zeitraum, die Liste des Bussendepositums nennt den Wald nur für die Brut- und Setzzeit.
- [x] Reinach (BL): angelegt am 2026-11-28 in einer Sitzung im Browser. Quellen: Polizeireglement (in Kraft seit 1. Januar 2025, mit Ordnungsbussenliste) und Polizeiverordnung (in Kraft seit 25. Februar 2025, Hundegebühr CHF 150) auf reinach-bl.tlex.ch, gelesen über die Schnittstelle der Sammlung. Die alte Fassung vom 23. November 2015 gilt nicht mehr.
- [x] Ilanz/Glion (GR): angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quelle: Seite «Hundewesen» der Einwohnerkontrolle (Steuer, Meldung, Leine, Verbote, Kot) und Seite «Wolfspräsenz». Offen: Steuergesetz und Polizeigesetz der Gemeinde im Wortlaut (Gesetzessammlung, im Browser), widersprüchliche Fristen 14 und 30 Tage.
- [x] Worb (BE): angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Meldung «Hundetaxe 2026» (Archivliste, Adresse wandert), Seite «Hund - anmelden», Worber Post 06/2025, Bestattungs- und Friedhofreglement 2025. Offen: Leinenorte (Meldung vom 25. März 2026 nur als Aufruf gelesen), Gebührenverordnung.
- [x] Baar (ZG): angelegt am 2026-11-28 in einer Sitzung im Browser. Quellen: Hundereglement vom 19. Juni 1980 und die Verordnungen über Spielplätze und öffentliche Anlagen (2026) auf baar.tlex.ch, gelesen über die Schnittstelle der Sammlung, dazu die Seite «Hundesteuer». Weggelassen: Wachhunde (Reglement: halbe Steuer, Seite: CHF 40), Steuer beim Erwerb im Laufe des Jahres (Reglement: volle Steuer, Seite: keine Nachzahlungen), Kontrollmarke und Bussen nach dem alten Polizeistrafgesetz.
- [x] Cham (ZG): angelegt am 2026-11-28 in einer Sitzung im Browser. Quelle: Hundereglement vom 4. Dezember 2017 (Stand 1. Januar 2026) auf cham.tlex.ch, gelesen über die Schnittstelle der Sammlung. Die Anmeldung bei den Einwohnerdiensten fehlt noch (Seite der Gemeinde nicht gelesen).
- [x] Glarus Süd (GL): angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Seite «Hundewesen», Friedhofverordnung (Stand 2018), Verordnung über die Abfallbeseitigung (Stand 2017). Nachprüfen im Januar und Juli 2027: Die neue Abfallverordnung (Gemeindeversammlung 18. Juni 2026) tritt nach kantonaler Genehmigung in Kraft, Datum unklar (1. Januar oder 1. Juli 2027).
- [x] Flüelen (UR): angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Hundehalteverordnung vom 23. November 2006 (in Kraft seit 1. Januar 2007) und Merkblatt Hundesteuern. Offen: Benützungsordnungen der Schul- und Sportanlagen auf Hundeverbote prüfen, im Browser.
- [x] Saint-Imier (BE), französisch: angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Mitteilung «Obligations canines à Saint-Imier : rappel» vom 9. Juli 2025 (Taxe CHF 70 und CHF 40, Leine, Meldung, Kot), Règlement et tarifs sur les émoluments (Stand 2013), Règlement de police locale (Stand 1992), Directives der piscine plein air (2025). Offen: Taxe 2026 bestätigen (Budget 2026, Verordnung 670.2), Erlasse 5_88 (Plätze und öffentliche Gärten) und 7_15 (Friedhof) auf Hundeverbote prüfen, im Browser.
- [x] Onex (GE), französisch: angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Seiten «Promener son chien» (Freilaufzonen, Verbote) und «Obtenir une médaille de chien», Tabelle der centimes additionnels des Kantons (2021 bis 2025). Offen: Bussen, Ort der Hundezone in Les Evaux, Seiten «Déclarer mon chien» und «Annoncer un animal perdu ou trouvé» (für das Abrufwerkzeug nicht lesbar).
- [x] Delémont (JU), französisch: angelegt am 2026-11-29 in einer Sitzung im Browser. Quelle: Règlement communal concernant la garde et la taxe des chiens vom 25. November 2002 (Stand 2003) auf delemont.tlex.ch, gelesen über die Schnittstelle der Sammlung. Weggelassen: Betrag der Taxe (Budget 2026 nicht gelesen) und Bussen (der Tarif von 1993 verweist auf Artikel einer älteren Fassung des Reglements).
- [x] Develier (JU), französisch: angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Seite «Chiens» und Avis aux propriétaires de chiens vom 9. September 2025. Offen: Betrag der Taxe (Budget 2026, PDF), Verbotsorte, Bussen und Datum des Reglements (PDF «_signe», Datei 8365), im Browser lesen.

## Archiviert am 2026-11-29

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Milvignes (NE), französisch: angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Règlement général de police vom 10. September 2020 (gescanntes PDF, Art. 123, 126, 131, 132), Règlement d'exécution über Taxen von 2015, Seite «Arrivées, départs, identité». Offen: Höchstbetrag der Bussen (Art. 139, im Scan nicht lesbar) und Art. 131 und 132 im Browser gegenlesen, Friedhofsreglement 2020.
- [x] Schattdorf (UR): angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Hundehalteverordnung 30.31 (vom 29. November 1993, revidiert 30. April 2007) und Seite «Hundekontrolle». Keine Leinenpflicht im Wald, nur Aufsicht. Offen: Hundeverbote an bestimmten Orten (nur einmal gesucht).

## Archiviert am 2026-11-29

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Alpnach (OW): angelegt am 2026-11-29 in einer Sitzung (Unteragent, abgenommen). Quellen: Seite «Hundesteuer / Hunderegistrierung» der Finanzverwaltung und Alpnacher Blettli 04/2025 (Beitrag des Gemeinderats zum Halten von Hunden). Offen: Reglement über das Halten von Hunden und die Hundesteuer vom 16. April 1984 im Wortlaut.

## Archiviert am 2026-11-29

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Rapperswil-Jona (SG): angelegt am 2026-11-29 in einer Sitzung im Browser. Quellen: Polizeireglement auf rapperswil-jona.tlex.ch (Änderung in Kraft seit 1. April 2026, Art. 11 mit Leine im Wald vom 1. April bis 31. Juli), Reglement über die Schulanlagen (2010), Seite «Hundetaxe» (CHF 140).

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Le Landeron (NE), französisch: angelegt am 2026-11-29 (Steuer CHF 120, Anmeldung, Leine und Verbote nach Art. 136 aus zwei Mitteilungen der Gemeinde). Offen: Bussen und Wortlaut stehen im Reglement selbst (`landeron.ch/fileadmin/SICO/Landeron/Documents/Politique/Recueil_systematique/1_Ordre_et_securite_publique/1110_Reglement_Police_2024.pdf`), für WebFetch nicht abrufbar. Lesen, sobald das PDF vorliegt, dann die Mitteilungen als Quelle ersetzen.
- [x] Thal (SG): angelegt am 2026-11-29 (Hundereglement 2019, Polizeireglement Stand 2023, Seite «Hund an- und abmelden»).
- [x] Unterägeri (ZG): angelegt am 2026-11-29 aus Hundereglement, Hundeflyer (Stand 19. März 2024) und Seite «Hunde». Offen: die Hundeverordnung selbst (`unteraegeri.ch/_doc/5042062`, für WebFetch nicht freigegeben); die fremde Recherche nennt Schulplätze als Verbot, der Flyer führt die Schulareale unter Leinenpflicht. Ursprünglicher Hinweis: Reglement über das Halten von Hunden und die Erhebung der Hundesteuer vom 11. Dezember 2023, Verordnung vom 24. Januar 2024, Stand 27. März 2024 (Leine an Seepromenade, in Parks, Naturschutzgebieten; Verbote auf Spielplätzen, Schul- und Fussballplätzen, im Strandbad; Kulturland vom 16. März bis 31. Oktober) (unteraegeri.ch).

## Archiviert am 2026-11-29

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Am 2026-11-29 aus diesen Recherchen angelegt: Chêne-Bougeries, Thônex, Versoix, Veyrier, Bernex, Le Grand-Saconnex (GE), Wallisellen, Richterswil, Meilen (ZH), Pully (VD).

## Archiviert am 2026-11-29

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Ebenfalls am 2026-11-29 angelegt: Plan-les-Ouates (GE), Gland, Morges, Ecublens (VD), Stäfa (ZH), Boudry (NE).
- [x] Le Locle (NE) am 2026-11-29 angelegt.

## Archiviert am 2026-11-29

### BACKLOG.md, 9.1 Hund vermisst oder gefunden

- [x] Appenzell Innerrhoden: am 2026-11-29 in einer Sitzung ergänzt aus der Seite «Tierschutzmeldungen und Findeltiere» des Veterinäramts beider Appenzell (`ar_vet_findeltiere`): Kantonspolizei Appenzell Innerrhoden, Unteres Ziel 20, 9050 Appenzell, Telefon 071 788 97 00, dazu die STMZ. Der Lauf von 23:39 Uhr hatte wegen doppelten Starts nichts geändert, an `data/kantone/ai.json` lief nichts parallel.

## Archiviert am 2026-11-29

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Kriens (LU): am 2026-11-29 in einer Sitzung angelegt (Hundesteuer, Anmeldung bei der Einwohnerkontrolle, Hundekot-Säckli; Seiten der Stadt).
- [x] Langenthal (BE): am 2026-11-29 in einer Sitzung angelegt (Reglement und Verordnung über die Hundetaxe, Ortspolizei-Reglement 1972, Friedhofreglement Stand 2017).
- [x] Ittigen (BE): am 2026-11-29 in einer Sitzung angelegt (Reglement und Verordnung über die Hundetaxe 2013, Merkblatt vom 21. November 2025).
- [x] Hochdorf (LU): am 2026-11-29 in einer Sitzung angelegt (Hundesteuer CHF 120, Anmeldung, Hundekoteimer, Leine in der Gartenanlage Moosbünte).
- [x] Murten (FR): am 2026-11-29 in einer Sitzung als deutsche Originalfassung angelegt (Reglement über die Hundehaltung und die Hundesteuer vom 10. Mai 2023). Offen: Feld `uebersicht` für `fr_murten_hundereglement`, sobald die Seite `murten-morat.ch/reglemente/12895` lesbar ist.
- [x] Villars-sur-Glâne (FR): am 2026-11-29 in einer Sitzung angelegt (Reglement vom 4. Oktober 2018). Offen: Genehmigungsdatum der Direktion fehlt im veröffentlichten PDF.
- [x] Estavayer (FR): am 2026-11-29 in einer Sitzung angelegt (Reglement 2017). Offen: Meldefrist (Gemeinde 30 Tage, Kantonsdatei 10 und 15 Tage) und das Règlement de police 2023 nicht gelesen.
- [x] Renens (VD): am 2026-11-29 in einer Sitzung angelegt (Arrêté d'imposition 2025 bis 2027, Reglement der Association «Sécurité dans l'Ouest lausannois», eigenes Polizeireglement Art. 87 bis). Offen: Seiten von renens.ch für das Abrufwerkzeug nicht lesbar, Anmeldung fehlt.
- [x] Val-de-Travers (NE): am 2026-11-29 in einer Sitzung angelegt (Règlement de police 2019, geändert 2023, Arrêté concernant la taxe des chiens 2020, geändert 2021).
- [x] Kerns (OW): am 2026-11-29 in einer Sitzung angelegt (Hundereglement 2006, Stand 2013, Änderungen seit 1. Januar 2025).
- [x] Engelberg (OW): am 2026-11-29 in einer Sitzung angelegt (Reglement über die Hundehaltung und die Hundesteuer 2011, Tarif 2012).
- [x] Altdorf (UR): am 2026-11-29 in einer Sitzung angelegt (Hundehalteverordnung 30.31 vom 1. Juni 2017).
- [x] Bürglen (UR): am 2026-11-29 in einer Sitzung angelegt (Hundehalteverordnung 1994, Leinenpflicht im Schächenwald seit der Gemeindeversammlung vom 24. April 2025).
- [x] Erstfeld (UR): am 2026-11-29 in einer Sitzung angelegt (Verordnung über das Halten der Hunde und die Hundetaxen 1996, Stand 2006).
- [x] Locarno (TI): am 2026-11-29 in einer Sitzung angelegt (Ordinanza municipale sulla custodia dei cani 2014, Änderungen in Kraft seit 13. Mai 2026).

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Le Locle (NE), nachgeprüft am 2026-11-29: Leine und Bussen jetzt mit dem PDF des Règlement de police et des taxis (Édition du 30 mai 2024) belegt, Wortlaut gleich wie im Rapport de gestion. Neu: Busse CHF 60 bei nicht bezahlter Taxe (Arrêté du Conseil communal vom 17. Dezember 2025, in Kraft 1. Januar 2026). Offen: Anmeldestelle.

## Archiviert am 2026-11-29

### BACKLOG.md, 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

- [x] Uri (2026-11-29)

## Archiviert am 2026-12-02

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Haute-Sorne (JU), französisch: angelegt am 2026-12-02 aus der Seite «Chiens» der Gemeinde. Betrag der Taxe nicht gefunden, das Reglement (haute-sorne.ch/Htdocs/Files/v/6005.pdf) gab das Abrufwerkzeug nicht frei. Weggelassen: die Meldefrist von 10 Tagen, weil sie der Kantonsdatei widerspricht (30 Tage). Hinweis für alle jurassischen Gemeinden: Die Gemeinde legt die Taxe mit dem Budget fest und regelt Leine, Verbotsorte und Bussen in einem eigenen Reglement über Haltung und Taxe der Hunde.

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Büttikon (AG): angelegt am 2026-12-02 (Polizeireglement Stand 1. Januar 2016, § 25 Leine auch im Wald ohne Zeitraum; Mitteilung Hundekontrolle vom 9. April 2024).

## Archiviert am 2026-12-03

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Montreux (VD), französisch: Seite angelegt am 2026-12-03 (Règlement général de police der ASR, état au 10 avril 2025; Steuer CHF 100 laut Arrêté d'imposition 2026 bis 2027; Anmeldung).
- [x] Vevey (VD), französisch: Seite angelegt am 2026-12-03 (Règlement général de police der ASR, état au 10 avril 2025; Anmeldung). La Tour-de-Peilz ebenso.
- [x] Le Locle (NE), französisch: Seite angelegt (Commit c32ef202), am 29. November 2026 mit dem PDF des Règlement de police et des taxis (Édition du 30 mai 2024) nachgeprüft.

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Lenzburg (AG): Seite angelegt am 2026-12-03 (Polizeireglement der Regionalpolizei Lenzburg vom 1. April 2026, Pflanzgartenreglement, Anmeldung). Die Stadt nennt als Stichtag der Hundetaxe den 1. Mai, die Hundeverordnung (§ 21 Abs. 2) den 30. April: auf der Seite kein Datum.

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Gland (VD), nachgeprüft am 2026-12-03: Der Scan des Règlement communal de police hat bei Art. 32 und 33 denselben Wortlaut, er ist jetzt die Quelle. Neu: Steuer CHF 100 für 2026 (Arrêté d'imposition vom 2. Oktober 2025).
- [x] La Grande Béroche (NE), französisch: Seite angelegt am 2026-12-03 (Règlement de police vom 17. Februar 2020, Arrêtés vom 6. Dezember 2023 zu den espaces publics und zum Sentier du Lac, Anmeldung). Die Steuer fehlt, siehe `backlog/luecken.md`.
- [x] Prilly (VD), französisch: Seite angelegt am 2026-12-03. Für Prilly gilt das Règlement de police der Association «Sécurité dans l'Ouest lausannois» (2011), es hebt die Tierartikel 26 bis 34 des Polizeireglements der Gemeinde auf (die Notiz vom 29.11. war falsch). Dazu die Prescriptions municipales concernant les chiens von 1999 und die Ordnungsbussen (Art. 87bis, Fassung 2018). Steuer und Anmeldung fehlen, siehe `backlog/luecken.md`.

## Archiviert am 2026-12-05

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Wohlen (AG): zurückgestellt am 2026-11-19. Nur zwei lokale Angaben sicher belegt (Anmeldung bei der Regionalpolizei Wohlen ab 3 Monaten, Hundetaxe im Mai fällig). Die Leinenpflicht auf den Wegen beidseitig entlang der Bünz ist laut Mitteilung der Gemeinde vom 18. Juni 2025 rechtskräftig beschlossen, die Mitteilung nennt aber weder Abschnitt noch Beginn. Nächster Versuch: PDF der Mitteilung (wohlen.ch/aktuellesinformationen/2489401) und Polizeireglement von 2016 (wohlen.ch/_doc/1231864, am 19.11.2026 nicht abrufbar). Erledigt 2026-12-05: Seite angelegt aus Polizeireglement 2016, Bünz-Mitteilung und Seite Hundekontrolle (Abholdienst).
- [x] Pratteln (BL): zurückgestellt am 2026-11-20. Belegt sind nur Anmeldung (Schalter der Einwohnerdienste, innert 14 Tagen, Hunde ab 4 Monaten, Unterlagen laut Merkblatt) und eine Gebühr von CHF 120 aus dem Merkblatt der Gemeindepolizei vom 17. September 2022. Die Gebührenverordnung (2.4.1) wurde seither mehrmals neu gefasst, die nächste Fassung gilt ab 1. Januar 2027: Der Betrag ist deshalb nicht sicher. Das Reglement über die Hundehaltung (4.1.3, in Kraft seit 1. April 2006, pratteln.ch/_rte/information/2071360) mit Leinenorten und Zutrittsverboten und das PDF der Gebührenverordnung (pratteln.ch/_doc/7164151) gab das Abrufwerkzeug nicht frei. Das Polizeireglement 4.1.1 gilt seit 1. Juli 2026 (pratteln.ch/_rte/information/2893861, nicht gelesen), die Fassung unter _docn/1330941 ist nur der Entwurf. Hinweis aus externer Recherche vom 29.11.2026, ungeprüft: Reglement über die Hundehaltung Nr. 4.1.3, § 6 und 7, Stand 28.6.2021 (Leine an frequentierten Strassen, Fusswegen, Plätzen, Anlässen, Schularealen; Verbote unter anderem in Spiel-, Sport- und Grünanlagen, Finnenbahn, Vitaparcours, Schwimmbädern, Friedhöfen). Zwei PDF-Fassungen mit verschiedenem Stand. Erledigt 2026-12-05: Seite angelegt aus Hundereglement, Gebührenverordnung (Stand 1.1.2027: CHF 120) und Polizeireglement 2026 (Abholdienst).
- [x] Bellinzona (TI), italienisch: zurückgestellt am 2026-11-25. Nur zwei lokale Angaben belegt (Meldung innert 10 Tagen an die Polizia comunale, vicolo Muggiasca 1a, Formular Ausgabe September 2026. Tierverbot auf den Friedhöfen, Regolamento dei cimiteri Art. 11, vom Kanton genehmigt am 28. Oktober 2025). Die «Ordinanza municipale sulla custodia dei cani» ist auf bellinzona.ch erwähnt, aber nicht verlinkt, zwei Suchen fanden sie nicht. Betrag der Taxe und Dog Parks nicht belegt. Die Seite «Campagna cani» war nicht abrufbar. Hinweis aus externer Recherche vom 29.11.2026, ungeprüft: Ordinanza municipale sulla custodia dei cani (`bellinzona.ch/Ordinanza-municipale-sulla-custodia-dei-cani-270fbc00`): Hunde eingeschränkter Rassen nur einzeln führen. Erledigt 2026-12-05: Seite angelegt aus der Ordinanza municipale sulla custodia dei cani 2018 (Abholdienst).

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Capriasca (TI), italienisch: Ordinanza concernente i cani, Art. 9 und 10 (Hunde eingeschränkter Rassen nur einzeln, aree di sfogo mit Aufsicht) `capriasca.ch/Ordinanza-concernente-i-cani-3b4dda00`. Erledigt 2026-12-05: Seite angelegt aus der Ordinanza concernente i cani 2026 (Abholdienst).

## Archiviert am 2026-12-09

### BACKLOG.md, Tote Links

- [x] (ersetzt 2026-12-09, neue Adresse vom Abholdienst, Inhalt unverändert) `ar_vet_tierbetreuung` (Kanton AR, Feld `gewerbe`): TOT am 4.12.2026. Das Veterinäramt hat seine Seiten unter `…/veterinaeramt/tierschutz-und-tiere-halten/` neu geordnet, die neue Adresse ist `…/tierschutz-und-tiere-halten/tierheime-tierpensionen-und-tierbetreuung/`. WebFetch hielt die Freigabe an, am 5.12.2026 in die Abholliste eingetragen (`ar_vet_tierbetreuung_neu`). Erster Lauf ohne Ersatz.

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Saignelégier (JU), französisch: zurückgestellt am 2026-11-28, erneut am 2026-12-03. Die Seite «Règlements» führt das Hundereglement (`saignelegier.ch/FileDownload/Download/30`), das Polizeireglement von 2009 verweist darauf (Art. 44). Das Abrufwerkzeug gab das Reglement, «Quotité et taxes budget 2026» (Download/10665), «Détenteur de chiens» (Download/268) und den Fragebogen für neue Hunde nicht frei. Belegt ist nur die Anmeldung beim Contrôle des habitants, Rue de la Gare 18. Nächster Versuch im Browser. Angelegt am 2026-12-09 mit dem Text vom Abholdienst.
- [x] Mendrisio (TI), italienisch: zurückgestellt am 2026-11-28, erneut am 2026-12-03. Die Dokumentenliste der Stadt führt die OMCani (5.50.90.02) unter einer neuen Adresse (`jcr:6bf8d267…`, datiert 27. Oktober 2026), das Abrufwerkzeug gab sie nicht frei. Belegt: Registrierung bei der Polizia Città di Mendrisio, Via Franco Zorzi 1; Gebühr CHF 50 für das Zurückgeben gefundener Tiere (Gebührenverordnung 5.1.01.03); laut Medienmitteilung vom 13. November 2026 Pflicht, eine Wasserflasche mitzuführen (Art. 17 cpv. 1, Inkrafttreten nicht genannt). Die Seite «Cani» nennt noch CHF 75 und eine Busse von CHF 250, beides vor der Revision. Nicht angelegt, weil Leine, Verbote und Steuer fehlen. Nächster Versuch im Browser. Angelegt am 2026-12-09 mit dem Text vom Abholdienst.
- [x] Gambarogno (TI), italienisch: zurückgestellt am 2026-12-03. Die Hundeverordnung fand die Suche nicht, die Liste aller Erlasse (`gambarogno.ch/Tutti-i-regolamenti-e-le-ordinanze-del-Comune-di-Gambarogno-b1cb9e00`) gab das Abrufwerkzeug nicht frei. Im Albo steht ein «Volantino custodia cani» vom 8. Februar 2024. Nächster Versuch im Browser. Angelegt am 2026-12-09 mit dem Text vom Abholdienst.

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Riva San Vitale (TI), italienisch: Ordinanza sulla custodia dei cani e sulla tassa annuale (aggiornamento 2026), Leine für alle Hunde `rivasanvitale.ch/16-Ordinanza-sulla-custodia-dei-cani-e-sulla-tassa-annuale-aggiornamento-2026-a74d2a00`. Angelegt am 2026-12-09 mit dem Text vom Abholdienst.

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Binningen (BL): erfasst am 2026-12-10 aus dem Reglement über die Hundehaltung vom 26. Mai 1997 (Klickliste, Datei aus dem Ordner von Joss). Der Betrag der Gebühr fehlt, siehe `backlog/luecken.md`.
- [x] Glarus Nord (GL): erfasst am 2026-12-10 aus der Seite «Hundewesen» der Gemeinde (Klickliste, Stand der Seite 3. Dezember 2026).
- [x] Sierre (VS), französisch: erfasst am 2026-12-10 aus der Seite «Impôt sur les chiens» der Stadt (Klickliste, Stand der Seite 3. Dezember 2026). Das Règlement communal de police von 2008 bleibt weg, siehe `backlog/luecken.md`.

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] Düdingen (FR): Orte mit Leinenpflicht und Hundeverbot nachgetragen am 2026-12-10 aus dem genehmigten Reglement (Generalrat 4. Oktober 2021, genehmigt 11. Januar 2022) und dem Merkblatt vom 10. Dezember 2025. Beide Dateien verlinkt die Seite `duedingen.ch/reglemente/303185`.

### backlog/zulieferung.md, Klickliste für Joss

- [x] (geliefert und eingearbeitet am 10.12.2026) Binningen (BL): Hundehaltungsreglement, `https://www.binningen.ch/public/upload/assets/5962/Hundehaltungsreglement.pdf`. Die robots.txt der Website verbietet Programmen den Abruf (Abholdienst, 3. Dezember 2026).
- [x] (geliefert und eingearbeitet am 10.12.2026) Glarus Nord (GL): Seite Hundewesen, `https://www.glarus-nord.ch/online-schalter/einwohner-und-bestattungsamt/hundewesen.html/2603`. robots.txt verbietet den Abruf.
- [x] (geliefert und eingearbeitet am 10.12.2026) Sierre (VS): Seite «Impôt sur les chiens», `https://www.sierre.ch/fr/impot-chiens-1554.html`. robots.txt verbietet den Abruf.
- [x] (geliefert und eingearbeitet am 10.12.2026) Düdingen (FR): Reglement über die Hundehaltung und die Hundesteuer auf `https://www.duedingen.ch/reglemente`. Die Seite lädt ihre Liste mit einem Skript, der Abholdienst sieht keine Links.

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Zug (ZG): erfasst am 2026-12-10 aus der Benützungsordnung für die Seebäder (§ 7) und der Benützungsordnung Friedhof St. Michael (§ 11), Texte vom Abholdienst. Was fehlt, steht in `backlog/luecken.md`.

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] (überholt am 10.12.2026: Die Polizeiverordnung von 2004 ist seit dem 1. Juli 2024 ersetzt) Kloten (ZH), Ergänzung zum Eintrag oben: Polizeiverordnung 2004, Art. 56, Bussenliste Ziffer 4.6 (`kloten.tlex.ch/api/de/versions/149/pdf_file`): Leine ganzjährig im Wald, in öffentlichen Anlagen, an verkehrsreichen Strassen; CHF 30.

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Grenchen (SO): erledigt 2026-12-10 (Kette Abholdienst, Glied 1: Hundesteuer (CHF 130, Stand 2016), Mahngebühr, Anmeldung). Davor: zurückgestellt am 2026-11-21. Belegt ist nur die Anmeldung (Formular «Registrierung neue Hundehalter/in» an die Einwohnerkontrolle, Bahnhofstrasse 23, oder per E-Mail). Die Leinenpflicht in der Witi-Schutzzone mit der Ausnahme im Gebiet Breitholz steht in den kantonalen Zonenvorschriften (RRB von 1994 und 2005) und zählt nicht als lokale Angabe. Das «612 Reglement Hundesteuer» (grenchen.ch/_rtr/publikation_11966), der Onlinedienst «Hundekontrolle / Hundehalter» (_rtr/onlinedienst_36623) und die Lebenslage Hundesteuer (_rtr/thema_5041) gab das Abrufwerkzeug nicht frei. Nächster Versuch: diese drei Adressen über eine Suche erreichen.
- [x] Chiasso (TI): erledigt 2026-12-10 (Kette Abholdienst, Glied 1: Ordinanza vom 16. Juni 2026). Davor: italienisch: zurückgestellt am 2026-11-28, nur zwei lokale Angaben belegt (Anmeldung per Mail an die Polizia comunale, Auslaufzone im Parco del Penz). Nächster Versuch im Browser: «Ordinanza municipale sui cani» (`https://www.chiasso.ch/wp-content/uploads/2026/06/Ordinanza-municipale-sui-cani.pdf`), Faltblatt «CAN-CAN YOGA» (`https://www.chiasso.ch/wp-content/uploads/2026/09/Pieghevole-Cani-1.pdf`) und Merkblatt 2026 (`https://www.chiasso.ch/wp-content/uploads/2026/08/Cani_informazioni-procedura_2026_2.pdf`), alle verlinkt auf `https://www.chiasso.ch/documenti/ordinanze/` und `https://www.chiasso.ch/documenti/formulari/polizia-comunale/`. Hinweis aus externer Recherche vom 29.11.2026, ungeprüft: Ordinanza municipale sui cani (PDF 06/2026): Leine für Hunde jeder Grösse auf dem ganzen Gemeindegebiet, Verbot auf den Grünflächen der Gemeindeschulen und Altersheime und genannter Anlagen, Hunde eingeschränkter Rassen nur einzeln, Wasserflasche mitführen (Art. 11).
- [x] Ascona (TI): erledigt 2026-12-10 (Kette Abholdienst, Glied 1: Ordinanza 1.1.4 (2026)). Davor: italienisch: zurückgestellt am 2026-12-03. Die Ordinanza 1.1.4 ist ein Scan ohne Textschicht, das Abrufwerkzeug liefert nichts. Belegt: Die Polizia comunale führt AMICUS (Viale Bartolomeo Papio 10), und laut Kommuniqué vom 14. August 2026 gilt die Pflicht, eine Wasserflasche mitzuführen (Art. 11 cpv. 5). Nächster Versuch: PDF im Browser holen und mit Texterkennung lesen.
- [x] Collina d'Oro (TI): erledigt 2026-12-10 (Kette Abholdienst, Glied 1: Ordinanza Custodia e tassa cani (2026) und Aree di svago). Davor: italienisch: zurückgestellt am 2026-12-03. Ein Entwurf mit nur drei schwachen Angaben (Leine an Buvette und Terrasse des Centro sportivo, Tierverbot im Centro ricreativo, Anmeldung beim Sportello di cancelleria in Montagnola) wurde nicht angelegt. Die Ordinanza Custodia e tassa cani (`collinadoro.swiss/Ordinanza-Custodia-e-tassa-cani-54465500?i=1`) und die Ordinanza Aree di svago (`collinadoro.swiss/Ordinanza-Aree-di-svago-b0b0de00?i=1`) gab das Abrufwerkzeug nicht frei. Die Seiten der Gemeinde nennen CHF 75 (Stand Dezember 2025), laut fremder Recherche setzt die Fassung 2026 CHF 100 fest. Nächster Versuch im Browser.

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Courgenay (JU), französisch: zurückgestellt am 2026-12-03. Belegt: Taxe CHF 45 im Ort und CHF 35 ausserhalb (Seite «Taxes communales», ohne Jahr), Anmeldung innert 30 Tagen bei der Gemeinde (Seite «Chiens»), Rue Pierre-Péquignat 4. Das Reglement (`courgenay.ch/_doc/2222042`, Fassung 2005) gab das Abrufwerkzeug nicht frei. Die Angabe einer fremden Recherche, die Gemeindeversammlung vom 12. November 2025 habe ein neues Hundereglement behandelt, stimmt nicht (Versammlung am 8. Dezember 2025, Protokoll ohne Hunde). Offen: Protokoll vom 8. Juni 2026. Nächster Versuch im Browser. Erledigt am 2026-12-10 (Kette Abholdienst, Glied 2, Texte vom Abholdienst).
- [x] Le Noirmont (JU), französisch: zurückgestellt am 2026-12-03. Belegt sind Verbote (Art. 15), Kot (Art. 16) und Bussen von CHF 50 bis 1000 (Art. 22), wörtlich im Gemeindeblatt «Le Noirmont Info» Nr. 43 (Dezember 2021), und die Adresse Rue du Doubs 9. Nicht angelegt: Die Leinenpflicht (Art. 15 Abs. 2) ist nicht belegt, und die Seite «Règlements» führt ein neues «Règlement de sécurité locale (2026)», das Hunderegeln enthalten kann. Beide PDF und «Règlement chiens_2003.pdf» im Browser lesen. Erledigt am 2026-12-10 (Kette Abholdienst, Glied 2, Texte vom Abholdienst).

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Arosa (GR): Polizeigesetz 610.100 vom 3. März 2024, Art. 44, Reglement 610.110, Stand 1. September 2026, Art. 19 (Leine ganzjährig im Wald, am Waldrand, in Wildruhezonen und beweideten Gebieten; Verbote). Zurückgestellt am 2026-12-02: Polizeigesetz (gemeindearosa.ch/_docn/5661181/…ab_01.12.2024.pdf) und Gebührentarif lieferten keinen Text, das Reglement 610.110 (_docn/6876793) gab client_error. Belegt ist nur, dass die Gemeindepolizei die Hundekontrolle führt. Nächster Versuch: im Browser von Joss lesen. Erledigt am 2026-12-10 (Kette Abholdienst, Glied 2, Texte vom Abholdienst).

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Courrendlin (JU), französisch: zurückgestellt am 2026-12-03. Belegt sind nur die Taxe von CHF 80 für 2026 (Präsentation und Protokoll der Gemeindeversammlung vom 8. Dezember 2025) und die Rechnung im Mai. Das Reglement (`courrendlin.ch/Htdocs/Files/v/8637.pdf/Reglement-concernant-la-garde-et-la-taxe-des-chiens.pdf`, verlinkt auf «Règlements communaux») und die Seiten «Taxe chiens» und «Détention d'animaux» gab das Abrufwerkzeug nicht frei. Nächster Versuch im Browser. Erledigt am 2026-12-10 (Kette Abholdienst, Glied 2, Texte vom Abholdienst).

## Archiviert am 2026-12-10

### backlog/zulieferung.md, Bestellt am 3. Dezember 2026

- [x] (ersetzt am 10.12.2026 durch die Pakete M1 bis M3) Teil C (Manus): PDF für JU (Courrendlin, Saignelégier, Courgenay, Le Noirmont, Courtételle, Alle), NE (La Grande Béroche, Boudry), BE (Tramelan), VD (Vevey, La Tour-de-Peilz, Prilly), VS (Sierre), FR (Marly) und TI (Ascona, Gambarogno, Collina d'Oro, Mendrisio, Minusio, Bellinzona, Chiasso; zweite Priorität Capriasca, Losone, Riva San Vitale, Gordola, Blenio, Caslano).
- [x] (ersetzt am 10.12.2026 durch die Pakete C1 bis C3) Teil D (ChatGPT, Agent-Modus): PDF für Wohlen, Lenzburg (Friedhof), Pratteln, Binningen, Amriswil, Weinfelden, Solothurn, Grenchen, Biberist, Freienbach, St. Moritz, Arosa, Wil, Uzwil, Horgen, Kloten, Richterswil (Bussen, Schönenwirt), Muri bei Bern, Münsingen, Stadt und Kanton Zug, Glarus Nord, Thayngen, Beringen, Arth, Landquart, Naters, Visp, Sachseln, Riehen, Tafers, Düdingen.
- [x] (ersetzt am 10.12.2026 durch die Pakete S1 bis S6) Teil G (Grok): Hundesteuer 2027 aller Gemeindeseiten ausser Aargau (dort kantonal).

## Archiviert am 2026-12-10

### backlog/zulieferung.md, Bestellt am 10. Dezember 2026

- [x] Paket M1 (Manus): geliefert am 10.12.2026, 14 Gemeinden, im Vorrat `backlog/adressen.json`. Montreux und Veytaux haben laut Lieferung nicht fusioniert (Veytaux lehnte am 22. September 2024 ab): ungeprüft.
- [x] Paket M2 (Manus): geliefert am 10.12.2026, 14 Gemeinden, im Vorrat.
- [x] Paket C2 (ChatGPT): geliefert am 10.12.2026, 22 Gemeinden, im Vorrat. Nicht erreichbar waren Therwil, Nidau, Evilard/Leubringen und die Reglemente von Muri bei Bern.
- [x] Paket C3 (ChatGPT): zweimal geliefert am 10.12.2026, 20 Einträge, im Vorrat. Die zweite Lieferung fand zusätzlich die Reglemente von Giswil und Tafers.

## Archiviert am 2026-12-10

### backlog/zulieferung.md, Bestellt am 10. Dezember 2026

- [x] Pakete S1 bis S6 (Grok, Gemini): alle geliefert am 10.12.2026. S3 (JU, LU, NE, OW, SG) fand keine Änderung und bei den meisten Gemeinden keine Quelle für 2027. Was aus den anderen zu prüfen ist, steht in `backlog/luecken.md` (Suchwort «Paket S»).

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] (2026-12-10, Kette Vorrat, Glied 1: Karte «Friedhof» aus § 11 Abs. 2 des Reglements vom 23. September 2004, Text vom Abholdienst) Lenzburg (AG), Friedhof: Das Polizeireglement nennt den Friedhof als Leinenort (§ 17 Abs. 3), gibt aber dem Bestattungs- und Friedhofsreglement Vorrang (§ 1 Abs. 2). Das Reglement (`lenzburg.ch/_rtr/publikation_492796`) gab das Abrufwerkzeug nicht frei. Bis es gelesen ist, steht der Friedhof nicht auf der Seite.

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Birsfelden (BL): Reglement über die Hundehaltung Nr. 8.3-1, § 4, Stand 1. Januar 2018 (Leine auf Schularealen, Sportanlagen, Spielplätzen, in Naturschutzgebieten). Erledigt am 2026-12-10 (Kette Vorrat, Glied 2).
- [x] Oberwil (BL): Hundereglement vom 16. Juni 2014, § 5 (Leine an verkehrsreichen Strassen). Erledigt am 2026-12-10 (Kette Vorrat, Glied 2): Reglement vom 30. März 2011 (geändert 2016), Hundegebühr CHF 140, Ordnungsbusse Leine CHF 100.

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Marly (FR), französisch: Règlement sur la détention et l'imposition des chiens B0-4 vom 30. August 2016, Art. 7, 8 und 15, Arrêté vom 14. Februar 2017 mit Zonenkarte (Leine auf dem öffentlichen Gemeindegebiet, Verbote in Schul-, Gemeinde- und Kirchengebäuden, Bussen CHF 20 bis 1000) (marly.ch). Zurückgestellt am 2026-12-02: Belegt ist nur die Steuer CHF 80 pro Hund und Jahr (Seite «Impôts spéciaux»). Reglement (Nummer 3-08, nicht B0-4) und Arrêté (marly.ch/fileadmin/user_upload/2016_08_30_3-08_…pdf und 2017_02_14_3-08_…pdf) gab das Abrufwerkzeug nicht frei, der Plan «zones chiens» war nicht auffindbar. Marly Info 1-2017 nennt nur das Inkrafttreten am 1. Januar 2017. Erledigt 2026-12-10 (Kette Vorrat, Glied 3).
- [x] Bonaduz (GR): Bussenliste `bonaduz.tlex.ch/app/de/texts_of_law/5.1-2` (Leinenpflicht im Siedlungsgebiet, Art. 17 Abs. 2 des Polizeigesetzes). Erledigt 2026-12-10 (Kette Vorrat, Glied 3).
- [x] Oberägeri (ZG): Hundehaltungs- und Hundesteuerreglement `oberaegeri.tlex.ch/app/de/texts_of_law/8.3-1` (Leine in gemeindlichen Gebäuden, öffentlichen Anlagen, Naturschutzgebieten; im Wald widersprüchlich: Sichtdistanz und ganzjährige Leine im selben Absatz; Kulturland). Erledigt 2026-12-10 (Kette Vorrat, Glied 3).

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Broc (FR), französisch: Règlement sur les chiens `https://www.broc.ch/sites/default/files/2021-01/RE_CHIENS.pdf` (Leine in Wohnquartieren, auf Wegabschnitten, Spielplätzen, Zuschauerzonen; Verbote im Schul-, Kirch- und Friedhofsbereich und auf Sportplätzen). Erledigt 2026-12-10 (Kette Vorrat, Glied 3).
- [x] Bonaduz (GR), Ergänzung zum Eintrag oben: Polizeigesetz Art. 17 Abs. 2 als PDF `bonaduz.tlex.ch/api/de/versions/90/pdf_file` («Innerhalb des überbauten Dorfgebietes sind Hunde an der Leine zu führen»). Erledigt 2026-12-10 (Kette Vorrat, Glied 3).

## Archiviert am 2026-12-10

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Aesch (BL), angelegt 2026-12-10 (Kette Vorrat, Glied 4; Betrag der Gebühr fehlt, Gebührenordnung 8.3-1.2 in der Abholliste): Verordnung zum Hundereglement `aesch-bl.tlex.ch/app/de/texts_of_law/8.3-1.1` (Leine von April bis Juli auch entlang des Birsufers), Bussen `…/5.1-1` (CHF 100). Wartet auf den Abholdienst seit 2026-12-10: Die Verordnung (bereit) trägt nur die Leinenorte, Reglement 8.3-1 und Bussen 5.1-1 sind in die Abholliste eingetragen.
- [x] Sissach (BL), angelegt 2026-12-10 (Kette Vorrat, Glied 4): Hundereglement `sissach.tlex.ch/app/de/texts_of_law/76.2`, § 4 (Leine an verkehrsreichen Strassen).

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Sissach (BL), Ergänzung zum Eintrag oben, erledigt 2026-12-10 (die Seite der Gemeinde nennt keinen Bussenbetrag, keiner auf der Seite): Anmeldung innert 14 Tagen (§ 6), Busse durch den Gemeinderat; eine Recherche nennt CHF 200 aus einem Änderungsdokument.
- [x] Hochwald (SO), angelegt 2026-12-10 (Kette Vorrat, Glied 4, Steuer aus dem Meldeblatt): Polizeireglement gültig ab 1. Januar 2025, § 13 (Leine vom 1. April bis 31. Juli auch auf Wiesen) `https://www.hochwald.ch/download/OQerwHE9hLU/Polizeireglement.pdf`.

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Walchwil (2026-12-11, Glied 5: `https://gassi-kompass.ch/zg/walchwil/`). - [ ] Menzingen (ZG): Walchwil Reglement über das Halten von Hunden (PDF `walchwil.tlex.ch/api/de/versions/69/pdf_file`: Leine in gemeindlichen Gebäuden, öffentlichen Anlagen, Naturschutzgebieten, Kulturland). Menzingen Reglement (Leine im öffentlichen Raum, auf Wegen entlang von Kulturland vom 1. März bis 31. Oktober).

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] (2026-12-11, Glied 5, Abholdienst) Sachseln: Leine, Leinenpflicht im Wald mit Zeitraum, Hundekot und Bussen fehlen. Sie stehen in der Verordnung über das Halten von Hunden und die Hundesteuer vom 11. November 1991 (`https://www.sachseln.ch/_doc/3260675`, verlinkt auf `https://www.sachseln.ch/reglemente/3506`), die WebFetch am 28.11.2026 nicht freigab. Im Browser lesen und das Feld `hinweis_heute` setzen, wenn die Gemeinde im Wald strenger ist als der Kanton.

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Boudry (NE), nachprüfen: Am 2026-12-03 mit den Arrêtés zur Hundetaxe (2005 und 2025) ergänzt. Offen: Der Recueil systématique verlinkt das Règlement de police vom 21. Mai 1987 unter `…/Documents/2026/dossiers_pdf/19870521_CG_Reglement_de_police.pdf`, das Abrufwerkzeug gab die Datei nicht frei. Mit der Fassung im Ordner 2022 (Quelle `ne_boudry_police`) vergleichen. Offen sind auch die Reglemente zum Schwimmbad Vauvilliers und zu den Sportanlagen Buchilles. Erledigt 2026-12-11 (Kette Vorrat, Glied 6): Fassung im Recueil 2026 abgeholt, Hundekapitel stimmt mit der Seite überein, Quelle auf die neue Adresse umgestellt. Schwimmbad Vauvilliers: Hundeverbot ergänzt. Sportanlagen Buchilles: nichts zu Hunden.

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Amriswil (TG): zurückgestellt am 2026-11-17. Nur die Meldestelle belegt (Hundekontrollstelle der Einwohnerdienste). Die Seite der Stadt nennt weder Steuerbetrag noch Orte, die Mitteilung zu den Hundesteuer-Rechnungen war nicht abrufbar. Erledigt am 2026-12-11 (Abholdienst): Seite mit Steuer, Hundekontrollstelle und Leine Tellenfeld.
- [x] St. Moritz (GR): zurückgestellt am 2026-11-21. Lesbar war nur die Fassung des Polizeigesetzes von 2017 (Art. 14: Leine in Verwaltungsgebäuden, auf Schul- und Kindergartenarealen, Kinderspielplätzen, Sportanlagen, Friedhöfen und in Parkanlagen, Kot, Meldung innert 14 Tagen bei der Gemeindepolizei, Busse Fr. 50 bis 5000, Hundesteuer CHF 150 im Anhang). Die Gesetzessammlung verlinkt eine Teilrevision vom 26. November 2025, in Kraft seit 1. Februar 2026, die nicht abrufbar war. Ohne die geltende Fassung nichts veröffentlicht. Hinweis aus externer Recherche vom 29.11.2026, ungeprüft: Polizeigesetz vom 12.2.2017, Änderungen 25.2.2021 und 30.6.2022, Art. 14 Abs. 1 (Leine in Verwaltungsgebäuden, Schul- und Kindergartenarealen, Spielplätzen, Sportanlagen, Friedhöfen, Parks), amtliche Fassung 04/2025 auf gemeinde-stmoritz.ch. Erledigt am 2026-12-11: geltende Fassung des Polizeigesetzes (in Kraft seit 1. Februar 2026, Art. 14 unverändert) und Steuergesetz von der Gesetzessammlung gelesen, Seite angelegt.

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Hinwil (ZH): Natur- und Landschaftsschutzverordnung SR 760.1 vom 14. November 2018, geändert 13. September 2023, Art. 4 (Leinenzwang in den Schutzzonen I, IR und II). Erledigt am 2026-12-11 (Abholdienst): Seite mit Abgabe, Anmeldung, Gebühren, Hundekot. Die Natur- und Landschaftsschutzverordnung ist nicht gelesen, offen als Lücke.

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Bremgarten (AG): Polizeireglement 2008, Leine ganzjährig im Wald und am Waldrand (prüfen, ob noch gültig). Erledigt am 2026-12-11 (Abholdienst, Stand des Reglements 10.3.2014): Seite angelegt.

### backlog/zulieferung.md, Bestellt am 10. Dezember 2026

- [x] Paket C1 (ChatGPT), erster Teil, geliefert am 11.12.2026 um 00:19 Uhr und im Vorrat (Uzwil dünn, Arosa steht schon): Horgen, Hinwil (ZH), Wil, Uzwil, Rorschach (SG), Weinfelden, Romanshorn (TG), St. Moritz, Arosa, Thusis, Zizers, Klosters (GR), Stein am Rhein (SH). Geliefert am 10.12.2026 und im Vorrat ist die Ergänzung: Kloten, Amriswil, Herisau, Teufen, Heiden, Speicher, Thayngen. Uzwil: Das neue Polizeireglement ist laut Lieferung erst ein Entwurf (Referendum im ersten Quartal 2027).

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] St. Margrethen (SG), erledigt am 2026-12-11 (Kette Vorrat, Glied 9; die vier Spielplätze im Anhang unter «Leinenpflicht» widersprechen dem Verbot in Art. 4 und sind weggelassen): Hundereglement Art. 3 und 4 `https://www.stmargrethen.ch/public/upload/assets/1974/Hundereglement%20v3%20Druckexemplar.pdf` (Leine auf verkehrsreichen Strassen, Wegen, Trottoirs, Plätzen, in Naturschutzgebieten; Verbote auf Friedhöfen, Pausenplätzen, im Strandbad Bruggerhorn, auf Sportfeldern und Spielplätzen).

### backlog/luecken.md, Offene Lücken

- [x] `data/fr-ch/gemeinden/ne/la-grande-beroche.json`: Die Steuer fehlt. Erledigt am 2026-12-11 (Kette Vorrat, Glied 8): CHF 90, Ziff. 4.7, am Seitenbild geprüft. Die Seite der Gemeinde nennt CHF 90, das Taxreglement vom 11. Dezember 2017 keinen Betrag. Der Abholdienst hat das «Arrêté d'exécution concernant la perception de divers taxes et émoluments communaux» geholt (`python3 tools/abholen.py --text ne_grandeberoche_taxes --suche chien`): Ziffer 4.7 nennt laut Texterkennung «Taxe annuelle par chien CHF 90.00». Es ist ein Scan: Betrag, Datum und Stand am Seitenbild prüfen, dann die Karte ergänzen.
- [x] Gemeinde Landquart: Polizeigesetz, Steuergesetz, Friedhofordnung und Benützungsreglement für Flur- und Waldwege im Wortlaut lesen (landquart.ch/gesetze/gesetzesgrundlagen, am 2026-11-18 nicht abrufbar). Bisher ist Art. 50 Polizeigesetz nur über die Mitteilung des Gemeindepolizeiamts belegt. Meldefrist, Leinenpflicht, Verbote und Bussen ergänzen. Erledigt am 2026-12-11 (Kette Vorrat, Glied 8): Polizeigesetz 2012 Art. 46 bis 55 und Friedhofordnung 2014 über den Abholdienst gelesen, Steuergesetz nennt keine Hundesteuer, Flur- und Waldwege nennen keine Hunde.

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] `data/gemeinden/gr/landquart.json`, Karte Hundetaxe: «höchstens CHF 600, also für fünf Hunde». Der Zusatz ist eine eigene Rechnung, mit der Quelle vergleichen. Erledigt am 2026-12-11: Art. 47 Polizeigesetz nennt «Fr. 600.-- (5 Tiere)».

### backlog/zulieferung.md, Klickliste für Joss

- [x] St. Margrethen (SG): Hundereglement, `https://www.stmargrethen.ch/public/upload/assets/1974/Hundereglement%20v3%20Druckexemplar.pdf`. Die robots.txt der Website verbietet Programmen den Abruf (Abholdienst, 10. Dezember 2026). Geliefert am 11.12.2026 um 00:49 Uhr, Text auf dem Zweig `geliefert` (`sg_stmargrethen_hundereglement`).
- [x] Zermatt (VS): Polizeireglement, `https://gemeinde.zermatt.ch/pdf/reglement/Polizeireglement2022.pdf` (Übersicht `gemeinde.zermatt.ch/reglemente`). Der Server antwortete dem Abholdienst mit 429 (10. Dezember 2026). Gesucht: Bestimmungen zu Hunden und Bussen. Die Seite Zermatt steht schon, das Reglement wäre eine Ergänzung. Geliefert am 11.12.2026 um 00:49 Uhr, Text auf dem Zweig `geliefert` (`vs_zermatt_polizeireglement`).
- [x] Binningen (BL): Gebührenordnung, `https://www.binningen.ch/public/upload/assets/5989/Geb%C3%BChrenordnung.pdf`. Laut Paket S1 steht dort «Erster und jeder weitere Hund CHF 140». robots.txt verbietet Programmen den Abruf. Geliefert am 11.12.2026, Text auf dem Zweig `geliefert` (`bl_binningen_gebuehren`).
- [x] Dokumente, bei denen die Website am 10.12.2026 die Verbindung des Abholdienstes nicht annahm: Interlaken (vier, `be_interlaken_v1` bis `v4`), Solothurn (drei, `so_solothurn_v3` bis `v5`), Illnau-Effretikon (`zh_illnaueffretikon_v1`), Arlesheim (`bl_arlesheim_v1`). Die Adressen stehen in `backlog/abholliste.json`, Joss hat die Links am 11.12.2026 erhalten. Der Abholdienst versucht es täglich weiter. Legt Joss die Dateien in seinen Ordner, liest Claude sie in einer Sitzung dort. Geliefert am 11.12.2026 um 00:42 Uhr, Text auf dem Zweig `geliefert`.

## Archiviert am 2026-12-11

### BACKLOG.md, Tote Links

- [x] `ag_aarau_merkblatt` und `ag_aarau_anmeldung` (Aarau, Karten Anmeldung und Hundetaxe): ersetzt am 11.12.2026 (Kette Vorrat, Glied 10) durch die Seite «Hundehaltung» (`aarau.ch/leben/98332`) und das Merkblatt `_docn/7147873`, beide vom Abholdienst, Angaben unverändert. TOT am 4.12.2026. Die Suche fand ein neueres Merkblatt (`aarau.ch/public/upload/assets/13067/…`, Juli 2024), aarau.ch gibt WebFetch nicht frei. Am 5.12.2026 in die Abholliste eingetragen (`ag_aarau_merkblatt_neu`), der Abholdienst meldet auch diese Adresse als TOT (404), Eintrag gestrichen. Zweiter Lauf ohne Ersatz (9.12.2026: Suche findet nur die toten Adressen und ein Merkblatt AMICUS von 2019).

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Freienbach (SZ): erledigt am 2026-12-11 (Kette Vorrat, Glied 10, Merkblatt und Seite «Hundesteuer» vom Abholdienst). Früher: zurückgestellt am 2026-11-17. Das Merkblatt Hundehaltung der Gemeinde ist ein PDF ohne lesbaren Text, die Seite dazu war nicht abrufbar.

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] Illnau-Effretikon (ZH), Paket S6 (erledigt 2026-12-11, Kette Vorrat, Glied 10: CHF 170, nach dem 30. Juni CHF 85, Kursermässigung CHF 50): Die Seite nennt CHF 150 mit Stand 2019. Laut Lieferung beantragte der Stadtrat im Sparpaket 2026, die Hundeabgabe per 1. Januar 2026 auf CHF 170 zu erhöhen (`ilef.ch/_doc/6305266`, auf der Abholliste, Rang 1). Beschluss und geltendes Gebührenreglement prüfen, Betrag anpassen.
- [x] Zermatt (VS): erledigt 2026-12-11 (Kette Vorrat, Glied 10): Das von Joss gelieferte Polizeireglement (Urversammlung 8. Juni 2021, homologiert 26. Januar 2022) enthält keine Bestimmung zu Hunden, nur allgemeine Bussen von CHF 10 bis 5000. Seite unverändert. Früher: Polizeireglement 2022 nicht gelesen (Abholdienst: Antwort 429), steht auf der Klickliste in `backlog/zulieferung.md`. Der Plan «Leinenpflicht Zermatt Dorf» trägt kein Datum (2026-12-10, Kette Vorrat, Glied 2). Entscheid von Joss vom 11. Dezember 2026, 00:06 Uhr: «zermatt lassen». Die Angaben aus der Seite «Hundehaltung» (Quelle `vs_zermatt_hundehaltung`) bleiben. Die Regel gilt unverändert: Was der Abholdienst als «ABGEWIESEN» oder «ROBOTS» meldet, holt kein anderes Werkzeug.

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Giswil (OW): Nachtrag zum Reglement über das Halten von Hunden und die Hundesteuer vom 17. September 2018, in Kraft seit 1. Januar 2020, Art. 3, 4 und 18 (Leine auf öffentlichen Plätzen, Strassen, Trottoirs, Spazierwegen; Verbote) (giswil.ch). Erledigt 2026-12-11 (Parallel-Lauf vorrat-1).

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Dornach (SO): Hundesteuer CHF 165 ab 1. Januar 2026 inklusive CHF 35 Kanton. Ganzjährige Leine im Wald nur laut Lokalmedium: Polizeireglement Dornach lesen. Erledigt 2026-12-11 (Parallel-Lauf vorrat-2).
- [x] Tafers (FR): Reglement über die Hundehaltung vom 10. Oktober 2022, in Kraft seit 1. Januar 2023: Leine ganzjährig auf Trottoirs, öffentlichen Plätzen, Spielplätzen, Schulhausarealen und Friedhöfen (Art. 7 Abs. 2), Gemeindesteuer CHF 30 (Art. 12), Bussen CHF 20 bis 1'000 (Art. 14). Plaffeien (FR): Gemeindesteuer CHF 40. Erledigt 2026-12-11 (Parallel-Lauf vorrat-1).

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Losone (TI), italienisch: Ordinanza per i possessori di cani Nr. 1.4, Art. 10, zwei Freilaufzonen (Maggia-Ufer zwischen Parco del Meriggio und Ponte Maggia, Zone Canaa) (losone.ch). Erledigt 2026-12-11 (Parallel-Lauf vorrat-3).

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Tramelan (BE), französisch: zurückgestellt am 2026-11-29. Belegt ist nur, dass die Police administrative AMICUS nachführt (Rapport de gestion 2025, S. 27 und 28). Règlement de police und Règlement concernant les émoluments (Revision vom 25. Februar 2013, enthält laut Protokoll des Conseil général die taxe des chiens) nicht gefunden. Die HTML-Seiten von tramelan.ch (Droit communal, Inspectorat de police, Sécurité publique) liefern dem Abrufwerkzeug «client_error», die PDF unter `www.tramelan.ch/images/` gehen. Nächster Versuch: Seite «Droit communal» im Browser öffnen und die PDF-Adressen der beiden Reglemente übernehmen. Hinweis aus externer Recherche vom 3.12.2026, ungeprüft: Tramelan nennt nur den Rahmen CHF 50 bis 150, Reglement von 2011. Erledigt 2026-12-11 (Parallel-Lauf vorrat-4).
- [x] La Neuveville (BE), französisch. Hinweis aus externer Recherche vom 3.12.2026, ungeprüft: Steuer CHF 100, Reglement von 2010. Erledigt 2026-12-11 (Parallel-Lauf vorrat-4).

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Sauge (BE), französisch: Règlement de police communale 01_2018, Art. 84 Abs. 2 (Leine in öffentlichen Anlagen und Parks). Erledigt 2026-12-11 (Parallel-Lauf vorrat-7).

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Val Terbi (JU), französisch: Règlement sur la taxe et la garde des chiens (Leine auf der voie publique, Verbote auf Spielplätzen, Friedhöfen, Schulanlagen). Erledigt 2026-12-11 (Parallel-Lauf vorrat-8).

## Archiviert am 2026-12-11

### backlog/gemeinden.md, Gemeinden nach Grösse

- [x] Vevey und La Tour-de-Peilz (VD), Steuer der Gemeinde fehlt. Vevey: Arrêté d'imposition 2026 (`vevey.ch/sites/default/files/2026-11/Arret%C3%A9%20d%27imposition%202026.pdf`, verlinkt auf der Seite «Service des finances») gab das Abrufwerkzeug nicht frei. La Tour-de-Peilz: belegt ist nur der Antrag im Préavis 23/2024 (CHF 100 für 2025 und 2026), nicht der angenommene Beschluss. Weitere Gemeinden der ASR mit demselben Reglement: Blonay - Saint-Légier, Chardonne, Corseaux, Corsier-sur-Vevey, Jongny, Veytaux. Vevey erledigt am 2026-12-11 (Kette Vorrat, Glied 8): CHF 150 aus dem Arrêté d'imposition 2026 über den Abholdienst. Offen bleibt La Tour-de-Peilz. La Tour-de-Peilz erledigt am 2026-12-11 (Parallel-Lauf vorrat-9): CHF 100 für 2025 und 2026 aus dem beschlossenen Arrêté d'imposition, 2027 steht in `backlog/luecken.md`.

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Zermatt, Leuk (VS): Zermatt erledigt am 2026-12-10 (Kette Vorrat, Glied 2): Plan «Leinenpflicht Zermatt Dorf» und Seite «Hundehaltung» (CHF 175). Zermatt Plan «Zonen mit Hundeleinenzwang», Hundetaxe CHF 175. Leuk Hundetaxe CHF 175, Leine im Naturpark Pfyn-Finges, Ordnungsbusse CHF 200. Achtung: Die Seite der Regionalpolizei Leuk-Leukerbad enthält laut Recherche Textbausteine aus dem Aargauer Recht. Leuk erledigt am 2026-12-11 (Parallel-Lauf vorrat-2). Die Warnung stimmt: Die Seite der Regionalpolizei nennt «HuG» und «HuV» vom 1. Mai 2012 und «§ 22 HuV». Auf der Seite stehen darum nur Leine, Busse und Betrag der Taxe (`CHANGELOG.md`, 2026-12-11). Das Polizeireglement der Gemeinde steht auf der Klickliste.

### backlog/luecken.md, Offene Lücken

- [x] `data/fr-ch/gemeinden/vd/gland.json`, Karte Steuer: gilt nur für 2026 (Arrêté d'imposition 2026). Im Januar 2027 das Arrêté für 2027 suchen und den Betrag nachführen oder die Karte entfernen. Erledigt 2026-12-11 (Parallel-Lauf vorrat-9): CHF 100 auch für 2027 belegt.

### backlog/luecken.md, Aufgefallen beim Übersetzen (Kette Übersetzungen, 18.11.2026)

- [x] Gland (VD): Die Seite zum Arrêté d'imposition 2027 verlinkt das PDF, der Abholdienst holte nur die Seite. Am 2026-12-11 neu in der Abholliste: `vd_gland_arrete2027`. Damit im Januar 2027 die Karte Steuer nachführen. Erledigt 2026-12-11 (Parallel-Lauf vorrat-9): CHF 100 auch für 2027 belegt.

## Archiviert am 2026-12-11

### BACKLOG.md, 5. Umbauten am Generator

- [x] **Englisch als vierte Sprache** (erledigt 2026-12-11, Sonderlauf: Gerüst unter `/en/`, Probedateien `data/en/schweiz.json`, `data/en/kantone/zh.json`, `data/en/gemeinden/zh/zuerich.json`, Beschreibung in `handbuch/generator.md` unter «Englisch»). Auftrag von Joss vom 11.12.2026, 00:21 Uhr. Die übrigen 250 Übersetzungen macht die Kette «Englisch», die Claude in einer Sitzung einrichtet.

## Archiviert am 2026-12-12

### BACKLOG.md, Tote Links

- [x] `vd_montreux_demarches` (Montreux, Karte Annonce): TOT am 4.12.2026, die Suche findet nur dieselbe Adresse, WebFetch liefert das PDF noch aus. Am 5.12.2026 in die Abholliste eingetragen (`vd_montreux_demarches_pruefen`): Der Abholdienst bestätigt 404, Eintrag gestrichen. Zweiter Lauf ohne Ersatz (9.12.2026: Suche findet nur die tote Adresse, die Seiten «Population» und «Administration générale et population» liessen sich nicht abrufen). Die Karte «Annonce» stützt sich auch auf `vd_montreux_population`. Nächster Ansatz: Angaben, die nur der Katalog trägt, streichen, wenn sich die Seite des Office de la population lesen lässt. Ersetzt am 12.12.2026: Karte «Annonce» stützt sich jetzt auf das Formular für Hundehaltende (`vd_montreux_formulaire`, Int007.pdf) und die Seite des Office de la population. Gestrichen, weil nur der Katalog sie trug: Versand per Mail oder Post, Kopie von Impfausweis und Ausweis, Versand der Fiche AMICUS. (erledigt 2026-12-12)

## Archiviert am 2026-12-13

### BACKLOG.md, Tote Links

- [x] `vs_saviese_binii` (Savièse, Karte Laisse): VERDACHT am 11.12.2026. Erledigt 2026-12-13: Die neue Seite «Place des Biniis» meldet nur die Schliessung im Winter und nichts zu Hunden, die alte Adresse führt auf die Startseite, die Suche fand keinen Ersatz. Satz zur Leine auf der place des Binii und `hinweis_heute` gestrichen, Quelle entfernt.

### backlog/gemeinden.md, Zweite Lieferung (29.11.2026, ungeprüft)

- [x] Cortaillod, Cressier, Cornaux (NE), französisch: noch nicht bearbeitet (Cortaillod abgebrochen, weil das Kontingent der Websuchen aufgebraucht war). Hinweise in der Recherche zu NE vom 29.11.2026, unter anderem Cortaillod Règlement de police vom 25. April 2017, Stand 24. Juni 2020. Erledigt 2026-12-13: alle drei angelegt aus den Texten des Abholdienstes.

## Archiviert am 2026-12-14

### backlog/gemeinden.md, Kandidaten aus externer Recherche (29.11.2026, ungeprüft)

- [x] Rorschach (SG): Verfügung des Stadtrats (Stadtbericht vom 16. April 2025): Leine an der Seepromenade, Hundeverbot auf allen Schulanlagen. Volltext der Verfügung fehlt. Erledigt 2026-12-14: Seite aus Mitteilung des Stadtrats vom 16. April 2025 (Steuer CHF 120, Leine Seepromenade, Verbot Schulanlagen) und Seite «Hundelösung» (Anmeldung).

## Archiviert am 2026-12-16

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 16.12.2026 in der Sitzung, `handbuch/generator.md`, «Liste der Flächen») **Hundezonen als Liste mit Filter**: alle 728 Flächen der Stadt Zürich unter der Karte, ohne Karte benutzbar.
- [x] (erledigt 16.12.2026 in der Sitzung, `handbuch/generator.md`, «Zwei Kantone vergleichen») **Zwei Kantone vergleichen**: `/vergleich/` in vier Sprachen.

### backlog/spaeter.md, Ideen für später

- [x] Kantone direkt vergleichen: zwei Kantone wählen und nur die Unterschiede sehen (für den Umzug). Erledigt am 2026-12-16: Seite `/vergleich/` (Vorgabe `backlog/vorgabe-vergleich.md`, siehe «Zwei Kantone vergleichen» in `handbuch/generator.md`). Sie zeigt alle sieben Zeilen nebeneinander und vermerkt Unterschiede nur, wo der Generator sie sicher kennt.

## Archiviert am 2026-12-16

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 16.12.2026, `CHANGELOG.md` vom 16.12.2026 am Nachmittag) **Gemerkte Orte und «Standort verwenden»**: Knopf «Ort merken» auf Kantons- und Gemeindeseiten, «Meine Orte» und «Standort verwenden» auf den Startseiten, Ortschaftenverzeichnis vom 1. Dezember 2026. Beschrieben in `handbuch/generator.md`, «Gemerkte Orte und Standort».

## Archiviert am 2026-12-16

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 16.12.2026, `CHANGELOG.md` vom 16.12.2026 am Nachmittag) **Themen 3 bis 5: Gerüst im Generator**: ruhende Themen `reisen` (nur Bund), `wild` und `aufgabe`, beschrieben in `handbuch/generator.md`, «Ruhende Themen und Themen nur des Bundes». Was je Kanton zu belegen ist, steht in Abschnitt 9.5 bis 9.7.

## Archiviert am 2026-12-16

### BACKLOG.md, 9.6 Thema 4: Hund, Wild und Weidetiere

- [x] St. Gallen (erledigt 16.12.2026 in der Sitzung, aus den Erlassen vom Änderungswächter)
- [x] Glarus (erledigt 16.12.2026 in der Sitzung, aus den Erlassen vom Änderungswächter)
- [x] Nidwalden (erledigt 16.12.2026 in der Sitzung, aus den Erlassen vom Änderungswächter)
- [x] Luzern (erledigt 16.12.2026 in der Sitzung, aus den Erlassen vom Änderungswächter)
- [x] Aargau (erledigt 16.12.2026 in der Sitzung, aus den Erlassen vom Änderungswächter)
- [x] Basel-Landschaft (erledigt 16.12.2026 in der Sitzung, aus den Erlassen vom Änderungswächter)

## Archiviert am 2026-12-16

### BACKLOG.md, 5. Umbauten am Generator

- [x] (erledigt 16.12.2026, `CHANGELOG.md` vom 16.12.2026 am Nachmittag) **Rasse nachschlagen**: Suchfeld auf `/thema/rassen/` und ihren Fassungen, das die Listen und Texte der Karte «Rassen» der 13 Kantone mit Liste durchsucht. Keine neuen Daten, nie eine Entwarnung. Beschrieben in `handbuch/generator.md`, «Rasse nachschlagen».

## Archiviert am 2026-12-31

### BACKLOG.md, 5. Umbauten am Generator

- [x] **Partner-Einträge von Hundeschulen, Baustein** (erledigt 31.12.2026: `data/partner.json` leer, Abschnitt `#partner`, `--partner-probe`, Test in `tests/seiten.js`; Einträge setzt Claude in einer Sitzung nach schriftlicher Zusage). Die ersten Zusagen sind da.
