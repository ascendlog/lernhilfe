"""Mathe Teil 4a: Brüche vergleichen mit gleichem Nenner oder gleichem Zähler (Mathearbeit 15.12.2026).

Vergleichen mit <, > und =, gleichnamige Brüche ordnen, gleicher Zähler, fehlende Zahl (eindeutig), Vergleich mit 1 und mit 1/2,
unechte Brüche und gemischte Zahlen vergleichen. Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.
Andere Zahlen als im Minitest-Paket (build_mathe_brueche.py).
"""
from mathe_lib import *

ID = "mathe-4a-vergleichen-gleichnamig"
TITEL = "Mathe Teil 4a: Brüche vergleichen (gleicher Nenner, gleicher Zähler)"
BESCHREIBUNG = ("Brüche mit gleichem Nenner oder gleichem Zähler vergleichen und ordnen, Brüche mit 1 und mit 1/2 vergleichen, "
                "unechte Brüche und gemischte Zahlen vergleichen. Mit Lernblatt und Übungsaufgaben.")
HINWEIS = ("Die Zeichen <, > und = ziehst du in die Lücken oder tippst sie an. "
           "Fehlt in einem Bruch nur eine Zahl, tippst du nur diese Zahl ins Feld. "
           "Alle Aufgaben und Namen sind selbst ausgedacht. Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_ZEICHEN = "Vergleichen mit <, > und ="
T_NENNER = "Gleicher Nenner: Zähler vergleichen"
T_ZAEHLER = "Gleicher Zähler: Nenner vergleichen"
T_EINS = "Vergleichen mit 1 und mit 1/2"
T_GEMISCHT = "Unechte Brüche und gemischte Zahlen vergleichen"

A = "A – Gleicher Nenner"
B = "B – Gleicher Zähler"
C = "C – Vergleichen mit 1 und mit 1/2"
D = "D – Unechte Brüche und gemischte Zahlen"
E = "E – Klassenarbeits-Mix"

ABC = "abcdef"

# ------------------------------------------------------------------ eigene Helfer (nur in diesem Modul)

NENNER_WORT = {2: "Halbe", 3: "Drittel", 4: "Viertel", 5: "Fünftel", 6: "Sechstel", 7: "Siebtel", 8: "Achtel", 9: "Neuntel",
               10: "Zehntel", 11: "Elftel", 12: "Zwölftel", 13: "Dreizehntel", 14: "Vierzehntel", 15: "Fünfzehntel",
               16: "Sechzehntel", 20: "Zwanzigstel", 100: "Hundertstel"}


def zn(s):
    """'z/n' -> (z, n) wie geschrieben (ohne Kürzen)."""
    z, n = s.split("/")
    return int(z), int(n)


def zeichen_luecke(frage, paare, abschnitt, info, **k):
    """Lückentext mit Vergleichszeichen (Wortbank <, >, = immer in derselben Reihenfolge, damit die Reihenfolge nichts verrät)."""
    zeilen, used = [], set()
    for i, (a, b) in enumerate(paare):
        c = zeichen(a, b)
        used.add(c)
        zeilen.append(f"{ABC[i]}) {a} {{{{{c}}}}} {b}")
    extra = [c for c in "<>=" if c not in used]
    t = luecke(frage, "\n".join(zeilen), abschnitt, extra=extra, info=info, **k)
    assert set(t["wortbank"]) == {"<", ">", "="}
    t["wortbank"] = ["<", ">", "="]
    return t


def mc_bild(frage, richtig, buchstaben, abschnitt, **kw):
    """Auswahl zu einem Bild mit Punkten A, B, C …: Antworten in fester Reihenfolge A, B, C (nicht gemischt),
    sonst stünde im Kästchen „A“ der Punkt „C“ (wie mc_bild in mathe_p1a.py)."""
    assert richtig in buchstaben
    t = mc(frage, richtig, [b for b in buchstaben if b != richtig], abschnitt, mischen=False, **kw)
    t["antworten"] = list(buchstaben)
    t["richtig"] = buchstaben.index(richtig)
    return t


def gn(a, b):
    """Erklärung bei gleichem Nenner: '5/9 > 2/9, denn 5 > 2'."""
    (za, na), (zb, nb) = zn(a), zn(b)
    assert na == nb and za != zb
    c = zeichen(a, b)
    return f"{a} {c} {b}, denn {za} {c} {zb}"


def gz(a, b):
    """Erklärung bei gleichem Zähler: '1/5 > 1/9, denn Fünftel sind größer als Neuntel'."""
    (za, na), (zb, nb) = zn(a), zn(b)
    assert za == zb and na != nb
    c = zeichen(a, b)
    assert (c == ">") == (na < nb)
    return f"{a} {c} {b}, denn {NENNER_WORT[na]} sind {'größer' if na < nb else 'kleiner'} als {NENNER_WORT[nb]}"


def halb(s):
    """Vergleich mit 1/2 über das Doppelte des Zählers: '3/7 < 1/2 (2 · 3 = 6 und 6 < 7)'."""
    z, n = zn(s)
    d = 2 * z
    c = "<" if d < n else (">" if d > n else "=")
    assert c == zeichen(s, "1/2")
    return f"{s} {c} 1/2 (2 · {z} = {d} und {d} {c} {n})"


def eins(s):
    """Vergleich mit 1: '9/8 > 1 (Zähler 9 > Nenner 8)'."""
    z, n = zn(s)
    c = zeichen(s, "1")
    if c == "=":
        return f"{s} = 1 (Zähler gleich Nenner)"
    return f"{s} {c} 1 (Zähler {z} {c} Nenner {n})"


def gem(s):
    """Unechter Bruch -> Text mit Rechenweg: '19/7 = 2 5/7 (19 : 7 = 2 Rest 5)'."""
    z, n = zn(s)
    g, r = divmod(z, n)
    assert g >= 1
    if r == 0:
        return f"{s} = {g} ({z} : {n} = {g})"
    assert wert(f"{g} {r}/{n}") == Fraction(z, n)
    return f"{s} = {g} {r}/{n} ({z} : {n} = {g} Rest {r})"


def svg_vergleich(zeilen):
    """Wie svg_rechnung, aber mit dem Zeichen < (in SVG als &lt; geschrieben; '§' ist nur ein Platzhalter mit einem Zeichen Breite)."""
    z2 = [["§" if x == "<" else x for x in z] for z in zeilen]
    s = svg_rechnung(z2, breite=420)
    assert s.count(">§</text>") == sum(z.count("<") for z in zeilen)
    return s.replace(">§</text>", ">&lt;</text>")


# ------------------------------------------------------------------ Lernblatt

def lernblatt():
    # Beispiele prüfen
    assert Fraction(2, 7) < Fraction(5, 7) and Fraction(4, 4) == 1
    assert Fraction(1, 6) < Fraction(3, 6) < Fraction(5, 6)
    assert Fraction(4, 9) < Fraction(7, 9)
    bsp_ordnen = ["5/11", "2/11", "9/11", "6/11"]
    geordnet = sorted(bsp_ordnen, key=wert)
    assert geordnet == ["2/11", "5/11", "6/11", "9/11"]
    assert [x for x in range(4, 6) if Fraction(3, 10) < Fraction(x, 10) < Fraction(5, 10)] == [4]
    assert Fraction(1, 3) > Fraction(1, 8) and Fraction(2, 3) > Fraction(2, 8)
    assert Fraction(5, 8) < 1 and Fraction(8, 8) == 1 and Fraction(11, 8) > 1
    assert Fraction(3, 8) < Fraction(1, 2) == Fraction(4, 8) < Fraction(5, 8)
    assert Fraction(2, 5) < Fraction(1, 2) < Fraction(4, 7)
    assert wert("3 1/6") > wert("2 5/6") and wert("4 2/9") < wert("4 7/9")
    assert gemischt(Fraction(13, 4)) == (3, 1, 4) and gemischt(Fraction(18, 5)) == (3, 3, 5)
    assert Fraction(1, 4) < Fraction(1, 2) < Fraction(3, 5) and Fraction(13, 4) < Fraction(18, 5)
    assert gemischt(Fraction(11, 4)) == (2, 3, 4) and Fraction(11, 4) < 3

    return [
        lb(T_ZEICHEN,
           "Beim **Vergleichen** fragst du: Welcher Bruch ist größer? Dafür gibt es drei Zeichen:\n"
           "- **<** heißt „ist kleiner als“: 2/7 < 5/7\n"
           "- **>** heißt „ist größer als“: 5/7 > 2/7\n"
           "- **=** heißt „ist gleich“: 4/4 = 1\n\n"
           "Eine Eselsbrücke: Die **offene Seite** des Zeichens zeigt immer zur größeren Zahl. Die **Spitze** zeigt zur kleineren Zahl.\n\n"
           "Ein Bruch ist ein **Anteil** an einem Ganzen. Vergleichen kannst du nur, wenn das Ganze gleich groß ist. "
           "Bei zwei gleich langen Streifen siehst du es sofort: Der Streifen mit mehr Farbe zeigt den größeren Bruch.\n\n"
           "**Der Größe nach ordnen** heißt: Du schreibst die Brüche in eine Reihe, vom kleinsten zum größten oder vom größten zum kleinsten. "
           "Vom kleinsten zum größten setzt du < dazwischen: 1/6 < 3/6 < 5/6.",
           merke="Die offene Seite von < und > zeigt zur größeren Zahl, die Spitze zur kleineren.",
           bild=svg_vergleich([[(2, 7), "<", (5, 7)], [(5, 7), ">", (2, 7)]]),
           bildAlt="Zwei Zeilen: 2/7 < 5/7 und 5/7 > 2/7. Die offene Seite der Zeichen zeigt jeweils zu 5/7."),
        lb(T_NENNER,
           "Haben zwei Brüche denselben **Nenner**, heißen sie **gleichnamig**. Dann ist das Ganze in gleich große Stücke geteilt. "
           "Du musst nur zählen, wie viele Stücke es sind. Das sagt der **Zähler**.\n\n"
           "Beispiel: 4/9 und 7/9. Beides sind Neuntel. 4 Neuntel sind weniger als 7 Neuntel, denn 4 < 7. Also gilt 4/9 < 7/9.\n\n"
           f"**Ordnen** geht genauso: Du ordnest einfach die Zähler. Beispiel: {', '.join(bsp_ordnen)}. "
           f"Die Zähler der Größe nach: 2, 5, 6, 9. Also {' < '.join(geordnet)}.\n\n"
           "**Zahl einsetzen:** 3/10 < ?/10 < 5/10. Gesucht ist ein Zähler zwischen 3 und 5. Nur die 4 passt. Also 3/10 < 4/10 < 5/10.",
           merke="Gleicher Nenner: Der Bruch mit dem größeren Zähler ist größer.",
           bild=svg_streifen([(4, 9), (7, 9)]),
           bildAlt="Zwei gleich lange Streifen, beide in 9 gleiche Teile geteilt. Oben sind 4 Teile gefärbt (4/9), unten 7 Teile (7/9). Unten ist mehr gefärbt."),
        lb(T_ZAEHLER,
           "Haben zwei Brüche denselben **Zähler**, hast du gleich viele Stücke. Aber die Stücke sind verschieden groß. "
           "Der **Nenner** sagt, in wie viele Teile das Ganze geteilt ist.\n\n"
           "Teilst du eine Pizza in 3 Stücke, sind die Stücke groß. Teilst du sie in 8 Stücke, sind sie klein. "
           "Ein Drittel ist also größer als ein Achtel: 1/3 > 1/8.\n\n"
           "Das gilt auch für mehrere Stücke: 2 Drittel sind mehr als 2 Achtel. Also 2/3 > 2/8.\n\n"
           "Je **größer der Nenner**, desto **kleiner die Stücke**. Darum gilt bei gleichem Zähler: "
           "Der Bruch mit dem **kleineren Nenner** ist größer.\n\n"
           "Vorsicht: Das ist genau andersherum als beim Zähler! Viele denken: 8 ist größer als 3, also ist 1/8 größer. Das stimmt nicht.",
           merke="Gleicher Zähler: Der Bruch mit dem kleineren Nenner ist größer.",
           bild=svg_kreise([(3, 2), (8, 2)], beschriftung=["2/3", "2/8"]),
           bildAlt="Zwei gleich große Pizzen. Die linke ist in 3 Stücke geteilt, 2 sind gefärbt (2/3). "
                   "Die rechte ist in 8 Stücke geteilt, 2 sind gefärbt (2/8). Links ist viel mehr gefärbt."),
        lb(T_EINS,
           "Manchmal hilft eine **Vergleichszahl**. Die zwei wichtigsten sind 1 und 1/2.\n\n"
           "**Vergleich mit 1:** Ein Ganzes hat so viele Teile, wie der Nenner sagt: 1 = 8/8.\n"
           "- Zähler kleiner als Nenner: kleiner als 1 (5/8 < 1)\n"
           "- Zähler gleich Nenner: genau 1 (8/8 = 1)\n"
           "- Zähler größer als Nenner: größer als 1 (11/8 > 1)\n\n"
           "**Vergleich mit 1/2:** Ist der Zähler mehr als die Hälfte des Nenners? Bei 5/8 ist die Hälfte von 8 genau 4. "
           "5 ist mehr als 4, also 5/8 > 1/2. Und 3/8 < 1/2, denn 3 ist weniger als 4. "
           "Bei einem ungeraden Nenner verdoppelst du den Zähler: 4/7. Das Doppelte von 4 ist 8, und 8 > 7. Also 4/7 > 1/2.\n\n"
           "So vergleichst du schnell Brüche mit **verschiedenen Nennern**. Beispiel: 2/5 und 4/7. "
           "2/5 < 1/2, denn 2 · 2 = 4 und 4 < 5. Aber 4/7 > 1/2. Also gilt 2/5 < 4/7.",
           merke="Liegt ein Bruch unter 1/2 und der andere über 1/2, ist der Vergleich schon fertig.",
           bild=svg_zahlenstrahl(2, 8, [(Fraction(3, 8), None), (Fraction(1, 2), None), (Fraction(5, 8), None), (Fraction(11, 8), None)]),
           bildAlt="Zahlenstrahl von 0 bis 2, jedes Ganze in Achtel geteilt. Markiert sind 3/8 (links von 1/2), 1/2, 5/8 (rechts von 1/2) "
                   "und 1 3/8 (das ist 11/8, rechts von 1)."),
        lb(T_GEMISCHT,
           "Eine **gemischte Zahl** besteht aus Ganzen und einem Bruch. 2 3/4 liest man „zwei drei Viertel“ und meint 2 + 3/4.\n\n"
           "So vergleichst du gemischte Zahlen:\n"
           "- Zuerst die **Ganzen** vergleichen. Mehr Ganze heißt größer: 3 1/6 > 2 5/6, denn 3 > 2. Der Bruchteil ist dann egal.\n"
           "- Sind die Ganzen gleich, vergleichst du die **Bruchteile**: 4 2/9 < 4 7/9, denn 2/9 < 7/9.\n\n"
           "**Unechte Brüche** (Zähler größer als Nenner) wandelst du zuerst in gemischte Zahlen um. So siehst du die Ganzen. "
           "Rechne Zähler : Nenner. Beispiel: 13/4 und 18/5. 13 : 4 = 3 Rest 1, also 13/4 = 3 1/4. "
           "18 : 5 = 3 Rest 3, also 18/5 = 3 3/5. Die Ganzen sind gleich. 1/4 ist kleiner als 1/2, 3/5 ist größer als 1/2. Also 13/4 < 18/5.\n\n"
           "Auch mit einer natürlichen Zahl geht das: 11/4 = 2 3/4. Das ist weniger als 3. Also 11/4 < 3.",
           merke="Erst die Ganzen vergleichen, dann die Bruchteile. Unechte Brüche vorher in gemischte Zahlen umwandeln.",
           bild=svg_zahlenstrahl(4, 6, [(Fraction(17, 6), None), (Fraction(19, 6), None)], start=1),
           bildAlt="Zahlenstrahl von 1 bis 4, jedes Ganze in Sechstel geteilt. Markiert sind 2 5/6 (kurz vor der 3) und 3 1/6 (kurz nach der 3). "
                   "3 1/6 liegt weiter rechts, ist also größer."),
    ]


# ------------------------------------------------------------------ Block A: gleicher Nenner

def block_a():
    t = []
    # A1: Zeichen zuordnen
    t.append(zuordnen("Was bedeuten die Zeichen? Ordne zu.",
                      [("das Zeichen <", "ist kleiner als"), ("das Zeichen >", "ist größer als"), ("das Zeichen =", "ist gleich")], A,
                      extra=["ist ungefähr"],
                      info="< heißt „ist kleiner als“, > heißt „ist größer als“, = heißt „ist gleich“. "
                           "Die offene Seite zeigt immer zur größeren Zahl: 2/11 < 9/11 und 9/11 > 2/11."))
    assert Fraction(2, 11) < Fraction(9, 11)
    # A2: Streifen-Bild
    a, b = "4/10", "7/10"
    assert zeichen(a, b) == "<"
    t.append(mc(f"Die Streifen A und B sind gleich lang. A zeigt {a}, B zeigt {b}. Welche Aussage stimmt?",
                f"{a} < {b}", [f"{a} > {b}", f"{a} = {b}"], A,
                bild=svg_streifen([(4, 10, "A"), (7, 10, "B")]),
                bildAlt="Zwei gleich lange Streifen, beide in 10 gleiche Teile geteilt. Bei A sind 4 Teile gefärbt, bei B sind 7 Teile gefärbt.",
                info=f"Beide Streifen haben Zehntel, also gleich große Stücke. Bei B sind mehr Stücke gefärbt. {gn(a, b)}."))
    # A3: Zeichen, gleicher Nenner
    paare = [("5/9", "2/9"), ("3/11", "8/11"), ("9/10", "7/10")]
    t.append(zeichen_luecke("Setze <, > oder = ein. Die Brüche haben denselben Nenner.", paare, A,
                            info="Gleicher Nenner heißt: gleich große Stücke. Der größere Zähler gewinnt. "
                                 + "; ".join(f"{ABC[i]}) {gn(x, y)}" for i, (x, y) in enumerate(paare)) + "."))
    # A4: Ordnen, kleinster zuerst
    folge = ["1/15", "4/15", "7/15", "11/15", "14/15"]
    assert sorted(folge, key=wert) == folge and len({wert(x) for x in folge}) == len(folge)
    t.append(reihenfolge("Ordne die Brüche der Größe nach. Beginne mit dem kleinsten.", folge, A,
                         info="Alle Brüche sind Fünfzehntel. Du ordnest nur die Zähler: 1 < 4 < 7 < 11 < 14. Also " + " < ".join(folge) + "."))
    # A5: Ordnen, größter zuerst
    folge = ["11/12", "9/12", "7/12", "4/12", "2/12"]
    assert sorted(folge, key=wert, reverse=True) == folge and len({wert(x) for x in folge}) == len(folge)
    t.append(reihenfolge("Ordne die Brüche vom größten zum kleinsten.", folge, A,
                         info="Alle Brüche sind Zwölftel. Der größte Zähler kommt zuerst: "
                              + " > ".join(str(zn(x)[0]) for x in folge) + ". Also " + " > ".join(folge) + "."))
    # A6: fehlender Zähler, eindeutig
    teile = [(2, 4, 7), (8, 10, 11), (47, 49, 100)]
    zeilen, inf = [], []
    for i, (lo, hi, n) in enumerate(teile):
        moegl = [x for x in range(0, 2 * n) if Fraction(lo, n) < Fraction(x, n) < Fraction(hi, n)]
        assert len(moegl) == 1, moegl
        x = moegl[0]
        zeilen.append(f"{ABC[i]}) {lo}/{n} < {L(x)}/{n} < {hi}/{n}")
        inf.append(f"{ABC[i]}) zwischen {lo} und {hi} liegt nur die {x}")
    t.append(luecke("Welcher Zähler passt? Es gibt jeweils nur eine Lösung.", "\n".join(zeilen), A, wortbank=False,
                    info="Der Nenner ist gleich, also suchst du einen Zähler zwischen den beiden Zählern. " + "; ".join(inf) + "."))
    # A7: mehrere richtige
    ref = "5/12"
    richtig = ["7/12", "11/12", "6/12"]
    falsch = ["1/12", "4/12", "5/12"]
    assert all(wert(x) > wert(ref) for x in richtig) and all(wert(x) <= wert(ref) for x in falsch)
    t.append(mc(f"Welche Brüche sind größer als {ref}? Es gibt mehrere richtige Antworten.", richtig, falsch, A,
                info=f"Alle Brüche sind Zwölftel. Größer als {ref} sind die Brüche mit einem Zähler größer als 5: 6/12, 7/12 und 11/12. "
                     f"5/12 ist gleich groß, nicht größer. 1/12 und 4/12 sind kleiner."))
    # A8: tf wahr
    assert Fraction(8, 13) > Fraction(6, 13)
    t.append(tf("8/13 ist größer als 6/13.", True, A,
                info=f"Beide Brüche sind Dreizehntel. {gn('8/13', '6/13')}. Die Aussage stimmt."))
    # A9: tf falsch (Regel verdreht)
    t.append(tf("Bei gleichem Nenner ist der Bruch mit dem kleineren Zähler größer.", False, A,
                info="Das ist verdreht. Bei gleichem Nenner sind die Stücke gleich groß. Mehr Stücke sind mehr. "
                     "Also ist der Bruch mit dem größeren Zähler größer, zum Beispiel 5/6 > 1/6."))
    assert Fraction(5, 6) > Fraction(1, 6)
    # A10: Sachaufgabe
    mia, noah, emma = "3/10", "8/10", "6/10"
    assert max([mia, noah, emma], key=wert) == noah and len({mia, noah, emma}) == 3
    t.append(mc(f"Mia, Noah und Emma haben gleich große Tafeln Schokolade. Jede Tafel hat 10 Stücke. "
                f"Mia isst {mia} ihrer Tafel. Noah isst {noah}. Emma isst {emma}. Wer hat am meisten gegessen?",
                "Noah", ["Mia", "Emma", "Alle gleich viel"], A,
                info=f"Alle Anteile sind Zehntel. Der größte Zähler ist {zn(noah)[0]}. Also hat Noah am meisten gegessen: "
                     f"{emma} < {noah} und {mia} < {noah}."))
    return t


# ------------------------------------------------------------------ Block B: gleicher Zähler

def block_b():
    t = []
    # B1: Pizzabild
    assert Fraction(1, 3) > Fraction(1, 6)
    t.append(mc("Beide Pizzen sind gleich groß. Links ist 1/3 gefärbt, rechts 1/6. Welche Aussage stimmt?",
                "1/3 > 1/6", ["1/3 < 1/6", "1/3 = 1/6"], B,
                bild=svg_kreise([(3, 1), (6, 1)], beschriftung=["1/3", "1/6"]),
                bildAlt="Zwei gleich große Pizzen. Die linke ist in 3 Stücke geteilt, ein Stück ist gefärbt. Die rechte ist in 6 Stücke geteilt, ein Stück ist gefärbt.",
                info=f"Ein Drittel ist ein größeres Stück als ein Sechstel. Je mehr Stücke, desto kleiner jedes Stück. {gz('1/3', '1/6')}."))
    # B2: Zeichen, gleicher Zähler
    paare = [("1/5", "1/9"), ("2/11", "2/3"), ("6/7", "6/11"), ("7/12", "7/10")]
    t.append(zeichen_luecke("Setze <, > oder = ein. Die Brüche haben denselben Zähler.", paare, B,
                            tipp="Je größer der Nenner, desto kleiner sind die Stücke.",
                            info="Gleicher Zähler: Der kleinere Nenner gibt die größeren Stücke. "
                                 + "; ".join(f"{ABC[i]}) {gz(x, y)}" for i, (x, y) in enumerate(paare)) + "."))
    # B3: gemischt: mal gleicher Nenner, mal gleicher Zähler
    paare = [("5/6", "5/9"), ("7/13", "11/13"), ("4/15", "4/13")]
    erk = [gz(*paare[0]), gn(*paare[1]), gz(*paare[2])]
    t.append(zeichen_luecke("Setze <, > oder = ein. Achtung: Mal ist der Nenner gleich, mal der Zähler.", paare, B,
                            tipp="Schau zuerst: Ist der Nenner gleich oder der Zähler?",
                            info="a) Gleicher Zähler: " + erk[0] + ". b) Gleicher Nenner: " + erk[1] + ". c) Gleicher Zähler: " + erk[2] + "."))
    # B4: Ordnen, Zähler 1
    folge = ["1/12", "1/10", "1/7", "1/5", "1/2"]
    assert sorted(folge, key=wert) == folge
    t.append(reihenfolge("Alle Brüche haben den Zähler 1. Ordne sie vom kleinsten zum größten.", folge, B,
                         tipp="Welcher Nenner macht die kleinsten Stücke?",
                         info="Je größer der Nenner, desto kleiner das Stück. Zwölftel sind die kleinsten Stücke, Halbe die größten. Also "
                              + " < ".join(folge) + "."))
    # B5: Ordnen, Zähler 3, größter zuerst
    folge = ["3/4", "3/5", "3/7", "3/10", "3/11"]
    assert sorted(folge, key=wert, reverse=True) == folge
    t.append(reihenfolge("Alle Brüche haben den Zähler 3. Ordne sie vom größten zum kleinsten.", folge, B,
                         info="Gleicher Zähler: Der kleinste Nenner gibt die größten Stücke. Die Nenner 4, 5, 7, 10, 11 werden größer, "
                              "die Brüche werden kleiner. Also " + " > ".join(folge) + "."))
    # B6: fehlender Nenner, eindeutig
    teile = [("2/7", "<", "2/5"), ("5/9", ">", "5/11"), ("1/4", "<", "1/2")]
    zeilen, inf = [], []
    for i, (lo, rel, hi) in enumerate(teile):
        z = zn(lo)[0]
        assert zn(hi)[0] == z
        if rel == "<":
            moegl = [x for x in range(1, 50) if wert(lo) < Fraction(z, x) < wert(hi)]
        else:
            moegl = [x for x in range(1, 50) if wert(lo) > Fraction(z, x) > wert(hi)]
        assert len(moegl) == 1, (lo, hi, moegl)
        x = moegl[0]
        zeilen.append(f"{ABC[i]}) {lo} {rel} {z}/{L(x)} {rel} {hi}")
        n1, n2 = sorted([zn(lo)[1], zn(hi)[1]])
        inf.append(f"{ABC[i]}) der Nenner muss zwischen {n1} und {n2} liegen, also {x}")
    t.append(luecke("Welcher Nenner passt? Es gibt jeweils nur eine Lösung.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Ein größerer Nenner macht den Bruch kleiner.",
                    info="Der Zähler ist gleich. Der gesuchte Bruch liegt dazwischen, also liegt auch sein Nenner zwischen den beiden Nennern. "
                         + "; ".join(inf) + "."))
    # B7: Sachaufgabe gleicher Zähler
    noah, emma = "3/6", "3/10"
    assert wert(noah) > wert(emma)
    t.append(mc("Noah und Emma haben gleich große Pizzen. Noahs Pizza ist in 6 Stücke geteilt. Er isst 3 Stücke. "
                "Emmas Pizza ist in 10 Stücke geteilt. Sie isst auch 3 Stücke. Wer hat mehr gegessen?",
                "Noah", ["Emma", "Beide gleich viel"], B,
                info=f"Noah isst {noah}, Emma isst {emma}. Beide essen 3 Stücke, aber Noahs Stücke sind größer. {gz(noah, emma)}."))
    # B8: tf falsch
    assert Fraction(1, 8) < Fraction(1, 6)
    t.append(tf("Paul sagt: „1/8 ist größer als 1/6, weil 8 größer ist als 6.“ Paul hat recht.", False, B,
                info=f"Paul hat nicht recht. Ein größerer Nenner bedeutet kleinere Stücke. {gz('1/8', '1/6')}."))
    # B9: tf wahr
    t.append(tf("Haben zwei Brüche denselben Zähler, ist der Bruch mit dem kleineren Nenner größer.", True, B,
                info="Das stimmt. Der kleinere Nenner teilt das Ganze in weniger Teile. Die Teile sind größer. Beispiel: 4/5 > 4/9."))
    assert Fraction(4, 5) > Fraction(4, 9)
    # B10: frei
    assert Fraction(1, 3) > Fraction(1, 5)
    t.append(frei("Erkläre mit einer Pizza, warum 1/3 größer ist als 1/5.",
                  "Teilt man eine Pizza in 3 Stücke, sind die Stücke groß. Teilt man die gleiche Pizza in 5 Stücke, sind die Stücke kleiner. "
                  "1/3 ist ein Stück von 3, 1/5 ist ein Stück von 5. Ein Drittel ist also größer als ein Fünftel: 1/3 > 1/5.",
                  ["Der Nenner sagt, in wie viele Stücke die Pizza geteilt wird. Mehr Stücke bedeutet kleinere Stücke.",
                   "Darum ist ein Drittel größer als ein Fünftel (1/3 > 1/5)."],
                  2, B))
    return t


# ------------------------------------------------------------------ Block C: mit 1 und 1/2 vergleichen

def block_c():
    t = []
    # C1: zuordnen kleiner/gleich/größer als 1
    links = ["7/9", "12/11", "6/6", "13/8", "9/10"]
    rechts = {"<": "kleiner als 1", "=": "gleich 1", ">": "größer als 1"}
    paare = [(x, rechts[zeichen(x, "1")]) for x in links]
    assert [p[1] for p in paare] == ["kleiner als 1", "größer als 1", "gleich 1", "größer als 1", "kleiner als 1"]
    t.append(zuordnen("Ist der Bruch kleiner als 1, gleich 1 oder größer als 1? Ordne zu.", paare, C,
                      info="Vergleiche Zähler und Nenner: " + "; ".join(eins(x) for x in links) + "."))
    # C2: kleiner als 1/2
    richtig, falsch = ["3/7", "5/12", "2/9"], ["4/8", "6/10", "7/12"]
    assert all(wert(x) < Fraction(1, 2) for x in richtig) and all(wert(x) >= Fraction(1, 2) for x in falsch)
    t.append(mc("Welche Brüche sind kleiner als 1/2? Es gibt mehrere richtige Antworten.", richtig, falsch, C,
                tipp="Verdopple den Zähler und vergleiche mit dem Nenner.",
                info="Kleiner als 1/2 heißt: Das Doppelte des Zählers ist kleiner als der Nenner. "
                     + "; ".join(halb(x) for x in richtig + falsch) + "."))
    # C3: größer als 1/2
    richtig, falsch = ["6/11", "5/7", "9/16"], ["5/10", "3/10", "7/15"]
    assert all(wert(x) > Fraction(1, 2) for x in richtig) and all(wert(x) <= Fraction(1, 2) for x in falsch)
    t.append(mc("Welche Brüche sind größer als 1/2? Es gibt mehrere richtige Antworten.", richtig, falsch, C,
                info="Größer als 1/2 heißt: Das Doppelte des Zählers ist größer als der Nenner. "
                     + "; ".join(halb(x) for x in richtig + falsch) + ". 5/10 ist genau 1/2, also nicht größer."))
    # C4: mit 1 vergleichen
    paare = [("9/8", "1"), ("5/6", "1"), ("7/7", "1"), ("14/13", "1")]
    t.append(zeichen_luecke("Setze <, > oder = ein. Vergleiche mit 1.", paare, C,
                            info="Ist der Zähler kleiner als der Nenner, ist der Bruch kleiner als 1. Sind beide gleich, ist er genau 1. "
                                 + "; ".join(f"{ABC[i]}) {eins(x)}" for i, (x, _) in enumerate(paare)) + "."))
    # C5: über 1/2 vergleichen (verschiedene Nenner)
    paare = [("2/7", "5/9"), ("7/10", "4/9"), ("5/11", "6/8")]
    for x, y in paare:   # einer liegt unter, der andere über 1/2
        assert (wert(x) - Fraction(1, 2)) * (wert(y) - Fraction(1, 2)) < 0
    t.append(zeichen_luecke("Setze <, > oder = ein. Vergleiche beide Brüche mit 1/2.", paare, C,
                            tipp="Liegt ein Bruch unter 1/2 und der andere über 1/2?",
                            info="Hier sind die Nenner verschieden. Der Vergleich mit 1/2 hilft: "
                                 + "; ".join(f"{ABC[i]}) {halb(x)} und {halb(y)}, also {x} {zeichen(x, y)} {y}" for i, (x, y) in enumerate(paare)) + "."))
    # C6: über 1 vergleichen
    paare = [("6/5", "8/9"), ("3/4", "7/6"), ("10/10", "5/5")]
    for x, y in paare[:2]:
        assert (wert(x) - 1) * (wert(y) - 1) < 0
    t.append(zeichen_luecke("Setze <, > oder = ein. Vergleiche beide Brüche mit 1.", paare, C,
                            info="Ein Bruch über 1 ist größer als ein Bruch unter 1. "
                                 f"a) {eins('6/5')} und {eins('8/9')}, also 6/5 > 8/9. "
                                 f"b) {eins('3/4')} und {eins('7/6')}, also 3/4 < 7/6. "
                                 "c) 10/10 = 1 und 5/5 = 1, also 10/10 = 5/5."))
    assert zeichen("6/5", "8/9") == ">" and zeichen("3/4", "7/6") == "<" and zeichen("10/10", "5/5") == "="
    # C7: Zahlen ergänzen
    n1 = 11
    z2 = 12 // 2
    z3 = 20 // 2
    moegl = [x for x in range(20) if Fraction(7, 9) < Fraction(x, 9) < 1]
    assert moegl == [8] and Fraction(z2, 12) == Fraction(1, 2) and Fraction(z3, 20) == Fraction(1, 2)
    t.append(luecke("Ergänze die fehlende Zahl. Es gibt jeweils nur eine Lösung.",
                    f"a) 1 = {L(n1)}/{n1}\nb) 1/2 = {L(z2)}/12\nc) 7/9 < {L(moegl[0])}/9 < 1", C, wortbank=False,
                    info=f"a) Ein Ganzes sind {n1} Elftel: 1 = {n1}/{n1}. b) Die Hälfte von 12 ist {z2}: 1/2 = {z2}/12. "
                         f"c) 1 = 9/9. Zwischen 7/9 und 9/9 liegt nur 8/9."))
    # C8: tf wahr
    assert wert("8/15") > Fraction(1, 2)
    t.append(tf("8/15 ist größer als 1/2.", True, C,
                info=f"Das stimmt: {halb('8/15')}. 8/15 ist knapp größer als 1/2."))
    # C9: tf falsch
    assert wert("6/13") < Fraction(1, 2)
    t.append(tf("6/13 ist größer als 1/2.", False, C,
                info=f"Das stimmt nicht: {halb('6/13')}. 6/13 ist knapp kleiner als 1/2."))
    # C10: Zahlenstrahl (Antworten A, B, C in fester Reihenfolge, nicht gemischt)
    pa, pb, pc = Fraction(2, 6), Fraction(5, 6), Fraction(8, 6)
    assert pa < Fraction(1, 2) < pb < 1 < pc
    t.append(mc_bild("Auf dem Zahlenstrahl sind A, B und C markiert. Welcher Punkt liegt zwischen 1/2 und 1?",
                "B", "ABC", C,
                bild=svg_zahlenstrahl(2, 6, [(pa, "A"), (pb, "B"), (pc, "C")]),
                bildAlt="Zahlenstrahl von 0 bis 2, jedes Ganze in 6 gleiche Teile geteilt. Die Punkte A, B und C sind markiert. Wo sie liegen, siehst du im Bild.",
                tipp="Wo liegt 1/2, wenn ein Ganzes in Sechstel geteilt ist?",
                info="1/2 = 3/6. A liegt bei 2/6, das ist vor 1/2. B liegt bei 5/6, also zwischen 3/6 und 6/6 = 1. "
                     "C liegt bei 8/6 = 1 2/6, also hinter der 1."))
    return t


# ------------------------------------------------------------------ Block D: unechte Brüche und gemischte Zahlen

def block_d():
    t = []
    # D1: Ganze vergleichen
    paare = [("3 1/4", "2 3/4"), ("1 5/6", "4 1/6"), ("5 4/9", "5 8/9")]
    t.append(zeichen_luecke("Setze <, > oder = ein. Vergleiche zuerst die Ganzen.", paare, D,
                            info="a) 3 Ganze sind mehr als 2 Ganze, also 3 1/4 > 2 3/4. b) 1 Ganzes ist weniger als 4 Ganze, also 1 5/6 < 4 1/6. "
                                 f"c) Die Ganzen sind gleich (5). Dann zählen die Bruchteile: {gn('4/9', '8/9')}. Also 5 4/9 < 5 8/9."))
    assert [zeichen(x, y) for x, y in paare] == [">", "<", "<"]
    # D2: gleiche Ganze
    paare = [("2 3/4", "2 3/7"), ("4 5/11", "4 9/11"), ("3 4/10", "3 7/11")]
    assert [zeichen(x, y) for x, y in paare] == [">", "<", "<"]
    t.append(zeichen_luecke("Setze <, > oder = ein. Die Ganzen sind gleich. Vergleiche die Bruchteile.", paare, D,
                            tipp="Bei c) hilft der Vergleich mit 1/2.",
                            info=f"a) Gleicher Zähler: {gz('3/4', '3/7')}. b) Gleicher Nenner: {gn('5/11', '9/11')}. "
                                 f"c) {halb('4/10')} und {halb('7/11')}, also 3 4/10 < 3 7/11."))
    # D3: unechte Brüche ordnen
    folge = ["13/7", "9/4", "11/3", "21/5"]
    assert sorted(folge, key=wert) == folge and len({gemischt(wert(x))[0] for x in folge}) == 4
    t.append(reihenfolge("Wandle die Brüche zuerst in gemischte Zahlen um. Ordne sie dann vom kleinsten zum größten.", folge, D,
                         tipp="Rechne Zähler : Nenner. Dann siehst du die Ganzen.",
                         info="; ".join(gem(x) for x in folge) + ". Die Ganzen sind 1, 2, 3 und 4. Also " + " < ".join(folge) + "."))
    # D4: größte Zahl
    opts = ["25/6", "3 5/6", "31/8", "4 1/3"]
    werte = [wert(x) for x in opts]
    assert max(werte) == wert("4 1/3") and werte.count(max(werte)) == 1
    mc_falsch_pruefen(wert("4 1/3"), ["25/6", "3 5/6", "31/8"])
    t.append(mc("Welche Zahl ist am größten?", "4 1/3", ["25/6", "3 5/6", "31/8"], D,
                tipp="Schreibe zuerst alle Zahlen als gemischte Zahlen.",
                info=f"{gem('25/6')}. {gem('31/8')}. 3 5/6 und 3 7/8 haben nur 3 Ganze. "
                     f"Übrig bleiben 4 1/6 und 4 1/3. Gleicher Zähler: {gz('1/3', '1/6')}. Also ist 4 1/3 am größten."))
    # D5: unechter Bruch gegen gemischte Zahl
    paare = [("15/4", "3 3/4"), ("22/7", "3 2/7"), ("4", "13/3")]
    assert [zeichen(x, y) for x, y in paare] == ["=", "<", "<"]
    t.append(zeichen_luecke("Setze <, > oder = ein. Wandle die unechten Brüche zuerst um.", paare, D,
                            info=f"a) {gem('15/4')}. Beide Zahlen sind gleich. b) {gem('22/7')}. 1/7 < 2/7, also 22/7 < 3 2/7. "
                                 f"c) {gem('13/3')}. Das ist mehr als 4, also 4 < 13/3."))
    # D6: tf wahr
    assert wert("2 1/9") > wert("1 8/9")
    t.append(tf("Ben sagt: „2 1/9 ist größer als 1 8/9, weil 2 Ganze mehr sind als 1 Ganzes.“ Ben hat recht.", True, D,
                info="Ben hat recht. Zuerst vergleicht man die Ganzen: 2 > 1. Der Bruchteil spielt dann keine Rolle. "
                     "1 8/9 ist noch kleiner als 2, also auch kleiner als 2 1/9."))
    # D7: tf falsch
    assert wert("13/5") < 3
    t.append(tf("13/5 ist größer als 3.", False, D,
                info=f"Das stimmt nicht. {gem('13/5')}. 2 3/5 ist kleiner als 3. Zum Vergleich: 3 = 15/5."))
    # D8: frei
    assert wert("19/4") == wert("4 3/4") and wert("19/4") > wert("4 1/2")
    t.append(frei("Anna sagt: „19/4 ist kleiner als 4 1/2.“ Hat sie recht? Begründe.",
                  "Nein, Anna hat nicht recht. 19 : 4 = 4 Rest 3, also 19/4 = 4 3/4. Beide Zahlen haben 4 Ganze. "
                  "Dann vergleicht man die Bruchteile: 3/4 ist größer als 1/2. Also ist 19/4 > 4 1/2.",
                  ["Umwandeln: 19/4 = 4 3/4.",
                   "Vergleich: gleiche Ganze, 3/4 > 1/2. Also ist 19/4 größer als 4 1/2. Anna hat nicht recht."],
                  2, D))
    # D9: ganze Zahl dazwischen
    lo, hi = Fraction(23, 6), Fraction(25, 6)
    ganz = [k for k in range(10) if lo < k < hi]
    assert ganz == [4]
    t.append(kurz_zahl("Welche natürliche Zahl liegt zwischen 23/6 und 25/6?", ganz[0], D,
                       tipp="Wandle beide Brüche in gemischte Zahlen um.",
                       info=f"{gem('23/6')}. {gem('25/6')}. Dazwischen liegt die 4. Zur Probe: 4 = 24/6."))
    return t


# ------------------------------------------------------------------ Block E: Klassenarbeits-Mix

def block_e():
    t = []
    # E1: Zeichen, alles gemischt
    paare = [("13/20", "9/20"), ("5/12", "5/7"), ("12/12", "1"), ("2 1/4", "1 3/4")]
    assert [zeichen(x, y) for x, y in paare] == [">", "<", "=", ">"]
    t.append(zeichen_luecke("Setze <, > oder = ein.", paare, E,
                            info=f"a) Gleicher Nenner: {gn('13/20', '9/20')}. b) Gleicher Zähler: {gz('5/12', '5/7')}. "
                                 "c) Zähler gleich Nenner: 12/12 = 1. d) Mehr Ganze: 2 > 1, also 2 1/4 > 1 3/4.",
                            lesen=[T_NENNER, T_ZAEHLER, T_EINS, T_GEMISCHT]))
    # E2: Ordnen, Zähler 5
    folge = ["5/12", "5/9", "5/8", "5/6"]
    assert sorted(folge, key=wert) == folge
    t.append(reihenfolge("Ordne vom kleinsten zum größten. Alle Brüche haben den Zähler 5.", folge, E,
                         info="Gleicher Zähler: Der größte Nenner gibt die kleinsten Stücke. Zwölftel sind am kleinsten, Sechstel am größten. Also "
                              + " < ".join(folge) + ".",
                         lesen=T_ZAEHLER))
    # E3: fehlende Zahl
    m1 = [x for x in range(30) if Fraction(10, 13) < Fraction(x, 13) < Fraction(12, 13)]
    m2 = [x for x in range(1, 30) if Fraction(5, 13) < Fraction(5, x) < Fraction(5, 11)]
    assert m1 == [11] and m2 == [12]
    t.append(luecke("Setze die passende Zahl ein. Es gibt jeweils nur eine Lösung.",
                    f"a) 10/13 < {L(m1[0])}/13 < 12/13\nb) 5/13 < 5/{L(m2[0])} < 5/11", E, wortbank=False,
                    tipp="Bei b) ist der Zähler gleich. Denk an die Größe der Stücke.",
                    info=f"a) Gleicher Nenner: Der Zähler muss zwischen 10 und 12 liegen, also {m1[0]}. "
                         f"b) Gleicher Zähler: Der Nenner muss zwischen 11 und 13 liegen, also {m2[0]}. Es gilt 5/13 < 5/12 < 5/11.",
                    lesen=[T_NENNER, T_ZAEHLER]))
    # E4: größer als 1, mehrere richtige
    richtig, falsch = ["9/7", "21/20", "5/3"], ["15/16", "11/11", "12/13"]
    assert all(wert(x) > 1 for x in richtig) and all(wert(x) <= 1 for x in falsch)
    t.append(mc("Welche Brüche sind größer als 1? Es gibt mehrere richtige Antworten.", richtig, falsch, E,
                info="Größer als 1 heißt: Der Zähler ist größer als der Nenner. " + "; ".join(eins(x) for x in richtig + falsch) + ".",
                lesen=T_EINS))
    # E5: zwischen 1/2 und 1
    opts = ["5/14", "9/14", "15/14", "7/14"]
    dazw = [x for x in opts if Fraction(1, 2) < wert(x) < 1]
    assert dazw == ["9/14"] and wert("7/14") == Fraction(1, 2)
    t.append(mc("Welcher Bruch liegt zwischen 1/2 und 1?", "9/14", ["5/14", "15/14", "7/14"], E,
                info=f"{halb('5/14')}. {halb('9/14')}, und 9/14 < 1. {eins('15/14')}. 7/14 ist genau 1/2, liegt also nicht dazwischen.",
                lesen=T_EINS))
    # E6: Sachaufgabe gleicher Nenner
    emma, jonas, leonie = "3/7", "1/7", "6/7"
    assert max([emma, jonas, leonie], key=wert) == leonie and sorted([emma, jonas, leonie], key=wert) == [jonas, emma, leonie]
    t.append(mc(f"Emma, Jonas und Leonie laufen dieselbe Strecke. Nach einer Minute hat Emma {emma} der Strecke geschafft. "
                f"Jonas hat {jonas} geschafft, Leonie {leonie}. Wer ist am weitesten gekommen?",
                "Leonie", ["Emma", "Jonas"], E,
                info=f"Alle Anteile sind Siebtel. Der größte Zähler ist {zn(leonie)[0]}. {jonas} < {emma} < {leonie}. Leonie ist am weitesten.",
                lesen=T_NENNER))
    # E7: Sachaufgabe gleicher Zähler
    sara, finn = "2/5", "2/9"
    assert wert(sara) > wert(finn)
    t.append(mc(f"Sara und Finn haben gleich lange Bänder. Sara schneidet {sara} ihres Bandes ab. Finn schneidet {finn} seines Bandes ab. "
                "Wer hat das längere Stück abgeschnitten?",
                "Sara", ["Finn", "Beide gleich lang"], E,
                info=f"Gleicher Zähler: {gz(sara, finn)}. Saras Stück ist länger.",
                lesen=T_ZAEHLER))
    # E8: unechte Brüche und gemischte Zahlen
    paare = [("17/3", "5 1/3"), ("2 3/10", "2 7/10"), ("6 1/2", "13/2")]
    assert [zeichen(x, y) for x, y in paare] == [">", "<", "="]
    t.append(zeichen_luecke("Setze <, > oder = ein.", paare, E,
                            info=f"a) {gem('17/3')}. 2/3 > 1/3, also 17/3 > 5 1/3. b) Gleiche Ganze, {gn('3/10', '7/10')}. "
                                 f"c) {gem('13/2')}, also 6 1/2 = 13/2.",
                            lesen=T_GEMISCHT))
    # E9: frei
    assert Fraction(7, 9) > Fraction(7, 12)
    t.append(frei("Vergleiche 7/9 und 7/12. Welcher Bruch ist größer? Erkläre, wie du vorgehst.",
                  "Beide Brüche haben den Zähler 7. Man hat also gleich viele Stücke. Neuntel sind größer als Zwölftel, "
                  "denn das Ganze ist in weniger Teile geteilt. Also ist 7/9 > 7/12.",
                  ["Erkannt: gleicher Zähler, also gleich viele Stücke.",
                   "Neuntel sind größere Stücke als Zwölftel, also 7/9 > 7/12."],
                  2, E, lesen=T_ZAEHLER))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    auf = aufgaben()
    for bl, n in ((A, (8, 12)), (B, (8, 12)), (C, (8, 12)), (D, (8, 12)), (E, (8, 10))):
        k = sum(1 for x in auf if x["abschnitt"] == bl)
        assert n[0] <= k <= n[1], (bl, k)
    assert 40 <= len(auf) <= 48, len(auf)
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), auf, hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: [T_ZEICHEN, T_NENNER], B: T_ZAEHLER, C: T_EINS, D: T_GEMISCHT,
                  E: [T_NENNER, T_ZAEHLER, T_EINS, T_GEMISCHT]})
    for x in p["aufgaben"]:
        if x["abschnitt"] == E:
            assert x.get("lesen"), x["frage"]
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
