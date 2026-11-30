"""Deutsch Klasse 2: eigene Probearbeit und Kurzwiederholung (Crashkurs) für die Deutscharbeit am 10.12.2026.

Wie die echte Arbeit aufgebaut ist, ist unbekannt. Die Teile folgen dem Zettel „Das solltest du können“, die Punkte sind selbst festgelegt.
Beide Pakete haben nur neue Wörter und Sätze (die 17 Merkwörter selbst bleiben natürlich gleich). Kein Timer: In Klasse 2 soll die Uhr nicht drücken.
"""
import re

from aurelio_deutsch_lib import *
from aurelio_deutsch_ueben import TIPP_WORT, zusammen

ID_P, ID_C = "deutsch-aurelio-probearbeit", "deutsch-aurelio-crashkurs"

MW2 = "deutsch-aurelio-1-merkwoerter"
HD = "deutsch-aurelio-2-hoerdiktat"
ART = "deutsch-aurelio-3-artikel"
MZ = "deutsch-aurelio-4-mehrzahl"
ZUS = "deutsch-aurelio-5-zusammengesetzt"
NOM = "deutsch-aurelio-6-nomen"


def ref(paket, titel):
    return {"paket": paket, "titel": titel}


TEILE = {"A": ("Merkwörter-Diktat", 8), "B": ("Artikel", 8), "C": ("Einzahl und Mehrzahl", 6),
         "D": ("Zusammengesetzte Nomen", 4), "E": ("Nomen und groß schreiben", 10)}
GESAMT = 36


def probearbeit(uebungen):
    byid = {p["id"]: p for p in uebungen}
    A = []

    def neu(k, lesen, t):
        t["abschnitt"] = f"Teil {k} – {TEILE[k][0]} ({TEILE[k][1]} Punkte)"
        t["lesen"] = lesen
        A.append(t)

    for wort, satz in [("wenn", "Ich freue mich, wenn es schneit."), ("ihnen", "Ich danke ihnen."), ("vom", "Der Vogel fliegt vom Dach."),
                       ("sehr", "Das Buch ist sehr spannend."), ("ich bin", "Ich bin gleich da."), ("dir", "Ich erzähle dir alles."),
                       ("ihm", "Der Hund bellt, ich gebe ihm Futter."), ("vor", "Das Auto parkt vor der Schule.")]:
        assert re.search(r"\b" + wort + r"\b", satz, re.I)
        richtig = [wort, anfang_gross(wort)] if " " in wort else wort
        neu("A", [ref(MW2, "Hier musst du aufpassen")],
            schreib("Hör zu und schreibe das Merkwort.", richtig, "", TIPP_WORT[wort] + ("" if " " in wort else " Als einzelnes Wort schreibst du es klein."),
                    vorlesen=f"{wort}. {satz} {wort}."))
    for bild, art, wort in [("🌋", "der", "Vulkan"), ("🚀", "die", "Rakete"), ("🦘", "das", "Känguru"), ("🍍", "die", "Ananas")]:
        unb = "eine" if art == "die" else "ein"
        neu("B", [ref(ART, "Der, die, das"), ref(ART, "Ein und eine")],
            tippluecke(f"{bild} Schreibe die Artikel zu **{wort}** in die Lücken.",
                       f"bestimmt: {{{{{art}}}}} {wort}\nunbestimmt: {{{{{unb}}}}} {wort}", "",
                       f"**{art} {wort}**, **{unb} {wort}**"))
    for ein, viele in [("der Zwerg", "die Zwerge"), ("die Zahl", "die Zahlen"), ("das Kleid", "die Kleider"), ("der Kamm", "die Kämme")]:
        neu("C", [ref(MZ, "So ändert sich das Wort")],
            nomen(f"Eins: **{ein}**. Viele: Schreibe mit Artikel.", viele, "", f"**{ein}**, **{viele}**"))
    for viele, ein in [("die Nächte", "die Nacht"), ("die Bretter", "das Brett")]:
        neu("C", [ref(MZ, "Eins oder viele")],
            nomen(f"Viele: **{viele}**. Eins: Schreibe mit **der, die** oder **das**.", ein, "", f"**{ein}**, **{viele}**"))
    for x, y in [("der Regen", "der Wurm"), ("die Milch", "der Zahn"), ("der Berg", "der See"), ("das Salz", "das Wasser")]:
        r = zusammen(x, y)
        neu("D", [ref(ZUS, "Aus zwei wird eins"), ref(ZUS, "Das letzte Wort bestimmt")],
            nomen(f"**{x}** + **{y}** = ?\nSchreibe mit Artikel.", r, "", f"**{r}**"))
    neu("E", [ref(NOM, "Der Satzanfang"), ref(NOM, "Die Artikel-Probe")],
        wahl("Welche Wörter schreibst du **groß**?\n\nder fuchs schläft im wald.", ["der", "fuchs", "schläft", "im", "wald"],
             ["der", "fuchs", "wald"], "", "Groß: **Der** (Satzanfang), **Fuchs**, **Wald**.", punkte=3))
    neu("E", [ref(NOM, "Was ist ein Nomen?"), ref(NOM, "Die Artikel-Probe")],
        wahl("Welche Wörter sind **Nomen**?", ["koffer", "werfen", "nichte", "sauer", "birke"], ["koffer", "nichte", "birke"], "",
             "Nomen: **der Koffer, die Nichte, die Birke**.", punkte=3))
    for satz in ["Papa kocht eine Suppe.", "Am Himmel fliegt eine Möwe."]:
        neu("E", [ref(NOM, "Der Satzanfang"), ref(NOM, "Die Artikel-Probe")],
            schreib(f"Schreibe den Satz richtig.\n\n**{satz.lower()}**", satz, "", f"Richtig: **{satz}**", punkte=2))

    summen = {}
    for n, t in enumerate(A, 1):
        k = t["abschnitt"][5]
        pt = punkte_von(t)
        summen[k] = summen.get(k, 0) + pt
        erste, umbruch, rest = t["frage"].partition("\n")
        t["frage"] = f"Aufgabe {n}: {erste}" + (f" ({pt} Punkte)" if pt > 1 else "") + umbruch + rest
        for r in t["lesen"]:
            assert any(s["titel"] == r["titel"] for s in byid[r["paket"]]["lernblatt"]), r
    assert summen == {k: v[1] for k, v in TEILE.items()}, summen
    assert sum(summen.values()) == GESAMT
    p = pack(ID_P, "Deutsch: Probearbeit",
             f"Eigene Probearbeit mit {GESAMT} Punkten in fünf Teilen, ohne Timer. Alle Aufgaben sind neu.", None, A,
             hinweis="Das ist nicht die Arbeit aus der Schule, sondern eine Probe zum Üben. Mach sie allein. Die Lösungen siehst du am Ende. "
                     "Beim Diktat tippst du auf „Anhören“. Gibt es keinen Ton, liest Mama oder Papa vor.")
    p["ueben"] = False
    return p


# ------------------------------------------------------------------ Kurzwiederholung

S = "Blitz-Check"
T_MW, T_ART, T_MZ, T_ZUS, T_NOM, T_CHECK = ("Merkwörter", "Artikel", "Einzahl und Mehrzahl", "Zusammengesetzte Nomen",
                                            "Nomen groß schreiben", "Checkliste für morgen")


def blatt():
    b_mw = tafel([
        (56, [T(22, 37, "ih:", 24, DIE), T(90, 37, "ihn  ihm  ihr  ihnen", 28)]),
        (56, [T(22, 37, "v:", 24, DIE), T(90, 37, "von  vom  vor", 28)]),
        (56, [T(22, 37, "i:", 24, DIE), T(90, 37, "wir  dir  mir", 28)]),
        (56, [T(22, 37, "nn:", 24, DIE), T(90, 37, "wenn  dann", 28)]),
        (56, [T(90, 37, "und · aber · sehr", 28)]),
        (56, [T(90, 37, "ich bin · sie sind", 28)]),
    ])
    b_art = tafel([
        (64, [T(22, 45, "🐟", 32), T(80, 42, "der Fisch", 26, DER), T(238, 42, "ein Fisch", 26, DER)]),
        (64, [T(22, 45, "🐭", 32), T(80, 42, "die Maus", 26, DIE), T(238, 42, "eine Maus", 26, DIE)]),
        (64, [T(22, 45, "⛵", 32), T(80, 42, "das Boot", 26, DAS), T(238, 42, "ein Boot", 26, DAS)]),
    ])
    b_mz = tafel([
        (64, [T(22, 45, "🐶", 32), T(90, 42, "ein Hund", 28)]),
        (64, [T(22, 45, "🐶🐶🐶", 30), T(180, 42, "die Hunde", 28)]),
    ])
    b_zus = tafel([
        (64, [T(30, 45, "✋ + 👞", 32), T(190, 42, "= 🧤", 32)]),
        (64, [T(30, 42, "der", 30, DER), T(95, 42, "Handschuh", 30)]),
    ])
    b_nom = tafel([
        (70, [T(30, 49, "👩  🐶  🌷  ⚽", 38)]),
        (62, [T(30, 41, "Der Hund holt den Ball.", 28)]),
    ])
    return [
        lb(T_MW, "Diese Wörter musst du dir merken:\n\n"
                 "- **ih:** ihn, ihm, ihr, ihnen\n- **v:** von, vom, vor\n- **nur i:** wir, dir, mir\n- **nn:** wenn, dann\n"
                 "- und, aber, sehr (mit h)\n- zwei Wörter: ich bin, sie sind\n\nIm Satz schreibst du sie klein. Nur am Satzanfang groß.",
           bild=b_mw, bildAlt="Merkwörter in Gruppen: ih, v, i und nn, dazu und, aber, sehr, ich bin und sie sind"),
        lb(T_ART, "**der, die, das** sind bestimmte Artikel. **ein, eine** sind unbestimmte Artikel.\n\n"
                  "- **der** wird zu **ein**\n- **die** wird zu **eine**\n- **das** wird zu **ein**\n\n"
                  "Ist etwas neu, sagst du ein oder eine. Kennst du es schon, sagst du der, die oder das.",
           bild=b_art, bildAlt="der Fisch und ein Fisch, die Maus und eine Maus, das Boot und ein Boot"),
        lb(T_MZ, "Einzahl ist eins. Mehrzahl sind viele. In der Mehrzahl heißt es immer **die**. Sprich **zwei** davor.\n\n"
                 "- der Hund, die Hunde\n- das Kind, die Kinder\n- der Baum, die Bäume\n- die Blume, die Blumen\n\n"
                 "Aus a, o, u wird manchmal ä, ö, ü.",
           bild=b_mz, bildAlt="ein Hund, die Hunde"),
        lb(T_ZUS, "Zwei Nomen werden ein Wort: die Hand + der Schuh = **der Handschuh**.\n\n"
                  "- Der Artikel kommt vom **letzten** Wort.\n- Du schreibst alles zusammen.\n- Nur vorne ist ein großer Buchstabe.\n\n"
                  "Manchmal hörst du in der Mitte ein n: der Blumentopf. Sprich das neue Wort leise vor dich hin.",
           bild=b_zus, bildAlt="Hand und Schuh ergeben der Handschuh"),
        lb(T_NOM, "Nomen sind Menschen, Tiere, Pflanzen und Dinge. Passt **der, die** oder **das** davor? Dann schreibst du groß.\n\n"
                  "Tu-Wörter wie rufen und Wie-Wörter wie schön bleiben klein.\n\nAm Satzanfang schreibst du immer groß. Am Ende steht ein Punkt. Prüfe jeden Satz noch einmal.",
           bild=b_nom, bildAlt="Mensch, Tier, Pflanze und Ding; der Satz: Der Hund holt den Ball."),
        lb(T_CHECK, "**Ich kann:**\n\n"
                    "- die Merkwörter richtig schreiben\n- der, die, das und ein, eine finden\n- Einzahl und Mehrzahl bilden\n"
                    "- zwei Nomen zusammensetzen\n- Nomen groß schreiben\n\n"
                    "Packe am Abend deine Stifte ein. Lies in der Arbeit jede Aufgabe genau. Du hast geübt, das hilft dir!"),
    ]


def blitz():
    B = []

    def neu(lesen, t):
        t["lesen"] = lesen
        B.append(t)

    for wort, satz in [("ihr", "Ich zeige ihr den Weg."), ("von", "Der Gruß ist von uns."), ("sie sind", "Sie sind schon da.")]:
        richtig = [wort, anfang_gross(wort)] if " " in wort else wort
        info = TIPP_WORT[wort] if " " in wort else f"{TIPP_WORT[wort]} Als einzelnes Wort schreibst du es klein."
        art = "Das sind zwei Wörter." if " " in wort else "Das ist ein Wort."
        neu(T_MW, schreib(f"Blitz-Check, Diktat {len(B) + 1}: Hör zu und schreibe. {art}", richtig, S, info, vorlesen=f"{wort}. {satz} {wort}."))
    neu(T_ART, wahl("Blitz-Check: 🍋 Welcher Artikel passt zu **Zitrone**?", ["der", "die", "das"], "die", S, "**die Zitrone**"))
    neu(T_ART, wahl("Blitz-Check: Aus **das Schiff** wird …", ["ein Schiff", "eine Schiff"], "ein Schiff", S, "Bei **das** heißt es **ein**."))
    neu(T_MZ, nomen("Blitz-Check: Eins: **der Zaun**. Viele: Schreibe mit Artikel.", "die Zäune", S, "**die Zäune**"))
    neu(T_MZ, mc("Blitz-Check: Viele: **die Pilze**. Wie heißt es bei einem?", "der Pilz", ["die Pilz", "der Pilze"], S, info="**der Pilz**"))
    neu(T_ZUS, nomen("Blitz-Check: **der Honig** + **das Brot** = ?\nSchreibe mit Artikel.", "das Honigbrot", S, "**das Honigbrot**"))
    neu(T_ZUS, wahl("Blitz-Check: **der Ofen** + **das Rohr**. Welcher Artikel passt zu **Ofenrohr**?", ["der", "die", "das"], "das", S,
                    "Das letzte Wort ist **das Rohr**, also **das Ofenrohr**."))
    neu(T_NOM, mc("Blitz-Check: Welche Wörter sind **Nomen**?", ["wolke", "pinsel"], ["pfeifen", "leise"], S,
                  info="**die Wolke**, **der Pinsel**"))
    neu(T_NOM, schreib("Blitz-Check: Schreibe den Satz richtig.\n\n**die eule sitzt im baum.**", "Die Eule sitzt im Baum.", S,
                       "Richtig: **Die Eule sitzt im Baum.**"))
    return B


def crashkurs():
    b = blatt()
    zahlen = {s["titel"]: len([w for w in re.sub(r"[*\-+=]", " ", s["text"]).split()]) for s in b}
    assert all(40 <= n <= 80 for n in zahlen.values()), zahlen
    assert sum(zahlen.values()) <= 420, (sum(zahlen.values()), zahlen)
    p = pack(ID_C, "Deutsch: Kurz wiederholt",
             "Das Wichtigste am Tag vor der Arbeit: kurz lesen, dann der Blitz-Check.", b, blitz(),
             hinweis="Erst alles in Ruhe lesen, danach den Blitz-Check machen.")
    return p


def build(uebungen):
    return [probearbeit(uebungen), crashkurs()]
