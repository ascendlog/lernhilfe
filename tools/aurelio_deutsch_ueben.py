"""Deutsch Klasse 2: die sechs Übungspakete für die Deutscharbeit am 10.12.2026.

Themen laut Zettel „Das solltest du können“: diktierte Merkwörter richtig schreiben, bestimmte und unbestimmte Artikel zuordnen,
Einzahl und Mehrzahl bilden, zusammengesetzte Nomen bilden, Nomen erkennen und großschreiben.
Alle Sätze sind selbst geschrieben, alle Namen erfunden. Die Aufgaben ergänzen die Schulhefte und sind kurz gehalten.
"""
import re

from aurelio_deutsch_lib import *

MW = ["und", "sie sind", "wenn", "dann", "von", "vom", "vor", "sehr", "ihn", "ihm", "ihr", "ihnen", "ich bin", "aber", "wir", "dir", "mir"]

TIPP_WORT = {
    "und": "**und:** Am Ende klingt es wie t. Du schreibst **d**.",
    "sie sind": "**sie sind:** Das sind zwei Wörter. **sie** mit ie, **sind** mit d am Ende.",
    "wenn": "**wenn:** mit **nn**.",
    "dann": "**dann:** mit **nn**.",
    "von": "**von:** Vorne klingt es wie f. Du schreibst **v**.",
    "vom": "**vom:** vorne **v**, hinten **m**.",
    "vor": "**vor:** vorne **v**, hinten **r**.",
    "sehr": "**sehr:** Das **h** hörst du nicht.",
    "ihn": "**ihn:** vorne **ih**, hinten **n**.",
    "ihm": "**ihm:** vorne **ih**, hinten **m**.",
    "ihr": "**ihr:** vorne **ih**, hinten **r**.",
    "ihnen": "**ihnen:** vorne **ih**, dann **nen**.",
    "ich bin": "**ich bin:** zwei Wörter. **bin** hat nur ein n.",
    "aber": "**aber:** nur **ein b**.",
    "wir": "**wir:** Langes i, aber nur **i** (kein ie).",
    "dir": "**dir:** nur **i**, kein ie.",
    "mir": "**mir:** nur **i**, kein ie.",
}
assert set(TIPP_WORT) == set(MW)


# ================================================================== 1: Merkwörter lesen und einsetzen

def p1():
    L1, L2, L3 = "So lernst du Merkwörter", "Deine Merkwörter", "Hier musst du aufpassen"
    bild_mw = tafel([
        (56, [T(22, 37, "ih:", 24, DIE), T(90, 37, "ihn  ihm  ihr  ihnen", 28)]),
        (56, [T(22, 37, "v:", 24, DIE), T(90, 37, "von  vom  vor", 28)]),
        (56, [T(22, 37, "ir:", 24, DIE), T(90, 37, "wir  dir  mir", 28)]),
        (56, [T(22, 37, "nn:", 24, DIE), T(90, 37, "wenn  dann", 28)]),
        (56, [T(90, 37, "und · aber · sehr", 28)]),
        (56, [T(90, 37, "ich bin · sie sind", 28)]),
    ])
    blatt = [
        lb(L1,
           "Merkwörter musst du dir **merken**. So übst du:\n\n"
           "1. **Lies** das Wort.\n2. **Sprich** es leise.\n3. **Decke** es ab.\n4. **Schreibe** es auf.\n5. **Vergleiche** jeden Buchstaben."),
        lb(L2,
           "Das sind deine 17 Merkwörter:\n\n"
           "- **ih:** ihn, ihm, ihr, ihnen\n- **v:** von, vom, vor\n- **ir:** wir, dir, mir\n- **nn:** wenn, dann\n- und, aber, sehr\n- zwei Wörter: ich bin, sie sind",
           bild=bild_mw, bildAlt="Die Merkwörter in Gruppen: ih, v, ir, nn, dazu und, aber, sehr, ich bin und sie sind"),
        lb(L3,
           "- **ihn, ihm, ihr, ihnen** und **sehr:** Da steht ein **h**. Du hörst es nicht.\n"
           "- **wir, dir, mir:** Du hörst ein langes i. Du schreibst nur **i**.\n"
           "- **von, vom, vor:** Vorne klingt es wie f. Du schreibst **v**.\n"
           "- **wenn, dann:** zwei **n**.\n"
           "- **und, sind:** Am Ende steht ein **d**.",
           merke="Merkwörter schreibst du klein. Nur am Satzanfang groß."),
    ]
    a = []
    A = "A – Welches Wort ist richtig?"
    F = "Welches Wort passt? Achte auf die Schreibung.\n"
    for satz, richtig, falsch in [
        ("Ich lache, ___ du mich kitzelst.", "wenn", ["wen", "wän"]),
        ("Erst baden, ___ schlafen.", "dann", ["dan", "tann"]),
        ("Der Kuchen ist ___ süß.", "sehr", ["ser", "seer"]),
        ("Ich habe Post ___ Oma.", "von", ["fon", "vonn"]),
        ("Der Bus hält ___ der Schule.", "vor", ["for", "vohr"]),
        ("Heute spielen ___ Karten.", "wir", ["wier", "wihr"]),
        ("Ich helfe ___ beim Tragen.", "dir", ["dier", "dihr"]),
        ("Gib ___ bitte den Kleber.", "mir", ["mier", "mihr"]),
        ("Der Hamster ist klein, ___ flink.", "aber", ["abber", "aba"]),
        ("Opa wartet. Ich bringe ___ die Zeitung.", "ihm", ["iem", "iehm"]),
    ]:
        a.append(mc(F + satz, richtig, falsch, A, info=TIPP_WORT[richtig]))
    B = "B – Welche Buchstaben fehlen?"
    for frage, richtig, falsch, info in [
        ("Der Turm ist **se_r** hoch. Was fehlt?", "h", ["e", "eh"], "sehr"),
        ("Ich singe, **we__** ich froh bin. Was fehlt?", "nn", ["n", "hn"], "wenn"),
        ("Das Bild ist **_on** Papa. Was fehlt?", "v", ["f", "w"], "von"),
        ("**W__** malen ein Schiff. Was fehlt?", "ir", ["ier", "ihr"], "wir"),
        ("Ich winke **__nen**. Was fehlt?", "ih", ["i", "ie"], "ihnen"),
        ("Er ist müde, **a_er** er liest noch. Was fehlt?", "b", ["bb", "p"], "aber"),
        ("Tim **un_** Ben rennen. Was fehlt?", "d", ["t", "tt"], "und"),
        ("Erst essen, **da__** spielen. Was fehlt?", "nn", ["n", "hn"], "dann"),
    ]:
        a.append(mc(frage, richtig, falsch, B, info=TIPP_WORT[info]))
    C = "C – Setze in die Sätze ein"
    F = "Ziehe die Wörter in die Lücken oder tippe sie an."
    a.append(luecke(F, "Mia {{und}} Ben lachen.\n{{Wenn}} es regnet, bleiben wir drin.\nErst malen wir, {{dann}} räumen wir auf.", C,
                    info="**und** mit d, **wenn** und **dann** mit nn. Am Satzanfang: **Wenn** groß."))
    a.append(luecke(F, "Das Eis ist {{sehr}} lecker.\nDer Hund ist alt, {{aber}} fit.\nOma {{und}} Opa kommen.", C,
                    info="**sehr** mit h, **aber** mit einem b, **und** mit d."))
    a.append(luecke(F, "Das ist ein Brief {{von}} Oma.\nDas Rad steht {{vor}} dem Haus.\nPapa holt mich {{vom}} Turnen ab.", C,
                    info="**von, vor, vom:** alle drei mit **v**."))
    a.append(luecke(F, "Der Hund ist weg. Wir suchen {{ihn}}.\nPapa hat Durst. Ich bringe {{ihm}} Wasser.\nMia ist traurig. Ich male {{ihr}} ein Herz.\nDie Gäste kommen. Wir öffnen {{ihnen}} die Tür.", C,
                    info="**ihn, ihm, ihr, ihnen:** alle mit **ih**."))
    a.append(luecke(F, "Heute backen {{wir}} Kekse.\nDu bist nett. Ich schenke {{dir}} eine Blume.\nIch schaffe das nicht. Hilfst du {{mir}}?", C,
                    info="**wir, dir, mir:** nur i, kein ie."))
    a.append(luecke(F, "{{Ich bin}} heute früh wach.\nWo sind Tom und Lisa? {{Sie sind}} im Hof.", C,
                    info="**ich bin** und **sie sind** sind immer zwei Wörter. Am Satzanfang groß."))
    D = "D – Wörter sammeln"
    a.append(mc("In welchen Wörtern steht ein **h**, das du nicht hörst?", ["sehr", "ihn", "ihnen"], ["mir", "und", "wir"], D,
                info="**sehr, ihn, ihnen** haben ein stummes h."))
    a.append(mc("Welche Wörter schreibst du mit **nn**?", ["wenn", "dann"], ["von", "bin", "sind"], D, info="**wenn** und **dann** haben nn."))
    a.append(mc("Welche Wörter sind **richtig** geschrieben?", ["vom", "ihm", "aber"], ["fon", "wier", "seer"], D,
                info="Richtig sind **vom, ihm, aber**. Die anderen heißen: von, wir, sehr."))
    E = "E – Wortschlange"
    for schlange, richtig in [("vonvomvor", "von vom vor"), ("unddannwenn", "und dann wenn"),
                              ("wirdirmir", "wir dir mir"), ("ihnihmihrihnen", "ihn ihm ihr ihnen")]:
        assert richtig.replace(" ", "") == schlange and all(w in MW for w in richtig.split())
        a.append(schreib(f"Wortschlange: **{schlange}**\nSchreibe die Wörter einzeln auf. Lass dazwischen Platz.", richtig, E,
                         info=f"Richtig: **{richtig}**"))
    p = pack("deutsch-aurelio-1-merkwoerter", "Merkwörter: lesen und einsetzen",
             "Deine 17 Merkwörter erkennen, die richtige Schreibung finden und in Sätze einsetzen.", blatt, a)
    return nachlesen(p, {A: [L2, L3], B: L3, C: L2, D: L3, E: L2})


# ================================================================== 2: Hördiktat

DIKTAT = [
    ("und", "Tim und Lea singen."),
    ("wir", "Am Abend lesen wir."),
    ("ihn", "Der Ball ist weg, ich suche ihn."),
    ("dann", "Erst waschen, dann essen."),
    ("von", "Das Geschenk ist von Papa."),
    ("ich bin", "Ich bin heute sehr froh."),
    ("sehr", "Der Berg ist sehr hoch."),
    ("ihr", "Mia hat Durst, ich gebe ihr Wasser."),
    ("wenn", "Ich winke, wenn der Bus kommt."),
    ("dir", "Ich schenke dir eine Blume."),
    ("vor", "Die Katze wartet vor dem Haus."),
    ("ihnen", "Die Gäste kommen, ich öffne ihnen die Tür."),
    ("aber", "Der Hund ist klein, aber schnell."),
    ("mir", "Kannst du mir helfen?"),
    ("vom", "Ich komme gerade vom Spielplatz."),
    ("sie sind", "Die Kinder lachen, sie sind froh."),
    ("ihm", "Opa friert, ich bringe ihm die Decke."),
]

PAARE = [
    ("und dann", "Erst lesen wir und dann malen wir."),
    ("von mir", "Das Bild ist von mir."),
    ("vor ihm", "Der Ball liegt vor ihm."),
    ("aber wir", "Es regnet, aber wir gehen raus."),
    ("von ihnen", "Ich habe Post von ihnen."),
    ("vor dir", "Der Stuhl steht vor dir."),
    ("mit ihr", "Ich spiele mit ihr."),
    ("wenn du", "Ich komme, wenn du willst."),
]


def p2():
    L1, L2 = "So geht das Hördiktat", "Prüfe jedes Wort"
    bild = tafel([
        (70, [T(30, 49, "👂", 36), T(100, 46, "1. Hören", 30)]),
        (70, [T(30, 49, "✏️", 36), T(100, 46, "2. Schreiben", 30)]),
        (70, [T(30, 49, "🔍", 36), T(100, 46, "3. Prüfen", 30)]),
    ])
    blatt = [
        lb(L1,
           "Tippe auf **Anhören**. Du hörst das Wort, dann einen Satz, dann noch einmal das Wort.\n\n"
           "- Schreibe **nur das Merkwort**.\n- Du darfst so oft hören, wie du willst.\n- Kein Ton? Dann liest dir Mama oder Papa den Text vor.",
           merke="Erst genau hören, dann schreiben, dann prüfen.", bild=bild, bildAlt="Drei Schritte: hören, schreiben, prüfen"),
        lb(L2,
           "Schau dein Wort Buchstabe für Buchstabe an:\n\n"
           "- Fehlt ein **h**? ihn, ihm, ihr, ihnen, sehr\n- Vorne ein **v**? von, vom, vor\n- Nur **i**? wir, dir, mir\n- Zwei **n**? wenn, dann\n- Zwei Wörter? ich bin, sie sind",
           merke="Merkwörter schreibst du klein. Nur am Satzanfang groß."),
    ]
    assert sorted(w for w, _ in DIKTAT) == sorted(MW)
    a = []
    A, B = "A – Ein Merkwort schreiben", "B – Zwei Wörter schreiben"
    for n, (wort, satz) in enumerate(DIKTAT, 1):
        assert re.search(r"\b" + wort + r"\b", satz, re.I), (wort, satz)
        richtig = [wort, anfang_gross(wort)] if " " in wort else wort
        info = TIPP_WORT[wort] if " " in wort else f"{TIPP_WORT[wort]} Als einzelnes Wort schreibst du es klein."
        a.append(schreib(f"Wort {n}: Hör zu und schreibe das Merkwort.", richtig, A, info, vorlesen=f"{wort}. {satz} {wort}."))
    for n, (paar, satz) in enumerate(PAARE, 1):
        assert re.search(r"\b" + paar + r"\b", satz, re.I), (paar, satz)
        info = " ".join(TIPP_WORT[w] for w in paar.split() if w in TIPP_WORT)
        a.append(schreib(f"Wörterpaar {n}: Hör zu und schreibe die **zwei Wörter**.", paar, B, f"Richtig: **{paar}**. {info}".strip(),
                         vorlesen=f"{paar}. {satz} {paar}."))
    p = pack("deutsch-aurelio-2-hoerdiktat", "Merkwörter: Hördiktat",
             "Merkwörter anhören und richtig schreiben, erst einzeln, dann zu zweit.", blatt, a,
             hinweis="Mach den Ton an. Du kannst jedes Wort so oft anhören, wie du willst.")
    return nachlesen(p, {A: [L2, L1], B: [L2, L1]})


# ================================================================== 3: Artikel

def p3():
    L1, L2, L3 = "Der, die, das", "Ein und eine", "Erst ein, dann der"
    bild1 = tafel([
        (70, [T(26, 49, "🐶", 36), T(100, 46, "der", 32, DER), T(175, 46, "Hund", 32)]),
        (70, [T(26, 49, "🐱", 36), T(100, 46, "die", 32, DIE), T(175, 46, "Katze", 32)]),
        (70, [T(26, 49, "🏠", 36), T(100, 46, "das", 32, DAS), T(175, 46, "Haus", 32)]),
    ])
    bild2 = tafel([
        (62, [T(30, 41, "der Hund", 28, DER), T(190, 41, "→", 28), T(250, 41, "ein Hund", 28, DER)]),
        (62, [T(30, 41, "die Katze", 28, DIE), T(190, 41, "→", 28), T(250, 41, "eine Katze", 28, DIE)]),
        (62, [T(30, 41, "das Haus", 28, DAS), T(190, 41, "→", 28), T(250, 41, "ein Haus", 28, DAS)]),
    ])
    blatt = [
        lb(L1, "**der, die, das** heißen **bestimmte Artikel**. Sie stehen vor einem Nomen.\n\nLerne jedes Nomen **mit** seinem Artikel.",
           merke="der Hund, die Katze, das Haus", bild=bild1, bildAlt="der Hund, die Katze, das Haus"),
        lb(L2, "**ein, eine** heißen **unbestimmte Artikel**.\n\n- **der** wird zu **ein**.\n- **die** wird zu **eine**.\n- **das** wird zu **ein**.",
           merke="Nur bei die heißt es eine.", bild=bild2, bildAlt="der Hund wird ein Hund, die Katze wird eine Katze, das Haus wird ein Haus"),
        lb(L3, "Ist etwas **neu**, sagst du **ein** oder **eine**.\n\nKennst du es schon, sagst du **der, die** oder **das**.\n\nDa ist **ein** Hund. **Der** Hund bellt."),
    ]
    a = []
    A = "A – Der, die oder das?"
    for bild, art, wort in [("🦁", "der", "Löwe"), ("🍌", "die", "Banane"), ("🦓", "das", "Zebra"), ("☀️", "die", "Sonne"), ("🌙", "der", "Mond"),
                            ("🍞", "das", "Brot"), ("🐌", "die", "Schnecke"), ("🐸", "der", "Frosch"), ("⛺", "das", "Zelt"), ("🎸", "die", "Gitarre")]:
        a.append(wahl(f"{bild} Welcher Artikel passt zu **{wort}**?", ["der", "die", "das"], art, A, f"Es heißt **{art} {wort}**."))
    B = "B – Sortiere: der, die, das"
    for gruppe in [[("Zug", "der"), ("Kerze", "die"), ("Huhn", "das"), ("Stern", "der")],
                   [("Nase", "die"), ("Dach", "das"), ("Stuhl", "der"), ("Tomate", "die")],
                   [("Schaf", "das"), ("Apfel", "der"), ("Wolke", "die"), ("Bett", "das")]]:
        a.append(zuordnen("Welcher Artikel passt? Wähle aus.", gruppe, B,
                          info="Richtig: " + ", ".join(f"**{x} {w}**" for w, x in gruppe) + "."))
    C = "C – Ein oder eine?"
    for gruppe in [[("der Löwe", "ein"), ("die Banane", "eine"), ("das Zebra", "ein"), ("die Sonne", "eine")],
                   [("das Zelt", "ein"), ("die Schnecke", "eine"), ("der Frosch", "ein"), ("die Gitarre", "eine")]]:
        for w, x in gruppe:
            assert x == ("eine" if w.startswith("die ") else "ein"), (w, x)
        a.append(zuordnen("Wie heißt der unbestimmte Artikel? Wähle **ein** oder **eine**.", gruppe, C,
                          info="Bei **die** heißt es **eine**. Bei **der** und **das** heißt es **ein**."))
    D = "D – Artikel und Nomen schreiben"
    for bild, frage, loesung, info in [
        ("🍐", "Schreibe mit **bestimmtem** Artikel: Birne", "die Birne", "Bestimmt: **die Birne**."),
        ("🍐", "Schreibe mit **unbestimmtem** Artikel: Birne", "eine Birne", "Unbestimmt: **eine Birne**."),
        ("🐘", "Schreibe mit **bestimmtem** Artikel: Elefant", "der Elefant", "Bestimmt: **der Elefant**."),
        ("🐘", "Schreibe mit **unbestimmtem** Artikel: Elefant", "ein Elefant", "Unbestimmt: **ein Elefant**."),
        ("📻", "Schreibe mit **bestimmtem** Artikel: Radio", "das Radio", "Bestimmt: **das Radio**."),
        ("🌹", "Schreibe mit **unbestimmtem** Artikel: Rose", "eine Rose", "Unbestimmt: **eine Rose**."),
    ]:
        a.append(nomen(f"{bild} {frage}", loesung, D, info))
    E = "E – Erst ein, dann der"
    for erst, wort, art, text2 in [("Da hüpft", "Frosch", "der", "ist grün."), ("Dort kriecht", "Schnecke", "die", "ist langsam."),
                                   ("Dort steht", "Zelt", "das", "ist blau."), ("Da hält", "Zug", "der", "ist lang."),
                                   ("Hier brennt", "Kerze", "die", "ist rot."), ("Da liegt", "Brot", "das", "ist frisch.")]:
        unb = "eine" if art == "die" else "ein"
        extra = [x for x in ["ein", "eine", "Der", "Die", "Das"] if x not in (unb, anfang_gross(art))]
        a.append(luecke("Setze die Artikel ein.", f"{erst} {{{{{unb}}}}} {wort}.\n{{{{{anfang_gross(art)}}}}} {wort} {text2}", E, extra=extra,
                        info=f"Neu: **{unb} {wort}**. Schon bekannt: **{anfang_gross(art)} {wort}**."))
    p = pack("deutsch-aurelio-3-artikel", "Artikel: der, die, das und ein, eine",
             "Bestimmte und unbestimmte Artikel zu Nomen finden, schreiben und im Satz benutzen.", blatt, a)
    return nachlesen(p, {A: L1, B: L1, C: L2, D: [L1, L2], E: L3})


# ================================================================== 4: Einzahl und Mehrzahl

def p4():
    L1, L2 = "Eins oder viele", "So ändert sich das Wort"
    bild = tafel([
        (70, [T(26, 49, "🍎", 34), T(78, 45, "der Apfel", 24, DER), T(214, 45, "→", 24), T(246, 49, "🍎🍎", 26), T(320, 45, "Äpfel", 24)]),
        (70, [T(26, 49, "🐭", 34), T(78, 45, "die Maus", 24, DIE), T(214, 45, "→", 24), T(246, 49, "🐭🐭", 26), T(320, 45, "Mäuse", 24)]),
        (70, [T(26, 49, "🚗", 34), T(78, 45, "das Auto", 24, DAS), T(214, 45, "→", 24), T(246, 49, "🚗🚗", 26), T(320, 45, "Autos", 24)]),
    ])
    blatt = [
        lb(L1, "**Einzahl** heißt: **eins**. der Apfel, die Maus, das Auto\n\n**Mehrzahl** heißt: **zwei oder mehr**. die Äpfel, die Mäuse, die Autos",
           merke="In der Mehrzahl heißt der Artikel immer die.", bild=bild, bildAlt="der Apfel wird die Äpfel, die Maus wird die Mäuse, das Auto wird die Autos"),
        lb(L2, "Sprich das Wort mit **zwei** davor. Dann hörst du die Mehrzahl.\n\n"
               "- **e:** der Hund, die Hunde\n- **n** oder **en:** die Blume, die Blumen\n- **er:** das Kind, die Kinder\n- **s:** das Auto, die Autos\n"
               "- **ä, ö, ü:** der Baum, die Bäume\n- **gleich:** der Löffel, die Löffel"),
    ]
    a = []
    A = "A – Welche Mehrzahl ist richtig?"
    for ein, richtig, falsch in [
        ("das Pferd", "die Pferde", ["die Pferder", "die Pferden"]),
        ("die Banane", "die Bananen", ["die Bananes", "die Bananer"]),
        ("das Huhn", "die Hühner", ["die Huhne", "die Huhner"]),
        ("der Frosch", "die Frösche", ["die Froschen", "die Froscher"]),
        ("das Zebra", "die Zebras", ["die Zebrase", "die Zebrer"]),
        ("der Wurm", "die Würmer", ["die Wurmen", "die Wurms"]),
        ("die Kuh", "die Kühe", ["die Kuhen", "die Kuhs"]),
        ("das Rad", "die Räder", ["die Rade", "die Rads"]),
        ("die Gabel", "die Gabeln", ["die Gäbel", "die Gabels"]),
        ("der Wolf", "die Wölfe", ["die Wolfen", "die Wolfs"]),
    ]:
        a.append(mc(f"Eins: **{ein}**. Viele: …?", richtig, falsch, A, info=f"**{ein}**, **{richtig}**."))
    B = "B – Verbinde Einzahl und Mehrzahl"
    for gruppe in [[("der Zug", "die Züge"), ("die Kerze", "die Kerzen"), ("das Nest", "die Nester"), ("der Schuh", "die Schuhe")],
                   [("die Nase", "die Nasen"), ("das Dach", "die Dächer"), ("der Stuhl", "die Stühle"), ("das Sofa", "die Sofas")],
                   [("der Vogel", "die Vögel"), ("das Lamm", "die Lämmer"), ("die Tomate", "die Tomaten"), ("der Brief", "die Briefe")]]:
        a.append(zuordnen("Welche Mehrzahl gehört dazu?", gruppe, B, info="; ".join(f"{x} → **{y}**" for x, y in gruppe)))
    C = "C – Schreibe die Mehrzahl"
    for ein, viele in [("das Schwein", "die Schweine"), ("die Feder", "die Federn"), ("der Berg", "die Berge"), ("die Frau", "die Frauen"),
                       ("das Ei", "die Eier"), ("das Feld", "die Felder"), ("die Hand", "die Hände"), ("der Hut", "die Hüte"),
                       ("die Tasche", "die Taschen"), ("das Heft", "die Hefte")]:
        a.append(nomen(f"Eins: **{ein}**. Viele: Schreibe mit Artikel.", viele, C, f"**{ein}**, **{viele}**. In der Mehrzahl: **die**."))
    D = "D – Zurück zur Einzahl"
    for viele, ein in [("die Wände", "die Wand"), ("die Körbe", "der Korb"), ("die Blätter", "das Blatt"),
                       ("die Kerne", "der Kern"), ("die Türme", "der Turm"), ("die Gläser", "das Glas")]:
        a.append(nomen(f"Viele: **{viele}**. Eins: Schreibe mit **der, die** oder **das**.", ein, D, f"Eins: **{ein}**. Viele: **{viele}**."))
    E = "E – Eins oder viele?"
    for gruppe in [[("die Blume", "Einzahl"), ("die Hüte", "Mehrzahl"), ("die Uhr", "Einzahl"), ("die Bälle", "Mehrzahl"), ("das Kind", "Einzahl")],
                   [("die Mäuse", "Mehrzahl"), ("die Katze", "Einzahl"), ("der Baum", "Einzahl"), ("die Bücher", "Mehrzahl"), ("die Tür", "Einzahl")]]:
        a.append(zuordnen("Einzahl oder Mehrzahl? Aufgepasst bei **die**!", gruppe, E,
                          info="**die** kann vor einem Wort stehen, das nur **eins** meint: die Blume, die Uhr, die Katze, die Tür."))
    p = pack("deutsch-aurelio-4-mehrzahl", "Nomen: Einzahl und Mehrzahl",
             "Die Mehrzahl finden und schreiben und aus der Mehrzahl wieder die Einzahl bilden.", blatt, a)
    return nachlesen(p, {A: L2, B: L2, C: L2, D: [L1, L2], E: L1})


# ================================================================== 5: Zusammengesetzte Nomen

def zusammen(a, b):
    """('das Haus', 'die Tür') -> 'die Haustür' (ohne Zwischenbuchstaben)."""
    art_a, wa = a.split()
    art_b, wb = b.split()
    return f"{art_b} {wa}{wb.lower()}"


def p5():
    L1, L2, L3 = "Aus zwei wird eins", "Das letzte Wort bestimmt", "Manchmal kommt ein n dazu"
    bild = tafel([
        (62, [T(26, 41, "🏠 das Haus", 28, DAS), T(230, 41, "+ 🚪 die Tür", 28, DIE)]),
        (62, [T(26, 41, "=", 30), T(80, 41, "die", 30, DIE), T(145, 41, "Haustür", 30)]),
        (62, [T(26, 41, "🍎 der Apfel", 28, DER), T(230, 41, "+ 🌳 der Baum", 25, DER)]),
        (62, [T(26, 41, "=", 30), T(80, 41, "der", 30, DER), T(145, 41, "Apfelbaum", 30)]),
    ])
    blatt = [
        lb(L1, "Aus **zwei Nomen** kannst du **ein neues Nomen** bauen.\n\nDas neue Wort schreibst du **zusammen**. Nur **vorne** ist ein großer Buchstabe: **Haustür**.",
           bild=bild, bildAlt="das Haus und die Tür ergeben die Haustür, der Apfel und der Baum ergeben der Apfelbaum"),
        lb(L2, "Der Artikel kommt vom **letzten** Wort.\n\n- das Haus + **die** Tür = **die** Haustür\n- der Garten + **das** Tor = **das** Gartentor\n- der Sand + **die** Burg = **die** Sandburg",
           merke="Das letzte Wort bestimmt den Artikel."),
        lb(L3, "Manche Wörter brauchen in der Mitte noch ein **n**. Sprich das Wort, dann hörst du es.\n\n- die Katze + das Futter = das Katze**n**futter\n- die Tasche + die Lampe = die Tasche**n**lampe"),
    ]
    a = []
    A = "A – Wie heißt das neue Nomen?"
    for x, y in [("der Hals", "das Tuch"), ("die Tür", "der Griff"), ("der Turm", "die Uhr"), ("das Bett", "die Decke"), ("der Wind", "das Rad"),
                 ("die Milch", "die Flasche"), ("der Stein", "die Mauer"), ("das Gras", "der Halm"), ("das Buch", "die Seite"), ("die Hand", "der Ball")]:
        r = zusammen(x, y)
        art, wort = r.split()
        wy = y.split()[1]
        falsch_art = x.split()[0] if x.split()[0] != art else ("das" if art != "das" else "der")
        falsch = [f"{falsch_art} {wort}", f"{art} {x.split()[1]}{wy}"]
        a.append(mc(f"**{x}** + **{y}** = ?", r, falsch, A,
                    info=f"**{r}**: Der Artikel kommt von **{y}**. In der Mitte schreibst du klein."))
    B = "B – Verbinde, was zusammenpasst"
    for gruppe, ergebnisse in [
        ([("Regen", "der Bogen"), ("Hand", "das Tuch"), ("Apfel", "der Saft"), ("Zahn", "der Arzt")], ["der Regenbogen", "das Handtuch", "der Apfelsaft", "der Zahnarzt"]),
        ([("Brief", "die Marke"), ("Fisch", "die Gräte"), ("Nacht", "das Hemd"), ("Kuh", "der Stall")], ["die Briefmarke", "die Fischgräte", "das Nachthemd", "der Kuhstall"]),
    ]:
        for (w, y), r in zip(gruppe, ergebnisse):
            art, wy = y.split()
            assert r == f"{art} {w}{wy.lower()}", r
        a.append(zuordnen("Welches Wort passt dahinter?", gruppe, B, info="Richtig: " + ", ".join(f"**{r}**" for r in ergebnisse) + "."))
    C = "C – Mit n in der Mitte"
    a.append(mc("**die Blume** + **der Topf** = ?", "der Blumentopf", ["der Blumetopf", "die Blumentopf"], C,
                info="**der Blumentopf**: in der Mitte ein n, der Artikel kommt von **der Topf**."))
    a.append(mc("**die Sonne** + **der Schirm** = ?", "der Sonnenschirm", ["der Sonneschirm", "die Sonnenschirm"], C,
                info="**der Sonnenschirm**: in der Mitte ein n, der Artikel kommt von **der Schirm**."))
    D = "D – Baue das Wort und schreibe es"
    for x, y in [("das Haus", "das Boot"), ("das Eis", "die Tüte"), ("der Ball", "das Spiel"), ("die Wand", "die Uhr"),
                 ("der Fisch", "der Teich"), ("das Holz", "der Tisch"), ("die Luft", "der Ballon"), ("die Nacht", "das Licht")]:
        r = zusammen(x, y)
        a.append(nomen(f"**{x}** + **{y}** = ?\nSchreibe mit Artikel.", r, D, f"**{r}**: Artikel vom letzten Wort, nur vorne groß."))
    E = "E – Trenne in zwei Nomen"
    for ganz, x, y in [("der Sandkasten", "der Sand", "der Kasten"), ("die Regenjacke", "der Regen", "die Jacke"), ("das Segelboot", "das Segel", "das Boot"),
                       ("die Teekanne", "der Tee", "die Kanne"), ("der Apfelkuchen", "der Apfel", "der Kuchen"), ("die Haarbürste", "das Haar", "die Bürste")]:
        assert zusammen(x, y) == ganz, ganz
        a.append(tippluecke("Aus welchen zwei Nomen besteht das Wort? Schreibe mit Artikel.",
                            f"**{ganz}** =\n{{{{{x}|{anfang_gross(x)}}}}} +\n{{{{{y}|{anfang_gross(y)}}}}}", E,
                            f"**{ganz}** = **{x}** + **{y}**", gross=True))
    p = pack("deutsch-aurelio-5-zusammengesetzt", "Zusammengesetzte Nomen",
             "Aus zwei Nomen ein neues bauen, den richtigen Artikel finden und Wörter wieder trennen.", blatt, a)
    return nachlesen(p, {A: [L2, L1], B: L1, C: L3, D: [L2, L1], E: [L1, L2]})


# ================================================================== 6: Nomen erkennen und großschreiben

def p6():
    L1, L2, L3 = "Was ist ein Nomen?", "Die Artikel-Probe", "Der Satzanfang"
    bild = tafel([
        (64, [T(24, 44, "👩", 32), T(80, 41, "Mensch:", 26), T(220, 41, "die Frau", 26, DIE)]),
        (64, [T(24, 44, "🐶", 32), T(80, 41, "Tier:", 26), T(220, 41, "der Hund", 26, DER)]),
        (64, [T(24, 44, "🌷", 32), T(80, 41, "Pflanze:", 26), T(220, 41, "die Blume", 26, DIE)]),
        (64, [T(24, 44, "⚽", 32), T(80, 41, "Ding:", 26), T(220, 41, "der Ball", 26, DER)]),
    ])
    blatt = [
        lb(L1, "Nomen sind Wörter für **Menschen, Tiere, Pflanzen** und **Dinge**.\n\nNomen schreibst du **groß**.",
           bild=bild, bildAlt="Mensch: die Frau, Tier: der Hund, Pflanze: die Blume, Ding: der Ball"),
        lb(L2, "Passt **der, die** oder **das** davor? Dann ist es ein **Nomen**.\n\n- **der Baum:** passt, also groß.\n- **hüpfen:** Das kannst du tun. Kein Nomen.\n- **schön:** So kann etwas sein. Kein Nomen.",
           merke="Tu-Wörter und Wie-Wörter schreibst du im Satz klein."),
        lb(L3, "Am **Satzanfang** schreibst du **immer groß**.\n\nAm Ende steht ein Punkt.\n\n**D**er **H**ase hüpft im **G**ras.",
           merke="Groß: der Satzanfang und alle Nomen."),
    ]
    a = []
    A = "A – Welche Wörter sind Nomen?"
    for richtig, falsch in [
        (["maus", "blume", "lampe"], ["hüpfen", "schön"]),
        (["arzt", "gurke"], ["schwimmen", "schnell", "müde"]),
        (["buch", "pilz", "tante"], ["malen", "kalt", "warm"]),
        (["wiese", "schuh"], ["tanzen", "lustig", "klettern", "frech"]),
        (["onkel", "ameise", "teller"], ["singen", "leise"]),
        (["igel", "tanne"], ["kochen", "weich", "rufen"]),
    ]:
        a.append(mc("Welche Wörter sind **Nomen**? Mach die Artikel-Probe.", richtig, falsch, A,
                    info="Nomen sind: " + ", ".join(f"**{anfang_gross(w)}**" for w in richtig) + ". Sie schreibt man groß."))
    B = "B – Mensch, Tier, Pflanze oder Ding?"
    for gruppe in [[("der Bäcker", "Mensch"), ("die Eule", "Tier"), ("die Tulpe", "Pflanze"), ("der Eimer", "Ding")],
                   [("die Schere", "Ding"), ("die Tante", "Mensch"), ("die Tanne", "Pflanze"), ("der Dachs", "Tier")],
                   [("das Gras", "Pflanze"), ("der Löffel", "Ding"), ("das Baby", "Mensch"), ("die Ameise", "Tier")]]:
        a.append(zuordnen("Wohin gehört das Nomen?", gruppe, B, info=", ".join(f"{w}: **{x}**" for w, x in gruppe)))
    C = "C – Welcher Satz ist richtig?"
    for richtig, falsch in [
        ("Die Maus frisst Käse.", ["die Maus frisst Käse.", "Die maus Frisst käse."]),
        ("Mein Opa angelt im See.", ["Mein opa angelt im See.", "Mein Opa Angelt im see."]),
        ("Das Kind baut einen Turm.", ["das Kind baut einen turm.", "Das kind Baut einen Turm."]),
        ("Im Garten blüht eine Rose.", ["Im garten blüht eine Rose.", "Im Garten Blüht eine rose."]),
        ("Der Vogel hat bunte Federn.", ["Der Vogel hat Bunte federn.", "der vogel hat bunte Federn."]),
        ("Am Morgen kräht der Hahn.", ["am Morgen kräht der hahn.", "Am morgen Kräht der Hahn."]),
        ("Lea trinkt warmen Kakao.", ["lea trinkt warmen Kakao.", "Lea trinkt Warmen kakao."]),
        ("Die Eule schläft am Tag.", ["Die eule schläft am tag.", "Die Eule Schläft am Tag."]),
    ]:
        a.append(mc("Welcher Satz ist **richtig** geschrieben?", richtig, falsch, C,
                    info="Groß sind der Satzanfang und die Nomen: **" + richtig + "**"))
    D = "D – Welche Wörter musst du groß schreiben?"
    for satz, gross in [("der vogel singt im baum.", ["der", "vogel", "baum"]),
                        ("meine oma strickt einen schal.", ["meine", "oma", "schal"]),
                        ("wir sehen einen bunten drachen.", ["wir", "drachen"]),
                        ("im teich schwimmt ein fisch.", ["im", "teich", "fisch"])]:
        woerter = satz.rstrip(".").split()
        assert all(w in woerter for w in gross) and woerter[0] in gross and len(woerter) <= 6, satz
        a.append(wahl(f"Welche Wörter schreibst du **groß**?\n\n{satz}", woerter, gross, D,
                      "Groß: " + ", ".join(f"**{anfang_gross(w)}**" for w in gross) + ". Denk an den Satzanfang."))
    E = "E – Schreibe den Satz richtig"
    for satz in ["Der Hase frisst Gras.", "Opa liest ein Buch.", "Die Sonne ist warm.", "Lisa malt ein Haus.", "Das Baby lacht laut.", "Im Zoo brüllt ein Tiger."]:
        nom = [w.rstrip(".") for w in satz.split() if w[0].isupper()]
        a.append(schreib(f"Hier ist alles klein geschrieben. Schreibe den Satz richtig.\n\n**{satz.lower()}**", satz, E,
                         info=f"Richtig: **{satz}** Groß: " + ", ".join(nom) + ".", tipp="Satzanfang groß. Dann die Artikel-Probe."))
    p = pack("deutsch-aurelio-6-nomen", "Nomen erkennen und großschreiben",
             "Nomen finden, mit der Artikel-Probe prüfen und ganze Sätze richtig schreiben.", blatt, a)
    return nachlesen(p, {A: [L1, L2], B: L1, C: [L3, L2], D: [L3, L2], E: [L3, L2]})


def build():
    return [p1(), p2(), p3(), p4(), p5(), p6()]

