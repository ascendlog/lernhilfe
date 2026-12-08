"""Mathe Teil 6a: Brüche subtrahieren, gleichnamig und ungleichnamig (Mathearbeit 15.12.2026).

Gleichnamig subtrahieren und vollständig kürzen, ungleichnamig über den Hauptnenner, von 1 subtrahieren (1 = 8/8),
Probe mit Plus, typische Fehler (Nenner subtrahiert), Sachaufgaben (Rest einer Pizza, eines Weges) und Rechenketten mit Plus und Minus.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.
Eigener Zeichen-Helfer (nicht in mathe_lib): svg_wegnehmen – Streifen, die weggenommenen Teile sind durchgestrichen.
"""
from mathe_lib import *                      # noqa: F401,F403
from mathe_lib import _svg, _label           # noqa: F401

ID = "mathe-6a-subtrahieren"
TITEL = "Mathe Teil 6a: Brüche subtrahieren (gleichnamig und ungleichnamig)"
BESCHREIBUNG = ("Brüche subtrahieren: mit gleichem Nenner, mit verschiedenen Nennern über den Hauptnenner und von 1. "
                "Dazu die Probe mit Plus, typische Fehler, Sachaufgaben und Rechenketten mit Plus und Minus.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder. "
           "Kürze jedes Ergebnis vollständig. Alle Aufgaben und Namen sind selbst ausgedacht. "
           "Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_GLEICH = "Gleichnamige Brüche subtrahieren"
T_UNGLEICH = "Ungleichnamige Brüche subtrahieren"
T_EINS = "Von 1 subtrahieren"
T_PROBE = "Probe und typische Fehler beim Subtrahieren"

A = "A – Gleichnamige Brüche subtrahieren"
B = "B – Ungleichnamige Brüche subtrahieren"
C = "C – Von 1 subtrahieren, Probe und Fehler"
D = "D – Sachaufgaben und Rechenketten"
E = "E – Klassenarbeits-Mix"

M = "−"   # Minuszeichen im Text


# ---------------------------------------------------------------- Rechenhelfer (alles über Fraction geprüft)

def fr(z, n):
    return f"{z}/{n}"


def term(t):
    """(z, n) als Text; (1, 1) ist die natürliche Zahl 1."""
    return "1" if t == (1, 1) else fr(*t)


def nachher(z, n):
    """Schritte nach dem ungekürzten Ergebnis z/n: vollständig gekürzt, dann als gemischte Zahl (falls größer als 1)."""
    f = Fraction(z, n)
    out = []
    if ggt(z, n) > 1:
        out.append(str(f.numerator) if f.denominator == 1 else fr(f.numerator, f.denominator))
    if f > 1 and f.denominator != 1:
        out.append(T(f))
    return out


def kette(terme, ops, hn=None):
    """Rechenweg über den (Haupt-)Nenner, von links nach rechts. terme: [(z, n)], ops: ['−' oder '+'].
    Rückgabe: (Text des Rechenwegs, Ergebnis, Nenner, erweiterte Zähler, Zähler des ungekürzten Ergebnisses).
    Kein Zwischenergebnis und kein Ergebnis darf 0 oder negativ sein."""
    assert len(ops) == len(terme) - 1
    h = hn or hauptnenner(*[n for _, n in terme])
    assert all(h % n == 0 for _, n in terme), (terme, h)
    es = [z * (h // n) for z, n in terme]
    zs, r = es[0], Fraction(*terme[0])
    for op, e, t in zip(ops, es[1:], terme[1:]):
        assert op in (M, "+")
        zs = zs - e if op == M else zs + e
        r = r - Fraction(*t) if op == M else r + Fraction(*t)
        assert zs > 0 and r > 0, (terme, ops)
    assert Fraction(zs, h) == r

    def zeile(texte):
        s = texte[0]
        for op, x in zip(ops, texte[1:]):
            s += f" {op} {x}"
        return s
    schritte = [zeile([term(t) for t in terme])]
    if any(n != h for _, n in terme):
        schritte.append(zeile([fr(e, h) for e in es]))
    schritte.append(fr(zs, h))
    schritte += nachher(zs, h)
    return " = ".join(schritte), r, h, es, zs


def minus(a, b, hn=None):
    return kette([a, b], [M], hn)


def plus(a, b, hn=None):
    return kette([a, b], ["+"], hn)


def abc(i):
    return "abcd"[i] + ")"


# ---------------------------------------------------------------- Zeichnung (eigener Helfer)

def svg_wegnehmen(z, n, weg, breite=560):
    """Streifen aus n gleich großen Teilen. Die ersten z Teile sind gefärbt (das hat man am Anfang);
    die letzten `weg` davon sind hell und durchgestrichen (werden weggenommen). Darunter eine Legende."""
    assert 0 < weg <= z <= n
    x0, y, h = 20, 16, 60
    w = breite / n
    g = []
    for k in range(n):
        x = x0 + k * w
        fill = BLAU if k < z - weg else (BLAU_HELL if k < z else "#ffffff")
        g.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>')
        if z - weg <= k < z:
            g.append(f'<line x1="{x + 7:.1f}" y1="{y + 7}" x2="{x + w - 7:.1f}" y2="{y + h - 7}" stroke="{ORANGE}" stroke-width="4"/>'
                     f'<line x1="{x + w - 7:.1f}" y1="{y + 7}" x2="{x + 7:.1f}" y2="{y + h - 7}" stroke="{ORANGE}" stroke-width="4"/>')
    ly = y + h + 26
    s = 24

    def kaestchen(x, fill, kreuz):
        k = f'<rect x="{x}" y="{ly}" width="{s}" height="{s}" fill="{fill}" stroke="#222" stroke-width="2"/>'
        if kreuz:
            k += (f'<line x1="{x + 4}" y1="{ly + 4}" x2="{x + s - 4}" y2="{ly + s - 4}" stroke="{ORANGE}" stroke-width="3"/>'
                  f'<line x1="{x + s - 4}" y1="{ly + 4}" x2="{x + 4}" y2="{ly + s - 4}" stroke="{ORANGE}" stroke-width="3"/>')
        return k
    g.append(kaestchen(x0, BLAU, False) + _label(x0 + s + 8, ly + 19, "bleibt", anchor="start", size=19))
    g.append(kaestchen(x0 + 130, BLAU_HELL, True) + _label(x0 + 130 + s + 8, ly + 19, "wird weggenommen", anchor="start", size=19))
    if z < n:
        g.append(kaestchen(x0 + 380, "#ffffff", False) + _label(x0 + 380 + s + 8, ly + 19, "nicht gefärbt", anchor="start", size=19))
    return _svg(breite + 40, ly + s + 14, ''.join(g))


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    # Beispiele, alle im Code geprüft
    b1, r1, *_ = minus((7, 8), (3, 8))
    assert b1 == "7/8 − 3/8 = 4/8 = 1/2" and r1 == Fraction(1, 2)
    b2, r2, *_ = minus((13, 6), (5, 6))
    assert b2 == "13/6 − 5/6 = 8/6 = 4/3 = 1 1/3"
    u1, ru1, h1, *_ = minus((5, 6), (3, 4))
    assert u1 == "5/6 − 3/4 = 10/12 − 9/12 = 1/12" and h1 == 12
    u2, *_ = minus((7, 10), (1, 2))
    assert u2 == "7/10 − 1/2 = 7/10 − 5/10 = 2/10 = 1/5"
    u3, ru3, *_ = minus((5, 6), (3, 4), hn=24)
    assert u3 == "5/6 − 3/4 = 20/24 − 18/24 = 2/24 = 1/12" and ru3 == ru1
    u4, *_ = kette([(7, 8), (1, 2), (1, 4)], [M, "+"])
    assert u4 == "7/8 − 1/2 + 1/4 = 7/8 − 4/8 + 2/8 = 5/8"
    assert Fraction(1, 2) - Fraction(1, 3) == Fraction(1, 6) and Fraction(1, 2) == Fraction(3, 6) and Fraction(1, 3) == Fraction(2, 6)
    e1, *_ = minus((1, 1), (3, 8))
    assert e1 == "1 − 3/8 = 8/8 − 3/8 = 5/8"
    e2, *_ = minus((1, 1), (5, 12))
    assert e2 == "1 − 5/12 = 12/12 − 5/12 = 7/12"
    e3, *_ = minus((1, 1), (3, 10))
    assert e3 == "1 − 3/10 = 10/10 − 3/10 = 7/10"
    e4, *_ = minus((1, 1), (2, 6))
    assert e4 == "1 − 2/6 = 6/6 − 2/6 = 4/6 = 2/3"
    p1, *_ = plus((1, 12), (3, 4))
    assert p1 == "1/12 + 3/4 = 1/12 + 9/12 = 10/12 = 5/6"
    f1, *_ = minus((7, 9), (4, 9))
    assert f1 == "7/9 − 4/9 = 3/9 = 1/3"
    f2, *_ = minus((4, 5), (1, 3))
    assert f2 == "4/5 − 1/3 = 12/15 − 5/15 = 7/15"
    assert Fraction(3, 4) == Fraction(6, 8) and Fraction(1, 2) + Fraction(1, 4) == Fraction(3, 4)

    return [
        lb(T_GLEICH,
           "Zwei Brüche mit demselben **Nenner** heißen **gleichnamig**. Ihre Stücke sind gleich groß. "
           "Beim **Subtrahieren** (minus rechnen) nimmst du Stücke weg.\n\n"
           "So rechnest du: **Zähler minus Zähler**. Der **Nenner bleibt** gleich. Er sagt ja nur, wie groß die Stücke sind.\n\n"
           "Beispiel: 7/8 − 3/8. Du hast 7 Achtel. Du nimmst 3 Achtel weg. Es bleiben 4 Achtel. "
           "Im Bild sind die weggenommenen Stücke durchgestrichen.\n\n"
           f"Zum Schluss **kürzt du vollständig**. Hier geht es mit der Kürzungszahl 4: {b1}.\n\n"
           f"Unechte Brüche rechnest du genauso: {b2}. Das Ergebnis ist größer als 1. "
           "Dann schreibst du es als **gemischte Zahl**. 1 1/3 liest man „eins ein Drittel“ und meint 1 + 1/3.",
           merke="Gleicher Nenner: Zähler minus Zähler, der Nenner bleibt, dann vollständig kürzen.",
           bild=svg_wegnehmen(7, 8, 3),
           bildAlt="Ein Streifen aus 8 gleich großen Teilen. 7 Teile sind gefärbt. 3 davon sind durchgestrichen, sie werden weggenommen. 4 gefärbte Teile bleiben, 1 Teil ist nicht gefärbt."),
        lb(T_UNGLEICH,
           "Haben Brüche **verschiedene Nenner**, heißen sie **ungleichnamig**. Ihre Stücke sind verschieden groß. "
           "So kannst du nicht direkt abziehen. Du machst die Brüche zuerst gleichnamig.\n\n"
           "So gehst du vor:\n"
           "- Suche den **Hauptnenner**. Das ist die kleinste Zahl, in die beide Nenner passen.\n"
           "- **Erweitere** beide Brüche auf den Hauptnenner.\n"
           "- Rechne Zähler minus Zähler. Der Nenner bleibt.\n"
           "- Kürze vollständig.\n\n"
           f"Beispiel: 5/6 − 3/4. Der Hauptnenner ist 12. Also: {u1}.\n\n"
           f"Manchmal passt ein Nenner in den anderen. Dann erweiterst du nur einen Bruch: {u2}.\n\n"
           "Das Bild zeigt 1/2 − 1/3. Es gilt 1/2 = 3/6 und 1/3 = 2/6. Der Unterschied ist 1/6.\n\n"
           f"Du findest den Hauptnenner nicht? Multipliziere die Nenner. Das geht immer, nur werden die Zahlen größer: {u3}.\n\n"
           f"Bei drei Brüchen mit Plus und Minus bringst du alle auf einen Hauptnenner. Dann rechnest du von links nach rechts: {u4}.",
           merke="Verschiedene Nenner: erst auf den Hauptnenner erweitern, dann Zähler minus Zähler.",
           bild=svg_streifen([(1, 2), (3, 6), (1, 3), (2, 6)]),
           bildAlt="Vier gleich lange Streifen: 1/2, 3/6, 1/3 und 2/6. 1/2 ist genauso lang wie 3/6. 1/3 ist genauso lang wie 2/6. Der Unterschied ist ein Sechstel."),
        lb(T_EINS,
           "Ein Ganzes kannst du als Bruch schreiben. Zähler und Nenner sind dann gleich: 1 = 2/2 = 3/3 = 8/8 = 12/12.\n\n"
           "Willst du einen Bruch von 1 abziehen, schreibst du die 1 mit **demselben Nenner**, den der Bruch hat.\n\n"
           f"Beispiel: {e1}. Im Bild ist ein ganzer Streifen in 8 Teile geteilt. 3 Teile werden weggenommen. 5 Teile bleiben.\n\n"
           f"Daraus folgt eine schnelle **Regel**: Neuer Zähler = Nenner minus Zähler. Der Nenner bleibt. Beispiel: {e2}.\n\n"
           f"So rechnest du auch aus, was **zum Ganzen fehlt**. Mia hat 3/10 eines Puzzles gelegt. Es fehlen noch {e3}.\n\n"
           f"Auch hier kürzt du am Ende vollständig: {e4}.",
           merke="Von 1 subtrahieren: Schreibe die 1 als Bruch mit demselben Nenner, zum Beispiel 1 = 8/8.",
           bild=svg_wegnehmen(8, 8, 3),
           bildAlt="Ein Streifen aus 8 gleich großen Teilen. Alle 8 Teile sind gefärbt, das ist ein Ganzes. 3 Teile sind durchgestrichen, sie werden weggenommen. 5 Teile bleiben."),
        lb(T_PROBE,
           "Mit der **Probe** prüfst du dein Ergebnis. Minus wird durch Plus rückgängig gemacht. "
           "Rechne: Ergebnis plus die abgezogene Zahl. Kommt die erste Zahl heraus, stimmt die Rechnung.\n\n"
           f"Beispiel: {u1}. Probe: {p1}. Das stimmt.\n\n"
           "Ein schneller Check: Bei Minus ist das Ergebnis immer kleiner als die erste Zahl.\n\n"
           "**Typische Fehler:**\n"
           f"- Nenner minus Nenner: 7/9 − 4/9 = 3/0. Falsch! Der Nenner bleibt: {f1}. Ein Nenner ist nie 0.\n"
           f"- Nicht gleichnamig gemacht: 4/5 − 1/3 = 3/2. Falsch! Richtig ist {f2}.\n"
           "- Nur den Nenner erweitert: 3/4 = 3/8. Falsch! Der Zähler wird mit erweitert: 3/4 = 6/8.\n"
           "- Nicht gekürzt: 4/8 stehen gelassen. Kürze vollständig: 4/8 = 1/2.\n"
           "- Beim Rätsel falsch herum gerechnet: Bei ? − 1/4 = 1/2 rechnest du 1/2 + 1/4 = 3/4, nicht 1/2 − 1/4.",
           merke="Probe mit Plus: Ergebnis plus abgezogene Zahl muss die erste Zahl ergeben.",
           bild=svg_rechnung([[(5, 6), M, (3, 4), "=", (10, 12), M, (9, 12), "=", (1, 12)],
                              ["Probe:", (1, 12), "+", (9, 12), "=", (10, 12), "=", (5, 6)]]),
           bildAlt="Rechnung: 5/6 − 3/4 = 10/12 − 9/12 = 1/12. Darunter die Probe: 1/12 + 9/12 = 10/12 = 5/6."),
    ]


# ---------------------------------------------------------------- Block A: gleichnamig

def bl_a():
    t = []
    # A1 Bild: Wegnehmen ablesen
    z, n, weg = 9, 10, 4
    txt, r, h, es, zs = minus((z, n), (weg, n))
    assert zs == 5 and r == Fraction(1, 2) and ggt(zs, n) == 5
    t.append(luecke("Das Bild zeigt eine Minus-Aufgabe. Am Anfang hast du alle blauen Teile, auch die durchgestrichenen. Die durchgestrichenen Teile werden weggenommen. "
                    "Schreibe die Aufgabe auf. Kürze das Ergebnis am Ende vollständig.",
                    f"{L(z)}/{n} {M} {L(weg)}/{n} = {L(zs)}/{n} = {LW(r)}", A, wortbank=False,
                    bild=svg_wegnehmen(z, n, weg),
                    bildAlt="Ein Streifen aus 10 gleich großen Teilen. Einige Teile sind gefärbt. Einige gefärbte Teile sind durchgestrichen. Wie viele, siehst du im Bild.",
                    info=f"Gefärbt sind {z} von {n} Teilen, also {fr(z, n)}. Davon werden {weg} weggenommen. Es bleiben {zs} Teile. "
                         f"Rechnung: {txt}. Kürzungszahl {ggt(zs, n)}."))
    # A2 einfach, nichts zu kürzen
    items = [((6, 11), (1, 11)), ((8, 9), (4, 9)), ((12, 13), (7, 13))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, *_ = minus(a, b)
        assert ist_voll(r.numerator, r.denominator) and r.denominator == a[1]
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. Die Nenner sind gleich. Kürze vollständig.", "\n".join(zeilen), A, wortbank=False,
                    info="Zähler minus Zähler, der Nenner bleibt. " + "; ".join(infos) + ". Hier kann man nicht weiter kürzen."))
    # A3 Regel
    t.append(mc("Wie subtrahierst du zwei Brüche mit gleichem Nenner?",
                "Zähler minus Zähler. Der Nenner bleibt gleich.",
                ["Zähler minus Zähler und Nenner minus Nenner.", "Nenner minus Nenner. Der Zähler bleibt gleich.",
                 "Zähler minus Zähler. Dann die Nenner addieren."], A,
                info=f"Der Nenner sagt nur, wie groß die Stücke sind. Beim Wegnehmen ändert sich die Stückgröße nicht. "
                     f"Beispiel: {minus((7, 11), (3, 11))[0]}. Wer die Nenner subtrahiert, bekommt den Nenner 0, und das gibt es nicht."))
    # A4 mit Zwischenschritt kürzen
    items = [((7, 9), (1, 9)), ((13, 16), (3, 16)), ((11, 12), (5, 12))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, h, es, zs = minus(a, b)
        assert ggt(zs, h) > 1
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {L(zs)}/{h} = {LW(r)}")
        infos.append(f"{txt} (Kürzungszahl {ggt(zs, h)})")
    t.append(luecke("Rechne. Schreibe zuerst das ungekürzte Ergebnis. Kürze dann vollständig.", "\n".join(zeilen), A, wortbank=False,
                    tipp="Suche die größte Zahl, durch die Zähler und Nenner beide teilbar sind.",
                    info="; ".join(infos) + "."))
    # A5 tf wahr
    txt, r, *_ = minus((11, 18), (5, 18))
    assert txt == "11/18 − 5/18 = 6/18 = 1/3"
    t.append(tf("Diese Rechnung ist richtig: 11/18 − 5/18 = 6/18 = 1/3.", True, A,
                info=f"Zähler minus Zähler: 11 − 5 = 6, der Nenner 18 bleibt. 6/18 kürzt man durch 6 zu 1/3. Also stimmt {txt}."))
    # A6 zuordnen
    roh = [((7, 12), (1, 12)), ((8, 15), (3, 15)), ((9, 16), (5, 16)), ((13, 20), (9, 20))]
    paare, infos = [], []
    for a, b in roh:
        txt, r, *_ = minus(a, b)
        paare.append((f"{fr(*a)} {M} {fr(*b)}", T(r)))
        infos.append(txt)
    werte = [wert(b) for _, b in paare]
    assert len(set(werte)) == len(werte)
    extra = ["1/6"]
    assert all(wert(x) not in werte for x in extra)
    t.append(zuordnen("Rechne und kürze vollständig. Ordne jeder Aufgabe ihr Ergebnis zu.", paare, A, extra=extra,
                      info="; ".join(infos) + ". 1/6 passt zu keiner Aufgabe."))
    # A7 unechte Brüche, Ergebnis größer als 1 oder natürliche Zahl
    items = [((13, 5), (3, 5)), ((15, 8), (5, 8)), ((17, 10), (9, 10))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, *_ = minus(a, b)
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    assert [T(minus(a, b)[1]) for a, b in items] == ["2", "1 1/4", "4/5"]
    t.append(luecke("Rechne. " + FORM_AUTO + " Kommt eine natürliche Zahl heraus, schreibe nur die Zahl.", "\n".join(zeilen), A, wortbank=False,
                    tipp="Unechte Brüche rechnest du genauso: Zähler minus Zähler. Danach kürzen und umwandeln.",
                    info="; ".join(infos) + ". 10/5 ist die natürliche Zahl 2. 5/4 ist 1 Ganzes und 1 Viertel, also 1 1/4."))
    # A8 Zahlenstrahl: Abstand
    pa, pb = Fraction(1, 8), Fraction(7, 8)
    txt, r, *_ = minus((7, 8), (1, 8))
    assert r == pb - pa == Fraction(3, 4)
    t.append(luecke("Lies am Zahlenstrahl ab, wo A und B liegen. Berechne dann den Abstand von A bis B. Kürze den Abstand vollständig.",
                    f"A liegt bei {L(1)}/8.\nB liegt bei {L(7)}/8.\nAbstand von A bis B: {LW(r)}", A, wortbank=False,
                    bild=svg_zahlenstrahl(1, 8, [(pa, "A"), (pb, "B")]),
                    bildAlt="Zahlenstrahl von 0 bis 1. Die Strecke von 0 bis 1 ist in 8 gleich große Abschnitte geteilt. Zwei Punkte A und B sind markiert. Wo sie liegen, siehst du im Bild.",
                    tipp="Jeder kleine Abschnitt ist 1/8. Zähle die Abschnitte von 0 aus.",
                    info=f"Von 0 bis 1 sind 8 Abschnitte, jeder ist 1/8. A liegt 1 Abschnitt rechts von der 0, also bei 1/8. B liegt 7 Abschnitte rechts von der 0, also bei 7/8. "
                         f"Abstand: {txt}."))
    # A9 mehrere richtige
    opts = [((11, 16), (3, 16)), ((7, 10), (2, 10)), ((13, 18), (4, 18)), ((5, 9), (1, 9)), ((6, 7), (3, 7)), ((11, 12), (4, 12))]
    richtig, falsch, infos = [], [], []
    for a, b in opts:
        txt, r, *_ = minus(a, b)
        s = f"{fr(*a)} {M} {fr(*b)}"
        (richtig if r == Fraction(1, 2) else falsch).append(s)
        infos.append(txt)
    assert len(richtig) == 3 and len(falsch) == 3
    t.append(mc("Bei welchen Aufgaben ist das Ergebnis 1/2? Mehrere sind richtig.", richtig, falsch, A,
                tipp="Rechne jede Aufgabe aus und kürze vollständig.",
                info="; ".join(infos) + "."))
    return t


# ---------------------------------------------------------------- Block B: ungleichnamig

def bl_b():
    t = []
    # B1 Hauptnenner finden
    items = [((1, 4), (5, 6)), ((1, 6), (3, 8)), ((3, 5), (7, 10))]
    hn = [hauptnenner(a[1], b[1]) for a, b in items]
    assert hn == [12, 24, 10]
    t.append(luecke("Finde den Hauptnenner. Das ist der kleinste gemeinsame Nenner.",
                    "\n".join(f"{abc(i)} {fr(*a)} und {fr(*b)}: {L(h)}" for i, ((a, b), h) in enumerate(zip(items, hn))), B, wortbank=False,
                    tipp="Zähle die Vielfachen des größeren Nenners auf. Welches passt auch zum anderen Nenner?",
                    info="a) Vielfache von 6: 6, 12. Die 4 passt erst in 12. b) Vielfache von 8: 8, 16, 24. Die 6 passt erst in 24. "
                         "c) Die 5 passt schon in 10. Der Hauptnenner ist 10."))
    # B2 mit Zwischenschritt, Hauptnenner vorgegeben
    txt, r, h, es, zs = minus((2, 3), (1, 4))
    assert h == 12 and es == [8, 3] and r == Fraction(5, 12)
    t.append(luecke("Der Hauptnenner ist 12. Erweitere beide Brüche. Rechne dann. Kürze vollständig.",
                    f"2/3 {M} 1/4 = {L(es[0])}/12 {M} {L(es[1])}/12 = {LW(r)}", B, wortbank=False,
                    info=f"2/3 mit 4 erweitert ist 8/12. 1/4 mit 3 erweitert ist 3/12. {txt}."))
    # B3 ein Nenner passt in den anderen
    items = [((9, 10), (1, 5)), ((7, 9), (1, 3)), ((5, 12), (1, 4))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, h, es, zs = minus(a, b)
        assert h == max(a[1], b[1]) and a[1] != b[1]
        mitte = f"{fr(*a)} {M} {L(es[1])}/{h}" if a[1] == h else f"{L(es[0])}/{h} {M} {fr(*b)}"
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {mitte} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Hier passt ein Nenner in den anderen. Erweitere den Bruch mit dem kleineren Nenner. Rechne dann. Kürze vollständig.",
                    "\n".join(zeilen), B, wortbank=False,
                    info="; ".join(infos) + "."))
    # B4 Hauptnenner = Produkt
    items = [((1, 2), (2, 7)), ((4, 5), (3, 4)), ((2, 3), (2, 5))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, h, es, zs = minus(a, b)
        assert h == a[1] * b[1]
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {L(es[0])}/{h} {M} {L(es[1])}/{h} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Erweitere beide Brüche auf den Hauptnenner. Er steht schon da. Rechne dann. Kürze vollständig.",
                    "\n".join(zeilen), B, wortbank=False,
                    info="Die Nenner haben keinen gemeinsamen Teiler außer 1. Darum ist der Hauptnenner das Produkt der Nenner. " + "; ".join(infos) + "."))
    # B5 typische Fehler als Ablenker
    txt, r, *_ = minus((7, 8), (1, 4))
    assert r == Fraction(5, 8)
    f_nenner = fr(7 - 1, 8 - 4)                 # auch die Nenner subtrahiert
    ohne_txt, f_ohne_w, *_ = minus((7, 8), (1, 8))   # bei 1/4 nur den Nenner geändert (1/8 statt 2/8)
    f_ohne = T(f_ohne_w)
    f_add = fr(7 - 1, 8 + 4)                    # Nenner addiert
    falsch = [f_nenner, f_ohne, f_add]
    mc_falsch_pruefen(r, falsch)
    assert falsch == ["6/4", "3/4", "6/12"]
    t.append(mc("Rechne 7/8 − 1/4. Welches Ergebnis ist richtig?", T(r), falsch, B,
                info=f"Hauptnenner 8: {txt}. {f_nenner} entsteht, wenn man auch die Nenner subtrahiert. "
                     f"{f_ohne} entsteht, wenn man bei 1/4 nur den Nenner ändert (1/8 statt 2/8): {ohne_txt}. "
                     f"{f_add} entsteht, wenn man die Nenner addiert."))
    # B6 Hauptnenner und Ergebnis
    items = [((5, 6), (3, 8)), ((8, 9), (5, 6)), ((11, 12), (3, 8))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, h, es, zs = minus(a, b)
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)}: Hauptnenner {L(h)}, Ergebnis {LW(r)}")
        infos.append(f"Hauptnenner {h}: {txt}")
    t.append(luecke("Bestimme zuerst den Hauptnenner. Rechne dann. Kürze das Ergebnis vollständig.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Der Hauptnenner ist hier nicht das Produkt der Nenner. Suche in den Vielfachen des größeren Nenners.",
                    info="; ".join(infos) + "."))
    # B7 Reihenfolge der Schritte
    txt, r, h, es, zs = minus((3, 8), (1, 6))
    assert h == 24 and es == [9, 4] and zs == 5 and ist_voll(5, 24)
    t.append(reihenfolge("Bringe die Rechenschritte für 3/8 − 1/6 in die richtige Reihenfolge.",
                         [f"Hauptnenner suchen: {h}", f"Erweitern: {fr(es[0], h)} {M} {fr(es[1], h)}", f"Zähler subtrahieren: {fr(zs, h)}",
                          f"Prüfen, ob man kürzen kann: {fr(zs, h)} ist schon vollständig gekürzt"], B,
                         info=f"Erst gleichnamig machen, dann rechnen, zum Schluss kürzen: {txt}."))
    # B8 am Ende kürzen
    items = [((3, 4), (5, 12)), ((5, 6), (1, 12)), ((7, 10), (1, 6))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, h, es, zs = minus(a, b)
        assert ggt(zs, h) > 1
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. Kürze vollständig. Achtung: Bei allen drei Aufgaben musst du am Ende kürzen.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Bei c) ist der Hauptnenner 30.",
                    info="; ".join(infos) + "."))
    # B9 zuordnen
    roh = [((3, 5), (1, 2)), ((5, 6), (2, 3)), ((4, 5), (1, 4)), ((7, 8), (1, 3))]
    paare, infos = [], []
    for a, b in roh:
        txt, r, *_ = minus(a, b)
        paare.append((f"{fr(*a)} {M} {fr(*b)}", T(r)))
        infos.append(txt)
    werte = [wert(b) for _, b in paare]
    assert len(set(werte)) == len(werte)
    extra = ["1/3"]
    assert all(wert(x) not in werte for x in extra)
    t.append(zuordnen("Ordne jeder Aufgabe ihr Ergebnis zu. Die Ergebnisse sind vollständig gekürzt.", paare, B, extra=extra,
                      tipp="Mache jede Aufgabe zuerst gleichnamig.",
                      info="; ".join(infos) + ". 1/3 passt zu keiner Aufgabe."))
    # B10 unechte Brüche
    items = [((7, 4), (2, 3)), ((5, 2), (3, 4))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, *_ = minus(a, b)
        assert r > 1
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. " + FORM_AUTO, "\n".join(zeilen), B, wortbank=False,
                    info="; ".join(infos) + "."))
    return t


# ---------------------------------------------------------------- Block C: von 1 subtrahieren, Probe, Fehler

def bl_c():
    t = []
    # C1 1 = n/n
    items = [(4, 7), (4, 9), (3, 11)]
    zeilen, infos = [], []
    for i, b in enumerate(items):
        txt, r, h, es, zs = minus((1, 1), b)
        assert es[0] == h == b[1]
        zeilen.append(f"{abc(i)} 1 {M} {fr(*b)} = {L(h)}/{h} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Schreibe die 1 als Bruch mit dem passenden Nenner. Rechne dann. Kürze vollständig.", "\n".join(zeilen), C, wortbank=False,
                    lesen=T_EINS,
                    info="Die 1 bekommt denselben Nenner wie der Bruch. " + "; ".join(infos) + "."))
    # C2 ergänzen zu 1
    items = [(2, 9), (7, 15), (5, 13)]
    zeilen, infos = [], []
    for i, b in enumerate(items):
        txt, r, *_ = minus((1, 1), b)
        assert r + Fraction(*b) == 1
        zeilen.append(f"{abc(i)} {fr(*b)} + {LW(r)} = 1")
        infos.append(txt)
    t.append(luecke("Was fehlt bis zum Ganzen? Ergänze. Kürze vollständig.", "\n".join(zeilen), C, wortbank=False, lesen=T_EINS,
                    tipp="Rechne 1 minus den Bruch.",
                    info="Was zum Ganzen fehlt, rechnest du mit 1 minus den Bruch: " + "; ".join(infos) + "."))
    # C3 Pizza im Bild
    n, k = 10, 6
    txt, r, *_ = minus((1, 1), (k, n))
    assert r == Fraction(2, 5)
    t.append(luecke("Ben teilt eine Pizza in 10 gleiche Stücke. Die gefärbten Stücke sind noch da. Die anderen Stücke hat er schon gegessen. "
                    "Welcher Anteil der Pizza ist gegessen? Kürze vollständig.",
                    f"Gegessen ist {LW(r)} der Pizza.", C, wortbank=False, lesen=T_EINS,
                    bild=svg_kreise([(n, k)], r=90),
                    bildAlt="Eine Pizza in 10 gleich große Stücke geteilt. Einige Stücke sind gefärbt. Wie viele, siehst du im Bild.",
                    info=f"Noch da sind {k} von {n} Stücken, also {fr(k, n)}. Gegessen: {txt}."))
    # C4 frei: Regel
    t.append(frei("Formuliere eine Regel: Wie rechnest du schnell 1 minus einen echten Bruch? Verwende die Wörter Zähler und Nenner. Gib ein Beispiel an.",
                  f"Ich schreibe die 1 als Bruch mit demselben Nenner. Dann ist der neue Zähler: Nenner minus Zähler. Der Nenner bleibt gleich. "
                  f"Beispiel: {minus((1, 1), (3, 7))[0]}.",
                  ["Die 1 wird als Bruch mit demselben Nenner geschrieben (zum Beispiel 7/7).",
                   "Neuer Zähler = Nenner minus Zähler, der Nenner bleibt.",
                   "Ein passendes, richtiges Beispiel."], 3, C, lesen=T_EINS))
    # C5 tf: Probe deckt Fehler auf (falsch)
    txt, r, *_ = minus((3, 4), (1, 3))
    assert r == Fraction(5, 12)
    probe = Fraction(2, 12) + Fraction(1, 3)
    assert probe == Fraction(6, 12) and probe != Fraction(3, 4)
    t.append(tf("Mia rechnet 3/4 − 1/3 = 2/12. Ihre Probe: 2/12 + 1/3 = 2/12 + 4/12 = 6/12. Mias Rechnung stimmt.", False, C, lesen=T_PROBE,
                info=f"Die Probe muss 3/4 ergeben, also 9/12. Sie ergibt aber 6/12. Darum ist die Rechnung falsch. Richtig ist {txt}. "
                     f"Probe: 5/12 + 4/12 = 9/12 = 3/4."))
    # C6 Probe ausfüllen
    txt, r, h, es, zs = minus((7, 10), (1, 4))
    assert r == Fraction(9, 20) and h == 20
    ptxt, pr, ph, pes, pzs = plus((9, 20), (1, 4))
    assert pr == Fraction(7, 10) and ph == 20
    t.append(luecke("Lena rechnet 7/10 − 1/4 = 9/20. Mache die Probe mit Plus. Kürze am Ende vollständig.",
                    f"9/20 + 1/4 = 9/20 + {L(pes[1])}/20 = {L(pzs)}/20 = {LW(pr)}", C, wortbank=False, lesen=T_PROBE,
                    info=f"Probe: {ptxt}. Es kommt die erste Zahl 7/10 heraus. Lenas Rechnung stimmt: {txt}."))
    # C7 mc: Fehler finden (Nenner subtrahiert)
    txt, r, *_ = minus((7, 10), (1, 5))
    assert fr(7 - 1, 10 - 5) == "6/5" and r == Fraction(1, 2)
    t.append(mc("Paul rechnet: 7/10 − 1/5 = 6/5. Was hat er falsch gemacht?",
                "Er hat die Nenner subtrahiert, statt gleichnamig zu machen.",
                ["Er hat die Zähler falsch subtrahiert. 7 − 1 ist nicht 6.", "Er hat nur vergessen, das Ergebnis zu kürzen.",
                 "Er hat alles richtig gemacht. 6/5 stimmt."], C, lesen=T_PROBE,
                info=f"Paul hat 7 − 1 = 6 und 10 − 5 = 5 gerechnet. Die Nenner subtrahiert man aber nie. Richtig: {txt}. "
                     "Du siehst den Fehler auch so: 6/5 ist größer als 7/10. Bei Minus muss das Ergebnis kleiner werden."))
    # C8 tf: Nenner subtrahiert (falsch)
    txt, r, *_ = minus((8, 11), (5, 11))
    t.append(tf("Bei 8/11 − 5/11 rechnet man 8 − 5 und 11 − 11. Das Ergebnis ist 3/0.", False, C, lesen=[T_GLEICH, T_PROBE],
                info=f"Der Nenner bleibt gleich. Nur die Zähler werden subtrahiert: {txt}. Ein Nenner ist nie 0."))
    # C9 mc: Fehler beim Erweitern
    txt, r, *_ = minus((2, 3), (1, 6))
    assert r == Fraction(1, 2) and Fraction(2, 6) != Fraction(2, 3)
    t.append(mc("Tim rechnet: 2/3 − 1/6 = 2/6 − 1/6 = 1/6. Wo steckt der Fehler?",
                "Beim Erweitern: 2/3 ist 4/6, nicht 2/6.",
                ["Beim Subtrahieren: 2 − 1 ist nicht 1.", "Er hätte 1/6 auf Drittel kürzen müssen.", "Es gibt keinen Fehler, 1/6 stimmt."], C, lesen=T_PROBE,
                info=f"Beim Erweitern werden Zähler und Nenner mit derselben Zahl multipliziert: 2/3 = 4/6. Tim hat nur den Nenner verändert. Richtig: {txt}."))
    # C10 frei: Fehler erklären
    txt, r, *_ = minus((5, 8), (1, 4))
    assert txt == "5/8 − 1/4 = 5/8 − 2/8 = 3/8" and Fraction(5 - 1, 8 - 4) == 1
    t.append(frei("Lea rechnet: 5/8 − 1/4 = 4/4 = 1. Erkläre ihren Fehler. Rechne die Aufgabe richtig.",
                  f"Lea hat die Zähler und auch die Nenner subtrahiert. Das ist falsch. Man muss erst gleichnamig machen: 1/4 = 2/8. "
                  f"Dann ist {txt}. Man sieht den Fehler auch so: 1 ist größer als 5/8. Bei Minus muss das Ergebnis kleiner werden.",
                  ["Fehler: Sie hat die Nenner subtrahiert und nicht gleichnamig gemacht.",
                   "Richtig: 5/8 − 2/8 = 3/8."], 2, C, lesen=T_PROBE))
    return t


# ---------------------------------------------------------------- Block D: Sachaufgaben und Rechenketten

def bl_d():
    t = []
    # D1 Rest einer Pizza
    txt, r, h, es, zs = kette([(1, 1), (1, 8), (1, 2)], [M, M])
    assert r == Fraction(3, 8)
    t.append(luecke("Anna kauft eine Pizza. Sie isst 1/8 der Pizza. Ihr Bruder isst 1/2 der Pizza. Welcher Anteil ist noch übrig? Kürze vollständig.",
                    f"Übrig sind {LW(r)} der Pizza.", D, wortbank=False, lesen=[T_EINS, T_UNGLEICH],
                    tipp="Die ganze Pizza ist 1. Ziehe beide Anteile ab.",
                    info=f"Die ganze Pizza ist 1 = 8/8. {txt}."))
    # D2 Rest eines Weges, auch in Metern
    txt, r, *_ = minus((9, 10), (2, 5))
    meter = r * 1000
    assert r == Fraction(1, 2) and meter.denominator == 1
    t.append(luecke("Noahs Schulweg ist 9/10 km lang. Er ist schon 2/5 km gegangen. Wie viel fehlt noch? "
                    "Gib den Rest als Bruch in km an, vollständig gekürzt. Gib ihn dann in Metern an.",
                    f"a) Es fehlen noch {LW(r)} km.\nb) Das sind {L(int(meter))} m.", D, wortbank=False, lesen=T_UNGLEICH,
                    info=f"a) {txt} km. b) 1 km = 1000 m. Die Hälfte von 1000 m sind {int(meter)} m."))
    # D3 Restzeit in Minuten
    txt, r, *_ = minus((3, 4), (1, 5))
    minuten = r * 60
    assert r == Fraction(11, 20) and minuten == 33 and Fraction(3, 4) * 60 == 45 and Fraction(1, 5) * 60 == 12
    t.append(kurz_zahl("Finn hat 3/4 Stunde Zeit für Hausaufgaben. Mathe dauert 1/5 Stunde. Wie viele Minuten bleiben für den Rest?",
                       int(minuten), D, einheit="min", lesen=T_UNGLEICH,
                       tipp="1 Stunde hat 60 Minuten.",
                       info=f"Weg 1: 3/4 h = 45 min und 1/5 h = 12 min. 45 min − 12 min = 33 min. "
                            f"Weg 2: {txt} h. 60 : 20 · 11 = 33 min."))
    # D4 Rest in einer Kanne
    txt, r, *_ = minus((9, 10), (3, 5))
    assert r == Fraction(3, 10)
    t.append(luecke("In einer Kanne sind 9/10 l Tee. Emma gießt 3/5 l in Tassen. Wie viele Liter Tee sind noch in der Kanne? Kürze vollständig.",
                    f"In der Kanne sind noch {LW(r)} l Tee.", D, wortbank=False, lesen=T_UNGLEICH,
                    info=f"{txt} l."))
    # D5 Rechenkette mit Zwischenschritt
    txt, r, h, es, zs = kette([(1, 2), (1, 6), (1, 4)], [M, "+"])
    assert h == 12 and es == [6, 2, 3] and r == Fraction(7, 12)
    t.append(luecke("Rechne von links nach rechts. Der Hauptnenner ist 12. Kürze vollständig.",
                    f"1/2 {M} 1/6 + 1/4 = {L(es[0])}/12 {M} {L(es[1])}/12 + {L(es[2])}/12 = {LW(r)}", D, wortbank=False, lesen=T_UNGLEICH,
                    info=f"Alle drei Brüche auf Zwölftel erweitern. Dann von links nach rechts: 6 − 2 = 4 und 4 + 3 = 7. {txt}."))
    # D6 Rechenketten, nur Ergebnis
    items = [([(4, 5), (1, 2), (1, 10)], [M, M]), ([(5, 9), (1, 6), (1, 3)], ["+", M])]
    zeilen, infos = [], []
    for i, (terme, ops) in enumerate(items):
        txt, r, *_ = kette(terme, ops)
        links = fr(*terme[0]) + "".join(f" {o} {fr(*x)}" for o, x in zip(ops, terme[1:]))
        zeilen.append(f"{abc(i)} {links} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne von links nach rechts. Kürze vollständig.", "\n".join(zeilen), D, wortbank=False, lesen=T_UNGLEICH,
                    tipp="Bringe alle drei Brüche auf einen Hauptnenner.",
                    info="; ".join(infos) + "."))
    # D7 Rest bei einer Klasse, Ablenker aus typischen Fehlern
    txt, r, *_ = kette([(1, 1), (1, 2), (2, 5)], [M, M])
    assert r == Fraction(1, 10)
    f_falsch_summe = Fraction(1 + 2, 2 + 5)  # 1/2 + 2/5 „=" 3/7 (Zähler und Nenner addiert)
    f_add = T(1 - f_falsch_summe)            # dann 1 − 3/7
    f_vergessen = T(Fraction(1, 2))          # nur die Radfahrer abgezogen
    f_summe = T(Fraction(1, 2) + Fraction(2, 5))   # Anteil Rad und Bus statt Rest
    falsch = [f_add, f_vergessen, f_summe]
    mc_falsch_pruefen(r, falsch)
    assert falsch == ["4/7", "1/2", "9/10"]
    t.append(mc("Eine Klasse fährt zum Zoo. 1/2 der Kinder fährt mit dem Rad. 2/5 fahren mit dem Bus. Der Rest läuft. Welcher Anteil der Kinder läuft?",
                T(r), falsch, D, lesen=[T_EINS, T_UNGLEICH],
                info=f"Alle Kinder sind 1 = 10/10. {txt}. 9/10 fahren mit Rad oder Bus, das ist nicht der Rest. "
                     f"4/7 entsteht, wenn man bei 1/2 + 2/5 die Nenner addiert ({T(f_falsch_summe)}) und dann 1 − {T(f_falsch_summe)} rechnet."))
    # D8 Zahlenrätsel
    a1txt, a1, *_ = plus((1, 2), (1, 10))
    assert a1 == Fraction(3, 5) and a1 - Fraction(1, 10) == Fraction(1, 2)
    b1txt, b1, *_ = minus((11, 12), (1, 3))
    assert b1 == Fraction(7, 12) and Fraction(11, 12) - b1 == Fraction(1, 3)
    t.append(luecke("Zahlenrätsel: Welcher Bruch fehlt? Schreibe ihn vollständig gekürzt.",
                    f"a) {LW(a1)} {M} 1/10 = 1/2\nb) 11/12 {M} {LW(b1)} = 1/3", D, wortbank=False, lesen=T_PROBE,
                    tipp="Bei a) machst du das Minus mit Plus rückgängig. Bei b) suchst du den Unterschied zwischen 11/12 und 1/3.",
                    info=f"a) Minus wird durch Plus rückgängig gemacht: {a1txt}. Probe: {minus((3, 5), (1, 10))[0]}. "
                         f"b) Der fehlende Bruch ist der Unterschied: {b1txt}. Probe: {minus((11, 12), (7, 12))[0]}."))
    # D9 Ordnen nach dem Ergebnis
    roh = [((9, 10), (7, 10)), ((7, 12), (1, 4)), ((11, 14), (2, 7)), ((1, 1), (1, 4))]
    erg = [(f"{term(a)} {M} {fr(*b)}", minus(a, b)) for a, b in roh]
    werte = [x[1][1] for x in erg]
    assert werte == sorted(werte) and len(set(werte)) == len(werte)
    t.append(reihenfolge("Rechne jede Aufgabe aus. Ordne die Aufgaben nach ihrem Ergebnis. Das kleinste Ergebnis kommt zuerst.",
                         [x[0] for x in erg], D, lesen=[T_GLEICH, T_UNGLEICH, T_EINS],
                         info="; ".join(x[1][0] for x in erg) + ". Mit dem Nenner 60 verglichen: 1/5 = 12/60, 1/3 = 20/60, 1/2 = 30/60, 3/4 = 45/60."))
    assert [T(w) for w in werte] == ["1/5", "1/3", "1/2", "3/4"] and [Fraction(x, 60) for x in (12, 20, 30, 45)] == werte
    return t


# ---------------------------------------------------------------- Block E: Klassenarbeits-Mix

def bl_e():
    t = []
    # E1 gleichnamig, kürzen
    items = [((9, 14), (2, 14)), ((13, 15), (1, 15))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, *_ = minus(a, b)
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Berechne. Kürze vollständig.", "\n".join(zeilen), E, wortbank=False, lesen=T_GLEICH,
                    info="; ".join(infos) + "."))
    # E2 ungleichnamig
    items = [((4, 5), (3, 10)), ((7, 9), (1, 6)), ((5, 8), (1, 12))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, *_ = minus(a, b)
        zeilen.append(f"{abc(i)} {fr(*a)} {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Berechne. Kürze vollständig.", "\n".join(zeilen), E, wortbank=False, lesen=T_UNGLEICH,
                    tipp="Hauptnenner: a) 10, b) 18, c) 24.",
                    info="; ".join(infos) + "."))
    # E3 von 1
    items = [(5, 16), (7, 20)]
    zeilen, infos = [], []
    for i, b in enumerate(items):
        txt, r, *_ = minus((1, 1), b)
        zeilen.append(f"{abc(i)} 1 {M} {fr(*b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Wie viel fehlt zu einem Ganzen? Berechne. Kürze vollständig.", "\n".join(zeilen), E, wortbank=False, lesen=T_EINS,
                    info="; ".join(infos) + "."))
    # E4 mehrere richtige: Rechnungen prüfen
    aussagen = [(((4, 5), (1, 10)), "7/10"), (((3, 8), (1, 4)), "1/8"), (((5, 9), (1, 3)), "4/6"),
                (((1, 1), (4, 11)), "7/11"), (((11, 12), (1, 6)), "10/6")]
    richtig, falsch, infos = [], [], []
    for (a, b), beh in aussagen:
        txt, r, *_ = minus(a, b)
        s = f"{term(a)} {M} {fr(*b)} = {beh}"
        (richtig if wert(beh) == r else falsch).append(s)
        infos.append(txt)
    assert len(richtig) == 3 and len(falsch) == 2
    t.append(mc("Welche Rechnungen sind richtig? Mehrere sind richtig.", richtig, falsch, E, lesen=T_PROBE,
                tipp="Rechne selbst nach oder mache die Probe mit Plus.",
                info="; ".join(infos) + ". Bei 4/6 und 10/6 wurden die Nenner subtrahiert."))
    # E5 Sachaufgabe Zeit
    txt, r, *_ = minus((3, 4), (3, 5))
    minuten = r * 60
    assert r == Fraction(3, 20) and minuten == 9 and Fraction(3, 5) * 60 == 36
    t.append(kurz_zahl("Max übt 3/5 Stunde Klavier. Lea übt 3/4 Stunde Geige. Wie viele Minuten übt Lea länger als Max?",
                       int(minuten), E, einheit="min", lesen=T_UNGLEICH,
                       info=f"Weg 1: 3/4 h = 45 min und 3/5 h = 36 min. 45 min − 36 min = 9 min. Weg 2: {txt} h. 60 : 20 · 3 = 9 min."))
    # E6 Sachaufgabe Rest
    txt, r, *_ = kette([(1, 1), (2, 5), (1, 4)], [M, M])
    assert r == Fraction(7, 20)
    t.append(luecke("Auf einem Schulhof sind 2/5 der Fläche Spielfeld. 1/4 der Fläche ist Wiese. Der Rest sind Wege. "
                    "Welcher Anteil der Fläche sind Wege? Kürze vollständig.",
                    f"Wege sind {LW(r)} der Fläche.", E, wortbank=False, lesen=[T_EINS, T_UNGLEICH],
                    tipp="Die ganze Fläche ist 1. Der Hauptnenner ist 20.",
                    info=f"Die ganze Fläche ist 1 = 20/20. {txt}."))
    # E7 drei Brüche
    items = [([(9, 10), (1, 4), (1, 5)], [M, M]), ([(3, 2), (1, 4), (1, 8)], [M, "+"])]
    zeilen, infos = [], []
    for i, (terme, ops) in enumerate(items):
        txt, r, *_ = kette(terme, ops)
        links = fr(*terme[0]) + "".join(f" {o} {fr(*x)}" for o, x in zip(ops, terme[1:]))
        zeilen.append(f"{abc(i)} {links} = {LW(r)}")
        infos.append(txt)
    assert [T(kette(a, b)[1]) for a, b in items] == ["9/20", "1 3/8"]
    t.append(luecke("Berechne von links nach rechts. " + FORM_AUTO, "\n".join(zeilen), E, wortbank=False, lesen=T_UNGLEICH,
                    info="; ".join(infos) + "."))
    # E8 frei: Rechenweg erklären
    txt, r, h, es, zs = minus((5, 6), (3, 10))
    assert h == 30 and es == [25, 9] and zs == 16 and r == Fraction(8, 15)
    t.append(frei("Berechne 5/6 − 3/10. Schreibe alle Schritte auf und erkläre sie in kurzen Sätzen.",
                  f"Die Nenner sind verschieden. Der Hauptnenner von 6 und 10 ist 30. 5/6 wird mit 5 erweitert: 25/30. "
                  f"3/10 wird mit 3 erweitert: 9/30. Dann Zähler minus Zähler und kürzen: {txt}.",
                  ["Hauptnenner 30 gefunden.", "Richtig erweitert: 25/30 und 9/30.", "Ergebnis 16/30, vollständig gekürzt 8/15."], 3, E, lesen=T_UNGLEICH))
    # E9 tf: Probe (wahr)
    txt, r, *_ = minus((4, 9), (1, 6))
    ptxt, pr, *_ = plus((5, 18), (1, 6))
    assert r == Fraction(5, 18) and pr == Fraction(4, 9)
    t.append(tf("Ben rechnet 4/9 − 1/6 = 5/18. Die Probe 5/18 + 1/6 ergibt 4/9. Bens Ergebnis stimmt also.", True, E, lesen=T_PROBE,
                info=f"Probe: {ptxt}. Es kommt die erste Zahl heraus. Bens Rechnung: {txt}."))
    return t


def aufgaben():
    return bl_a() + bl_b() + bl_c() + bl_d() + bl_e()


def build():
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), aufgaben(), hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: T_GLEICH, B: T_UNGLEICH, C: [T_EINS, T_PROBE], D: [T_UNGLEICH, T_EINS], E: [T_GLEICH, T_UNGLEICH, T_EINS, T_PROBE]})
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
