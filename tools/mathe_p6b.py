"""Mathe Teil 6b: Gemischte Zahlen subtrahieren (Mathearbeit 15.12.2026).

Ganze minus Ganze und Bruchteil minus Bruchteil (gleich- und ungleichnamig), ein Ganzes umwandeln, wenn der Bruchteil nicht reicht
(5 1/4 − 2 3/4 = 4 5/4 − 2 3/4), natürliche Zahl minus gemischte Zahl (4 − 1 3/8), zweiter Weg über unechte Brüche, Plus und Minus gemischt,
Sachaufgaben (Restlänge, Restzeit), Zahlenrätsel und fehlende Zahlen. Bei Subtraktionen nie negative Ergebnisse.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.
Eigene Helfer (nicht in mathe_lib): LU (Lücken für eine gemischte Zahl mit unechtem Bruchteil wie 3 4/3, Nenner fest)
und svg_kreisreihen (Reihen aus Kreisen mit gemischter Zahl links, zeigt das Umwandeln eines Ganzen).
"""
from mathe_lib import *                                  # noqa: F401,F403
from mathe_lib import _svg, _label, _bruch_svg, _sektor   # noqa: F401

ID = "mathe-6b-gemischte-zahlen-subtrahieren"
TITEL = "Mathe Teil 6b: Gemischte Zahlen subtrahieren"
BESCHREIBUNG = ("Gemischte Zahlen subtrahieren: Ganze und Bruchteile getrennt, ein Ganzes umwandeln, wenn der Bruchteil nicht reicht, "
                "und von natürlichen Zahlen subtrahieren. Dazu der Weg über unechte Brüche, Sachaufgaben und Zahlenrätsel.")
HINWEIS = ("Gemischte Zahlen tippst du in drei Felder: Ganze, Zähler, Nenner. Brüche tippst du in zwei Felder. "
           "Kürze den Bruchteil immer vollständig. Alle Aufgaben und Namen sind selbst ausgedacht. "
           "Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_GEM = "Gemischte Zahlen subtrahieren"
T_UMW = "Wenn der Bruchteil nicht reicht: ein Ganzes umwandeln"
T_NAT = "Von einer natürlichen Zahl subtrahieren"
T_SACH = "Sachaufgaben und Zahlenrätsel"
T_FEHLER = "Typische Fehler und die Probe"     # zusätzlicher Abschnitt am Ende (erlaubt laut Briefing)

A = "A – Ganze und Bruchteile subtrahieren"
B = "B – Ein Ganzes umwandeln"
C = "C – Von einer natürlichen Zahl subtrahieren"
D = "D – Sachaufgaben und Zahlenrätsel"
E = "E – Klassenarbeits-Mix"

M = "−"   # Minuszeichen im Text
FORM_GEM = "Schreibe das Ergebnis als gemischte Zahl. Kürze den Bruchteil vollständig."
FORM_FEHLT = "Schreibe die fehlende Zahl als gemischte Zahl. Kürze den Bruchteil vollständig."


# ---------------------------------------------------------------- Rechenhelfer (alles über Fraction geprüft)
# Zahlen werden als int (natürliche Zahl) oder (Ganze, Zähler, Nenner) wie geschrieben übergeben; (0, z, n) ist ein Bruch.

def gz(g, z, n):
    """Text wie geschrieben; z darf nach dem Umwandeln größer als n sein (4 5/4). g = 0: nur der Bruch, z = 0: nur die Ganzen."""
    if z == 0:
        return str(g)
    if g == 0:
        return f"{z}/{n}"
    return f"{g} {z}/{n}"


def tx(a):
    return str(a) if isinstance(a, int) else gz(*a)


def wg(a):
    if isinstance(a, int):
        return Fraction(a)
    g, z, n = a
    return g + Fraction(z, n)


def tup(f):
    """Fraction -> int oder (g, z, n) vollständig gekürzt."""
    g, z, n = gemischt(f)
    return g if z == 0 else (g, z, n)


def _teile(a):
    return (a, 0, 1) if isinstance(a, int) else a


def minus_weg(a, b):
    """Rechenweg wie im Heft: Bruchteile gleichnamig machen, falls nötig ein Ganzes umwandeln, Ganze minus Ganze und Bruchteil minus Bruchteil,
    zum Schluss den Bruchteil kürzen. Rückgabe: (Text, Ergebnis, Werte-dict)."""
    ga, za, na = _teile(a)
    gb, zb, nb = _teile(b)
    assert zb > 0, "hinten steht immer eine gemischte Zahl oder ein Bruch"
    h = hauptnenner(na, nb) if za else nb
    ea, eb = za * (h // na), zb * (h // nb)
    s = [f"{tx(a)} {M} {tx(b)}"]
    if za and (na != h or nb != h):
        s.append(f"{gz(ga, ea, h)} {M} {gz(gb, eb, h)}")
    w = dict(h=h, ea=ea, eb=eb, umgewandelt=ea < eb)
    if ea < eb:
        ga, ea = ga - 1, ea + h
        assert ga >= 0
        s.append(f"{gz(ga, ea, h)} {M} {gz(gb, eb, h)}")
    w.update(ga1=ga, ea1=ea)
    gd, zd = ga - gb, ea - eb
    assert gd >= 0 and zd >= 0 and (gd, zd) != (0, 0), (a, b)
    s.append(gz(gd, zd, h))
    r = wg(a) - wg(b)
    assert r > 0 and r == gd + Fraction(zd, h)
    if zd and ggt(zd, h) > 1:
        s.append(T(r))
    w.update(gd=gd, zd=zd)
    return " = ".join(s), r, w


def plus_weg(a, b):
    """Ganze plus Ganze, Bruchteil plus Bruchteil (gleichnamig gemacht), Übertrag, kürzen."""
    ga, za, na = _teile(a)
    gb, zb, nb = _teile(b)
    h = hauptnenner(na, nb)
    ea, eb = za * (h // na), zb * (h // nb)
    s = [f"{tx(a)} + {tx(b)}"]
    if (za and na != h) or (zb and nb != h):
        s.append(f"{gz(ga, ea, h)} + {gz(gb, eb, h)}")
    g, z = ga + gb, ea + eb
    s.append(gz(g, z, h))
    if z >= h:
        g, z = g + 1, z - h
        s.append(gz(g, z, h))
    r = wg(a) + wg(b)
    assert r == g + Fraction(z, h)
    if z and ggt(z, h) > 1:
        s.append(T(r))
    return " = ".join(s), r


def nachher(z, n):
    """Nach einem unechten Bruch z/n: vollständig gekürzt, dann als gemischte Zahl."""
    f = Fraction(z, n)
    out = []
    if ggt(z, n) > 1:
        out.append(str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}")
    if f > 1 and f.denominator != 1:
        out.append(T(f))
    return out


def unecht_weg(a, b, op=M):
    """Zweiter Weg: beide Zahlen als unechte Brüche (gleicher Nenner), rechnen, zurück umwandeln."""
    na, nb = _teile(a)[2], _teile(b)[2]
    h = hauptnenner(na, nb)
    ua, ub = wg(a) * h, wg(b) * h
    assert ua.denominator == 1 and ub.denominator == 1
    ua, ub = int(ua), int(ub)
    ud = ua - ub if op == M else ua + ub
    r = wg(a) - wg(b) if op == M else wg(a) + wg(b)
    assert ud > 0 and Fraction(ud, h) == r
    s = [f"{tx(a)} {op} {tx(b)}", f"{ua}/{h} {op} {ub}/{h}", f"{ud}/{h}"] + nachher(ud, h)
    return " = ".join(s), r, (ua, ub, ud, h)


def LU(g, z, n):
    """Lücken für eine gemischte Zahl mit fest vorgegebenem Nenner, auch mit unechtem Bruchteil (nach dem Umwandeln): {{3}} {{4}}/3."""
    assert isinstance(g, int) and isinstance(z, int) and g >= 0 and z > 0
    return f"{L(g)} {L(z)}/{n}"


def abc(i):
    return "abcd"[i] + ")"


# ---------------------------------------------------------------- Zeichnung (eigener Helfer)

def svg_kreisreihen(reihen, r=34):
    """Reihen aus Kreisen. reihen: [(beschriftung, [(n, k), ...])], beschriftung = (vorzeichen, Ganze, Zähler, Nenner),
    links als gemischte Zahl mit gestapeltem Bruch. Kreis (n, k): in n gleiche Stücke geteilt, k gefärbt; (1, 1) ist ein ganzer gefärbter Kreis."""
    abst = 2 * r + 16
    lw = 170
    zh = 2 * r + 34
    W = lw + max(len(k) for _, k in reihen) * abst + 10
    g = []
    for i, ((vz, gg, zz, nn), kreise) in enumerate(reihen):
        cy = 22 + r + i * zh
        x = 18
        if vz:
            g.append(_label(x + 12, cy + 10, vz, size=30, weight="bold"))
        x += 36
        g.append(_label(x + 14, cy + 11, str(gg), size=32, weight="bold"))
        x += 34
        g.append(_bruch_svg(x + 20, cy, zz, nn, size=24))
        for j, (n, k) in enumerate(kreise):
            assert 1 <= n <= 24 and 0 <= k <= n
            cx = lw + r + j * abst
            if n == 1:
                g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLAU if k else "#ffffff"}" stroke="#222" stroke-width="2"/>')
            else:
                for q in range(n):
                    g.append(_sektor(cx, cy, r, 360 * q / n, 360 * (q + 1) / n, BLAU if q < k else "#ffffff"))
    return _svg(W, 14 + len(reihen) * zh, ''.join(g))


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    ex1, r1, _ = minus_weg((5, 7, 8), (2, 3, 8))
    assert ex1 == "5 7/8 − 2 3/8 = 3 4/8 = 3 1/2"
    ex2, r2, _ = minus_weg((4, 5, 6), (1, 1, 4))
    assert ex2 == "4 5/6 − 1 1/4 = 4 10/12 − 1 3/12 = 3 7/12"
    ex3, *_ = minus_weg((3, 4, 5), (0, 2, 5))
    assert ex3 == "3 4/5 − 2/5 = 3 2/5"
    ex4, *_ = minus_weg((6, 2, 3), (1, 2, 3))
    assert ex4 == "6 2/3 − 1 2/3 = 5"
    um, rum, wum = minus_weg((5, 1, 4), (2, 3, 4))
    assert um == "5 1/4 − 2 3/4 = 4 5/4 − 2 3/4 = 2 2/4 = 2 1/2" and wum["umgewandelt"]
    assert 5 + Fraction(1, 4) == 4 + Fraction(4, 4) + Fraction(1, 4) == 4 + Fraction(5, 4)
    um2, *_ = minus_weg((6, 1, 3), (2, 3, 4))
    assert um2 == "6 1/3 − 2 3/4 = 6 4/12 − 2 9/12 = 5 16/12 − 2 9/12 = 3 7/12"
    un1, run1, _ = unecht_weg((5, 1, 4), (2, 3, 4))
    assert un1 == "5 1/4 − 2 3/4 = 21/4 − 11/4 = 10/4 = 5/2 = 2 1/2" and run1 == rum
    na1, rna1, _ = minus_weg(4, (1, 3, 8))
    assert na1 == "4 − 1 3/8 = 3 8/8 − 1 3/8 = 2 5/8"
    na2, *_ = minus_weg(3, (0, 2, 5))
    assert na2 == "3 − 2/5 = 2 5/5 − 2/5 = 2 3/5"
    nu1, rnu1, _ = unecht_weg(4, (1, 3, 8))
    assert nu1 == "4 − 1 3/8 = 32/8 − 11/8 = 21/8 = 2 5/8" and rnu1 == rna1
    assert 4 - 1 + Fraction(3, 8) != rna1      # typischer Fehler 3 3/8
    sa1, rsa1, _ = minus_weg((5, 1, 3), (2, 1, 2))
    assert sa1 == "5 1/3 − 2 1/2 = 5 2/6 − 2 3/6 = 4 8/6 − 2 3/6 = 2 5/6"
    sa2, rsa2, _ = minus_weg((1, 1, 2), (0, 3, 4))
    assert sa2 == "1 1/2 − 3/4 = 1 2/4 − 3/4 = 6/4 − 3/4 = 3/4" and rsa2 * 60 == 45
    rz1, rrz1 = plus_weg((2, 1, 5), (1, 2, 5))
    assert rz1 == "2 1/5 + 1 2/5 = 3 3/5" and rrz1 - Fraction(7, 5) == Fraction(11, 5)
    rz2, rrz2, _ = minus_weg((4, 1, 2), (1, 3, 4))
    assert rz2 == "4 1/2 − 1 3/4 = 4 2/4 − 1 3/4 = 3 6/4 − 1 3/4 = 2 3/4"
    assert Fraction(9, 2) - rrz2 == Fraction(7, 4)
    pr1, rpr1 = plus_weg((2, 1, 2), (2, 3, 4))
    assert pr1 == "2 1/2 + 2 3/4 = 2 2/4 + 2 3/4 = 4 5/4 = 5 1/4" and rpr1 == Fraction(21, 4)
    assert 3 + Fraction(2, 4) != rum and 5 + Fraction(5, 4) != Fraction(21, 4)   # Fehlerbeispiele sind wirklich falsch

    return [
        lb(T_GEM,
           "Eine **gemischte Zahl** besteht aus Ganzen und einem Bruchteil. 2 3/4 liest man „zwei drei Viertel“ und meint 2 + 3/4.\n\n"
           "Beim Subtrahieren rechnest du getrennt:\n"
           "- **Ganze minus Ganze**\n"
           "- **Bruchteil minus Bruchteil**\n\n"
           f"Beispiel: {ex1}. Die Ganzen: 5 − 2 = 3. Die Bruchteile: 7/8 − 3/8 = 4/8. "
           "Am Ende **kürzt** du den Bruchteil vollständig. Die Ganzen bleiben dabei, wie sie sind.\n\n"
           f"Haben die Bruchteile **verschiedene Nenner**, machst du sie zuerst gleichnamig. Das zeigt das Bild: {ex2}.\n\n"
           f"Steht hinten nur ein Bruch, ziehst du ihn vom Bruchteil ab. Die Ganzen bleiben: {ex3}.\n\n"
           f"Wird der Bruchteil genau 0, bleibt eine natürliche Zahl: {ex4}.",
           merke="Ganze minus Ganze, Bruchteil minus Bruchteil, dann den Bruchteil vollständig kürzen.",
           bild=svg_rechnung([[(4, 5, 6), M, (1, 1, 4), "=", (4, 10, 12), M, (1, 3, 12), "=", (3, 7, 12)]], breite=720),
           bildAlt="Rechnung: 4 5/6 − 1 1/4 = 4 10/12 − 1 3/12 = 3 7/12."),
        lb(T_UMW,
           "Bei 5 1/4 − 2 3/4 gibt es ein Problem. Von 1 Viertel kannst du keine 3 Viertel wegnehmen. Der Bruchteil vorne ist zu klein.\n\n"
           "Die Lösung: Du nimmst **ein Ganzes** und **wandelst es in Bruchteile um**. Ein Ganzes sind 4 Viertel (1 = 4/4). "
           "Aus 5 Ganzen werden 4 Ganze. Aus 1/4 werden 4/4 + 1/4 = 5/4. Also 5 1/4 = 4 5/4. Der Wert bleibt gleich. Das zeigt das Bild.\n\n"
           f"Jetzt geht es: {um}.\n\n"
           f"Bei verschiedenen Nennern machst du zuerst gleichnamig. Dann prüfst du, ob der Bruchteil reicht: {um2}.\n\n"
           "**Zweiter Weg: über unechte Brüche.** Wandle beide Zahlen in unechte Brüche um. Rechne. Wandle das Ergebnis zurück: "
           f"{un1}. Dieser Weg ist immer erlaubt. Bei vielen Ganzen werden die Zahlen aber groß.",
           merke="Reicht der Bruchteil nicht, wandle ein Ganzes in Bruchteile um: 5 1/4 = 4 5/4.",
           bild=svg_kreisreihen([(("", 5, 1, 4), [(1, 1)] * 5 + [(4, 1)]),
                                 (("=", 4, 5, 4), [(1, 1)] * 4 + [(4, 4), (4, 1)])]),
           bildAlt="Oben: 5 ganze gefärbte Kreise und ein Kreis, von dem ein Viertel gefärbt ist. Das ist 5 1/4. "
                   "Unten: 4 ganze Kreise, ein Kreis in 4 gefärbte Viertel geteilt und noch ein Viertel. Das ist 4 5/4. Beide Reihen zeigen gleich viel."),
        lb(T_NAT,
           "Bei 4 − 1 3/8 hat die 4 keinen Bruchteil. Du kannst also keine 3/8 abziehen. "
           "Auch hier **wandelst du ein Ganzes um**. Du nimmst den Nenner der gemischten Zahl: 1 = 8/8. Also 4 = 3 8/8.\n\n"
           f"Dann rechnest du wie gewohnt: {na1}.\n\n"
           f"Mit einem Bruch hinten geht es genauso: {na2}.\n\n"
           f"Auch hier gibt es den **zweiten Weg** über unechte Brüche: {nu1}.\n\n"
           "**Achtung, typischer Fehler:** 4 − 1 3/8 = 3 3/8 ist falsch. Hier wurden die 3/8 nicht abgezogen, sondern einfach hingeschrieben.",
           merke="Von einer natürlichen Zahl: ein Ganzes in Bruchteile umwandeln (4 = 3 8/8), dann rechnen.",
           bild=svg_rechnung([[4, M, (1, 3, 8), "=", (3, 8, 8), M, (1, 3, 8), "=", (2, 5, 8)]]),
           bildAlt="Rechnung: 4 − 1 3/8 = 3 8/8 − 1 3/8 = 2 5/8."),
        lb(T_SACH,
           "In Sachaufgaben geht es oft um einen **Rest**: Was bleibt übrig? Dann rechnest du minus. Schreibe die Einheit dazu.\n\n"
           f"Restlänge: Ein Seil ist 5 1/3 m lang. Lea schneidet 2 1/2 m ab. Rest: {sa1}. Es bleiben 2 5/6 m.\n\n"
           f"Restzeit: Das Training dauert 1 1/2 Stunden. 3/4 Stunde ist schon vorbei. Es bleiben {sa2} Stunde. Das sind 45 Minuten.\n\n"
           "**Zahlenrätsel** löst du rückwärts. Minus wird durch Plus rückgängig gemacht. Plus wird durch Minus rückgängig gemacht.\n\n"
           f"Beispiel: ? − 1 2/5 = 2 1/5. Rechne {rz1}. Also ist ? = 3 3/5.\n\n"
           f"Fehlt die Zahl hinter dem Minus, rechnest du: erste Zahl minus Ergebnis. Beispiel: 4 1/2 − ? = 1 3/4. Rechne {rz2}. Also ist ? = 2 3/4.\n\n"
           "Bei **Plus und Minus gemischt** rechnest du von links nach rechts.",
           merke="Rätsel rückwärts lösen: Minus wird durch Plus rückgängig gemacht und Plus durch Minus."),
        lb(T_FEHLER,
           "**Typische Fehler:**\n"
           "- Bruchteile vertauscht: 5 1/4 − 2 3/4 = 3 2/4. Falsch! Hier wurde 3/4 − 1/4 gerechnet. Richtig ist 2 1/2.\n"
           "- Ein Ganzes umgewandelt, aber bei den Ganzen nicht 1 weggenommen: 5 1/4 = 5 5/4. Falsch! Richtig ist 4 5/4.\n"
           "- Bruchteil einfach übernommen: 4 − 1 3/8 = 3 3/8. Falsch! Richtig ist 2 5/8.\n"
           "- Falsche Bruchteile beim Umwandeln: Bei Vierteln ist 1 = 4/4. Bei Fünfteln ist 1 = 5/5.\n"
           "- Am Ende nicht gekürzt: 2 2/4 stehen gelassen. Richtig ist 2 1/2.\n\n"
           "**Die Probe:** Rechne Ergebnis plus die abgezogene Zahl. Es muss die erste Zahl herauskommen.\n\n"
           f"Beispiel: 5 1/4 − 2 3/4 = 2 1/2. Probe: {pr1}. Das ist die erste Zahl. Die Rechnung stimmt.",
           merke="Probe: Ergebnis plus abgezogene Zahl muss die erste Zahl ergeben."),
    ]


# ---------------------------------------------------------------- Block A: Ganze und Bruchteile

def bl_a():
    t = []
    # A1 gleichnamig, ohne Umwandeln
    items = [((4, 5, 7), (1, 2, 7)), ((6, 8, 9), (2, 4, 9)), ((7, 9, 11), (3, 5, 11))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, w = minus_weg(a, b)
        assert not w["umgewandelt"]
        zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne: Ganze minus Ganze, Bruchteil minus Bruchteil. " + FORM_GEM, "\n".join(zeilen), A, wortbank=False,
                    info="; ".join(infos) + ". Hier musst du nicht kürzen."))
    # A2 in Schritten
    a, b = (6, 13, 16), (2, 5, 16)
    txt, r, w = minus_weg(a, b)
    assert w["gd"] == 4 and w["zd"] == 8 and r == 4 + Fraction(1, 2)
    t.append(luecke(f"Rechne {tx(a)} {M} {tx(b)} in Schritten.",
                    f"Ganze: 6 {M} 2 = {L(w['gd'])}\nBruchteile: 13/16 {M} 5/16 = {L(w['zd'])}/16\nErgebnis, Bruchteil vollständig gekürzt: {LW(r)}", A, wortbank=False,
                    info=f"{txt}. 8/16 kürzt man durch 8 zu 1/2. Die 4 Ganzen bleiben."))
    # A3 mc mit typischen Fehlern
    a, b = (8, 7, 12), (5, 1, 12)
    txt, r, _ = minus_weg(a, b)
    assert r == 3 + Fraction(1, 2)
    f_add = T(wg(a) + wg(b))                   # addiert statt subtrahiert
    f_nenner = GT(3, 6, 24)                    # Nenner addiert: 12 + 12 = 24
    f_ganze = T(r + 1)                         # Ganze falsch
    falsch = [f_add, f_nenner, f_ganze]
    mc_falsch_pruefen(r, falsch)
    assert falsch == ["13 2/3", "3 6/24", "4 1/2"]
    t.append(mc(f"Was ist {tx(a)} {M} {tx(b)}?", T(r), falsch, A,
                info=f"{txt}. 13 2/3 ist die Summe, nicht der Unterschied. Bei 3 6/24 wurden die Nenner addiert. Der Nenner bleibt aber 12. "
                     "Bei 4 1/2 sind die Ganzen falsch: 8 − 5 = 3."))
    # A4 gemischte Zahl minus Bruch
    items = [((6, 7, 9), (0, 4, 9)), ((5, 7, 10), (0, 1, 10)), ((4, 3, 8), (0, 3, 8))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, _ = minus_weg(a, b)
        zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    assert T(minus_weg(*items[2])[1]) == "4"
    t.append(luecke("Rechne. Die Ganzen bleiben, nur der Bruchteil wird kleiner. " + FORM_GEM + " Bleibt kein Bruchteil übrig, schreibe nur die Zahl.",
                    "\n".join(zeilen), A, wortbank=False,
                    info="; ".join(infos) + ". Bei c) wird der Bruchteil 0. Dann bleibt die natürliche Zahl 4."))
    # A5 ungleichnamige Bruchteile, Hauptnenner vorgegeben
    items = [((5, 3, 4), (2, 1, 3)), ((6, 5, 6), (1, 4, 9))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, w = minus_weg(a, b)
        h = w["h"]
        assert not w["umgewandelt"]
        zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {a[0]} {L(w['ea'])}/{h} {M} {b[0]} {L(w['eb'])}/{h} = {LW(r)}")
        infos.append(txt)
    assert [minus_weg(a, b)[2]["h"] for a, b in items] == [12, 18]
    t.append(luecke("Mache die Bruchteile gleichnamig. Der Hauptnenner steht schon da. Rechne dann. " + FORM_GEM, "\n".join(zeilen), A, wortbank=False,
                    info="; ".join(infos) + "."))
    # A6 tf wahr
    txt, r, _ = minus_weg((6, 7, 10), (2, 3, 10))
    assert T(r) == "4 2/5"
    t.append(tf("Diese Rechnung ist richtig: 6 7/10 − 2 3/10 = 4 2/5.", True, A,
                info=f"{txt}. 4/10 kürzt man durch 2 zu 2/5. Die 4 Ganzen bleiben."))
    # A7 zuordnen
    roh = [((3, 7, 8), (1, 3, 8)), ((6, 7, 8), (2, 1, 2)), ((4, 5, 6), (1, 1, 2)), ((5, 7, 12), (3, 1, 4))]
    paare, infos = [], []
    for a, b in roh:
        txt, r, w = minus_weg(a, b)
        assert not w["umgewandelt"]
        paare.append((f"{tx(a)} {M} {tx(b)}", T(r)))
        infos.append(txt)
    werte = [wert(b) for _, b in paare]
    assert len(set(werte)) == len(werte)
    extra = ["3 1/2"]
    assert all(wert(x) not in werte for x in extra)
    t.append(zuordnen("Rechne. Kürze den Bruchteil vollständig. Ordne jeder Aufgabe ihr Ergebnis zu.", paare, A, extra=extra,
                      tipp="Mache bei verschiedenen Nennern zuerst die Bruchteile gleichnamig.",
                      info="; ".join(infos) + ". 3 1/2 passt zu keiner Aufgabe."))
    # A8 Reihenfolge der Schritte
    a, b = (6, 5, 8), (2, 1, 6)
    txt, r, w = minus_weg(a, b)
    h = w["h"]
    assert h == 24 and not w["umgewandelt"] and ist_voll(w["zd"], h)
    t.append(reihenfolge(f"Bringe die Rechenschritte für {tx(a)} {M} {tx(b)} in die richtige Reihenfolge.",
                         [f"Hauptnenner der Bruchteile suchen: {h}",
                          f"Bruchteile erweitern: {gz(a[0], w['ea'], h)} {M} {gz(b[0], w['eb'], h)}",
                          f"Ganze minus Ganze und Bruchteil minus Bruchteil: {gz(w['gd'], w['zd'], h)}",
                          f"Prüfen, ob man kürzen kann: {w['zd']}/{h} ist schon vollständig gekürzt"], A,
                         info=f"Erst die Bruchteile gleichnamig machen, dann rechnen, zum Schluss kürzen: {txt}."))
    # A9 ungleichnamig, am Ende kürzen
    items = [((7, 11, 12), (2, 1, 4)), ((9, 7, 10), (4, 1, 5))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, w = minus_weg(a, b)
        assert not w["umgewandelt"] and ggt(w["zd"], w["h"]) > 1
        zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. " + FORM_GEM, "\n".join(zeilen), A, wortbank=False,
                    tipp="Mache die Bruchteile gleichnamig. Am Ende kannst du bei beiden Aufgaben kürzen.",
                    info="; ".join(infos) + "."))
    return t


# ---------------------------------------------------------------- Block B: ein Ganzes umwandeln

def bl_b():
    t = []
    # B1 Wann reicht der Bruchteil? (mehrere richtige)
    opts = [((4, 3, 5), (1, 1, 5)), ((6, 1, 3), (2, 2, 3)), ((5, 3, 4), (2, 1, 2)),
            ((3, 1, 6), (1, 1, 2)), ((7, 5, 8), (3, 5, 8)), ((8, 2, 5), (1, 1, 2))]
    richtig, falsch, infos = [], [], []
    for a, b in opts:
        txt, r, w = minus_weg(a, b)
        s = f"{tx(a)} {M} {tx(b)}"
        (falsch if w["umgewandelt"] else richtig).append(s)
        h = w["h"]
        infos.append(f"{gz(0, w['ea'], h)} {'<' if w['umgewandelt'] else ('=' if w['ea'] == w['eb'] else '>')} {gz(0, w['eb'], h)}")
    assert len(richtig) == 3 and len(falsch) == 3
    t.append(mc("Bei welchen Aufgaben reicht der Bruchteil der ersten Zahl aus? Dort musst du kein Ganzes umwandeln. Mehrere sind richtig.",
                richtig, falsch, B, lesen=[T_GEM, T_UMW],
                tipp="Mache die Bruchteile gleichnamig und vergleiche dann die Zähler.",
                info="Vergleiche die Bruchteile mit gleichem Nenner: " + "; ".join(infos) +
                     ". Ist der vordere Bruchteil kleiner, musst du ein Ganzes umwandeln."))
    # B2 ein Ganzes umwandeln (Wert bleibt gleich)
    items = [(4, 1, 3), (6, 2, 5), (3, 3, 8)]
    zeilen, infos = [], []
    for i, (g, z, n) in enumerate(items):
        g2, z2 = g - 1, z + n
        assert g2 + Fraction(z2, n) == g + Fraction(z, n)
        zeilen.append(f"{abc(i)} {gz(g, z, n)} = {LU(g2, z2, n)}")
        infos.append(f"{gz(g, z, n)} = {g2} + {n}/{n} + {z}/{n} = {gz(g2, z2, n)}")
    t.append(luecke("Nimm ein Ganzes weg und schreibe es als Bruchteil dazu. Der Wert bleibt gleich.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Ein Ganzes hat so viele Teile, wie der Nenner sagt: 1 = 3/3, 1 = 5/5, 1 = 8/8.",
                    info="Bei den Ganzen wird 1 weggenommen. Der Zähler wird um den Nenner größer. " + "; ".join(infos) + "."))
    # B3 umwandeln, dann rechnen (gleichnamig)
    a, b = (6, 1, 5), (3, 4, 5)
    txt, r, w = minus_weg(a, b)
    assert w["umgewandelt"] and (w["ga1"], w["ea1"]) == (5, 6)
    t.append(luecke(f"1/5 ist kleiner als 4/5. Wandle zuerst ein Ganzes um. Rechne dann. " + FORM_GEM,
                    f"{tx(a)} {M} {tx(b)} = {LU(w['ga1'], w['ea1'], 5)} {M} {tx(b)} = {LW(r)}", B, wortbank=False,
                    info=f"6 1/5 = 5 + 5/5 + 1/5 = 5 6/5. Dann: {txt}."))
    # B4 drei Aufgaben, nur Ergebnis
    items = [((7, 2, 9), (4, 5, 9)), ((5, 1, 6), (1, 5, 6)), ((8, 3, 10), (2, 7, 10))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, w = minus_weg(a, b)
        assert w["umgewandelt"] and ggt(w["zd"], w["h"]) > 1
        zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. " + FORM_GEM, "\n".join(zeilen), B, wortbank=False,
                    tipp="Ist der Bruchteil vorne zu klein? Dann wandle ein Ganzes um.",
                    info="; ".join(infos) + "."))
    # B5 Fehler finden
    a, b = (7, 2, 5), (3, 4, 5)
    txt, r, _ = minus_weg(a, b)
    falsch_ben = 4 + Fraction(4 - 2, 5)
    assert falsch_ben != r and r == 3 + Fraction(3, 5)
    t.append(mc("Ben rechnet: 7 2/5 − 3 4/5 = 4 2/5. Was hat er falsch gemacht?",
                "Er hat 4/5 − 2/5 gerechnet, statt ein Ganzes umzuwandeln.",
                ["Er hat die Ganzen falsch subtrahiert. 7 − 3 ist nicht 4.", "Er hätte bei den Bruchteilen die Nenner subtrahieren müssen.",
                 "Er hat nichts falsch gemacht. 4 2/5 ist richtig."], B,
                lesen=[T_UMW, T_FEHLER],
                info=f"2/5 ist kleiner als 4/5. Ben hat die Bruchteile einfach vertauscht. Richtig: {txt}. Probe: {plus_weg((3, 3, 5), b)[0]}."))
    # B6 ungleichnamig und umwandeln, Hauptnenner vorgegeben
    a, b = (5, 1, 6), (2, 3, 4)
    txt, r, w = minus_weg(a, b)
    h = w["h"]
    assert h == 12 and w["umgewandelt"] and (w["ea"], w["eb"], w["ga1"], w["ea1"]) == (2, 9, 4, 14)
    t.append(luecke("Der Hauptnenner ist 12. Mache die Bruchteile gleichnamig. Wandle dann ein Ganzes um. Rechne. " + FORM_GEM,
                    f"{tx(a)} {M} {tx(b)} = 5 {L(w['ea'])}/12 {M} 2 {L(w['eb'])}/12 = 4 {L(w['ea1'])}/12 {M} 2 9/12 = {LW(r)}", B, wortbank=False,
                    info=f"{txt}. 2/12 ist kleiner als 9/12, darum wird aus 5 2/12 die Zahl 4 14/12."))
    # B7 Zahlenstrahl: Abstand zweier gemischter Zahlen
    pa, pb = (1, 3, 4), (4, 1, 4)
    txt, r, _ = minus_weg(pb, pa)
    assert r == 2 + Fraction(1, 2)
    t.append(luecke("Lies am Zahlenstrahl ab, wo A und B liegen. Schreibe beide als gemischte Zahl. "
                    "Berechne dann den Abstand von A bis B. Kürze den Bruchteil vollständig.",
                    f"A liegt bei {LW(wg(pa))}.\nB liegt bei {LW(wg(pb))}.\nAbstand von A bis B: {LW(r)}", B, wortbank=False,
                    bild=svg_zahlenstrahl(5, 4, [(wg(pa), "A"), (wg(pb), "B")]),
                    bildAlt="Zahlenstrahl von 0 bis 5. Jede Einheit ist in 4 gleich große Abschnitte geteilt. Zwei Punkte A und B sind markiert. Wo sie liegen, siehst du im Bild.",
                    tipp="Jeder kleine Abschnitt ist 1/4. Zähle von der Zahl links vom Punkt aus.",
                    info=f"A liegt 3 Viertel rechts von der 1, also bei 1 3/4. B liegt 1 Viertel rechts von der 4, also bei 4 1/4. Abstand: {txt}."))
    # B8 Weg über unechte Brüche
    a, b = (4, 3, 10), (1, 7, 10)
    txt, r, (ua, ub, ud, h) = unecht_weg(a, b)
    assert (ua, ub, ud, h) == (43, 17, 26, 10) and r == 2 + Fraction(3, 5)
    assert txt == "4 3/10 − 1 7/10 = 43/10 − 17/10 = 26/10 = 13/5 = 2 3/5"
    t.append(luecke("Rechne über unechte Brüche. Kürze und wandle das Ergebnis am Ende in eine gemischte Zahl um.",
                    f"{tx(a)} {M} {tx(b)} = {L(ua)}/10 {M} {L(ub)}/10 = {L(ud)}/10 = {LW(r)}", B, wortbank=False, lesen=T_UMW,
                    tipp="Ganze mal Nenner plus Zähler. Der Nenner bleibt.",
                    info=f"4 · 10 + 3 = 43 und 1 · 10 + 7 = 17. Dann: {txt}. 26/10 kürzt man durch 2 zu 13/5. Zurück: 13 : 5 = 2 Rest 3."))
    # B9 ungleichnamig und umwandeln, nur Ergebnis
    items = [((4, 1, 2), (1, 2, 3)), ((6, 1, 4), (3, 5, 6)), ((5, 2, 5), (2, 1, 2))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, w = minus_weg(a, b)
        assert w["umgewandelt"]
        zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Mache zuerst die Bruchteile gleichnamig. Rechne dann. " + FORM_GEM, "\n".join(zeilen), B, wortbank=False,
                    tipp="Vergleiche die Bruchteile nach dem Gleichnamig-Machen. Ist der vordere kleiner, wandle ein Ganzes um.",
                    info="; ".join(infos) + "."))
    # B10 frei: erklären
    a, b = (3, 1, 5), (1, 3, 5)
    txt, r, w = minus_weg(a, b)
    assert r == 1 + Fraction(3, 5)
    t.append(frei(f"Erkläre, warum du bei {tx(a)} {M} {tx(b)} ein Ganzes umwandeln musst. Rechne die Aufgabe.",
                  f"1/5 ist kleiner als 3/5. Man kann 3 Fünftel nicht von 1 Fünftel wegnehmen. "
                  f"Darum nimmt man ein Ganzes und schreibt es als 5/5 dazu: 3 1/5 = 2 6/5. Dann: {txt}.",
                  ["Grund: Der Bruchteil vorne (1/5) ist kleiner als der hinten (3/5).",
                   "Umwandeln: 3 1/5 = 2 6/5 (ein Ganzes = 5/5).",
                   "Ergebnis: 1 3/5."], 3, B))
    return t


# ---------------------------------------------------------------- Block C: von einer natürlichen Zahl

def bl_c():
    t = []
    # C1 natürliche Zahl umwandeln
    items = [(4, 8), (2, 5), (6, 12)]
    zeilen, infos = [], []
    for i, (g, n) in enumerate(items):
        assert (g - 1) + Fraction(n, n) == g
        zeilen.append(f"{abc(i)} {g} mit dem Nenner {n}: {g} = {LU(g - 1, n, n)}")
        infos.append(f"{g} = {g - 1} + 1 = {gz(g - 1, n, n)}")
    t.append(luecke("Wandle ein Ganzes in Bruchteile um. Nimm den angegebenen Nenner.", "\n".join(zeilen), C, wortbank=False,
                    info="Ein Ganzes ist n/n, also so viele Teile, wie der Nenner sagt. " + "; ".join(infos) + "."))
    # C2 natürliche Zahl minus Bruch, mit Zwischenschritt
    txt, r, w = minus_weg(5, (0, 4, 9))
    assert (w["ga1"], w["ea1"]) == (4, 9) and r == 4 + Fraction(5, 9)
    t.append(luecke("Wandle zuerst ein Ganzes um. Rechne dann. " + FORM_GEM,
                    f"5 {M} 4/9 = {LU(w['ga1'], w['ea1'], 9)} {M} 4/9 = {LW(r)}", C, wortbank=False,
                    info=f"5 = 4 9/9. Dann: {txt}."))
    # C3 natürliche Zahl minus gemischte Zahl
    items = [(3, (1, 5, 6)), (7, (4, 2, 9)), (5, (2, 3, 4))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, _ = minus_weg(a, b)
        zeilen.append(f"{abc(i)} {a} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. " + FORM_GEM, "\n".join(zeilen), C, wortbank=False,
                    tipp="Schreibe die natürliche Zahl so, dass sie einen Bruchteil mit dem richtigen Nenner hat.",
                    info="; ".join(infos) + "."))
    # C4 mc: typische Fehler als Ablenker
    a, b = 6, (2, 1, 5)
    txt, r, _ = minus_weg(a, b)
    f_uebern = GT(4, 1, 5)        # Bruchteil einfach übernommen
    f_ganze = GT(4, 4, 5)         # 6 = 6 5/5 statt 5 5/5
    f_add = GT(8, 1, 5)           # addiert
    falsch = [f_uebern, f_ganze, f_add]
    mc_falsch_pruefen(r, falsch)
    assert T(r) == "3 4/5"
    t.append(mc("Lena rechnet 6 − 2 1/5. Welches Ergebnis ist richtig?", T(r), falsch, C, lesen=[T_NAT, T_FEHLER],
                info=f"{txt}. Bei 4 1/5 wurde 1/5 nicht abgezogen, sondern hingeschrieben. "
                     "Bei 4 4/5 wurde das Ganze umgewandelt, aber bei den Ganzen nicht 1 weggenommen. 8 1/5 ist die Summe."))
    # C5 natürliche Zahl minus Bruch
    items = [(4, (0, 2, 3)), (5, (0, 7, 10)), (6, (0, 1, 9))]
    zeilen, infos = [], []
    for i, (a, b) in enumerate(items):
        txt, r, _ = minus_weg(a, b)
        zeilen.append(f"{abc(i)} {a} {M} {tx(b)} = {LW(r)}")
        infos.append(txt)
    t.append(luecke("Rechne. " + FORM_GEM, "\n".join(zeilen), C, wortbank=False,
                    info="Ein Ganzes wird umgewandelt, die anderen Ganzen bleiben. " + "; ".join(infos) + "."))
    # C6 tf falsch
    txt, r, _ = minus_weg(8, (3, 1, 2))
    assert r == 4 + Fraction(1, 2) and r != 5 + Fraction(1, 2)
    t.append(tf("Diese Rechnung ist richtig: 8 − 3 1/2 = 5 1/2.", False, C, lesen=[T_NAT, T_FEHLER],
                info=f"Richtig ist {txt}. Bei 5 1/2 wurde nur 8 − 3 gerechnet und die 1/2 einfach hingeschrieben."))
    # C7 über unechte Brüche
    a, b = 4, (2, 3, 7)
    txt, r, (ua, ub, ud, h) = unecht_weg(a, b)
    assert (ua, ub, ud, h) == (28, 17, 11, 7) and r == 1 + Fraction(4, 7)
    t.append(luecke("Rechne über unechte Brüche. Wandle das Ergebnis am Ende in eine gemischte Zahl um.",
                    f"4 {M} 2 3/7 = {L(ua)}/7 {M} {L(ub)}/7 = {L(ud)}/7 = {LW(r)}", C, wortbank=False, lesen=[T_NAT, T_UMW],
                    info=f"4 = 28/7 (4 · 7 = 28) und 2 3/7 = 17/7 (2 · 7 + 3 = 17). Dann: {txt}."))
    # C8 zuordnen
    roh = [(5, (1, 1, 2)), (3, (0, 5, 8)), (4, (2, 2, 3)), (6, (3, 3, 4))]
    paare, infos = [], []
    for a, b in roh:
        txt, r, _ = minus_weg(a, b)
        paare.append((f"{a} {M} {tx(b)}", T(r)))
        infos.append(txt)
    werte = [wert(b) for _, b in paare]
    assert len(set(werte)) == len(werte)
    extra = [GT(4, 1, 2)]     # typischer Fehler bei 5 − 1 1/2
    assert all(wert(x) not in werte for x in extra)
    t.append(zuordnen("Rechne. Ordne jeder Aufgabe ihr Ergebnis zu.", paare, C, extra=extra,
                      info="; ".join(infos) + ". 4 1/2 passt zu keiner Aufgabe. Es entsteht, wenn man bei 5 − 1 1/2 die 1/2 einfach hinschreibt."))
    # C9 Sachaufgabe: Restweg in km und m
    txt, r, _ = minus_weg(4, (1, 2, 5))
    meter = r * 1000
    assert r == 2 + Fraction(3, 5) and meter == 2600
    t.append(luecke("Ein Wanderweg ist 4 km lang. Mia ist schon 1 2/5 km gegangen. Wie weit ist es noch? "
                    "Gib den Rest als gemischte Zahl in km an. Gib ihn dann in Metern an.",
                    f"a) Es fehlen noch {LW(r)} km.\nb) Das sind {L(int(meter))} m.", C, wortbank=False, lesen=[T_NAT, T_SACH],
                    info=f"a) {txt} km. b) 2 km = 2000 m. 3/5 km = 1000 m : 5 · 3 = 600 m. Zusammen {int(meter)} m."))
    return t


# ---------------------------------------------------------------- Block D: Sachaufgaben und Zahlenrätsel

def bl_d():
    t = []
    # D1 Restlänge
    txt, r, _ = minus_weg((3, 1, 4), (1, 7, 8))
    assert r == 1 + Fraction(3, 8)
    t.append(luecke("Ein Brett ist 3 1/4 m lang. Paul sägt 1 7/8 m ab. Wie lang ist der Rest? " + FORM_GEM,
                    f"Der Rest ist {LW(r)} m lang.", D, wortbank=False,
                    tipp="Mache die Bruchteile gleichnamig. Reicht der Bruchteil vorne?",
                    info=f"{txt} m."))
    # D2 Restzeit in Minuten
    txt, r, _ = minus_weg((4, 1, 4), (1, 1, 2))
    minuten = r * 60
    assert r == 2 + Fraction(3, 4) and minuten == 165 and wg((4, 1, 4)) * 60 == 255 and wg((1, 1, 2)) * 60 == 90
    t.append(kurz_zahl("Ein Ausflug dauert 4 1/4 Stunden. 1 1/2 Stunden sind schon vorbei. Wie viele Minuten dauert der Ausflug noch?",
                       int(minuten), D, einheit="min",
                       tipp="1 Stunde hat 60 Minuten.",
                       info=f"Weg 1: 4 1/4 h = 255 min und 1 1/2 h = 90 min. 255 min − 90 min = 165 min. "
                            f"Weg 2: {txt} h. 2 h = 120 min und 3/4 h = 45 min, zusammen 165 min."))
    # D3 Zahlenrätsel: erste Zahl fehlt
    pa, ra = plus_weg((1, 1, 8), (2, 3, 8))
    assert ra == 3 + Fraction(1, 2) and ra - wg((2, 3, 8)) == wg((1, 1, 8))
    pb, rb, _ = minus_weg((4, 5, 6), (1, 1, 6))
    assert rb == 3 + Fraction(2, 3) and rb + wg((1, 1, 6)) == wg((4, 5, 6))
    t.append(luecke("Welche Zahl fehlt? Rechne rückwärts. " + FORM_FEHLT,
                    f"a) {LW(ra)} {M} 2 3/8 = 1 1/8\nb) {LW(rb)} + 1 1/6 = 4 5/6", D, wortbank=False,
                    tipp="Minus wird durch Plus rückgängig gemacht. Plus wird durch Minus rückgängig gemacht.",
                    info=f"a) Plus rechnen: {pa}. b) Minus rechnen: {pb}."))
    # D4 fehlende Zahl hinter dem Minus
    txt, r, _ = minus_weg((6, 1, 4), (3, 3, 4))
    assert r == 2 + Fraction(1, 2) and wg((6, 1, 4)) - r == wg((3, 3, 4))
    t.append(luecke("Welche Zahl fehlt? " + FORM_FEHLT,
                    f"6 1/4 {M} {LW(r)} = 3 3/4", D, wortbank=False,
                    tipp="Was nimmst du von 6 1/4 weg, damit 3 3/4 übrig bleibt?",
                    info=f"Rechne erste Zahl minus Ergebnis: {txt}. Probe: 6 1/4 − 2 1/2 = 6 1/4 − 2 2/4 = 5 5/4 − 2 2/4 = 3 3/4."))
    assert minus_weg((6, 1, 4), (2, 1, 2))[0] == "6 1/4 − 2 1/2 = 6 1/4 − 2 2/4 = 5 5/4 − 2 2/4 = 3 3/4"
    # D5 Plus und Minus gemischt
    s1, r1 = plus_weg((3, 1, 2), (1, 1, 4))
    s2, r2, _ = minus_weg(tup(r1), (1, 3, 4))
    s3, r3, _ = minus_weg((5, 2, 3), (1, 5, 6))
    s4, r4 = plus_weg(tup(r3), (0, 1, 2))
    assert r2 == 3 and r4 == 4 + Fraction(1, 3)
    assert r2 == wg((3, 1, 2)) + wg((1, 1, 4)) - wg((1, 3, 4)) and r4 == wg((5, 2, 3)) - wg((1, 5, 6)) + Fraction(1, 2)
    t.append(luecke("Rechne von links nach rechts. Kürze vollständig. Schreibe das Ergebnis als gemischte Zahl oder als natürliche Zahl.",
                    f"a) 3 1/2 + 1 1/4 {M} 1 3/4 = {LW(r2)}\nb) 5 2/3 {M} 1 5/6 + 1/2 = {LW(r4)}", D, wortbank=False, lesen=[T_SACH, T_UMW],
                    tipp="Rechne zuerst die ersten beiden Zahlen. Rechne dann mit dem Zwischenergebnis weiter.",
                    info=f"a) {s1}. Dann {s2}. b) {s3}. Dann {s4}."))
    # D6 mc Sachaufgabe mit Ablenkern
    s1, r1, _ = minus_weg(4, (1, 3, 4))
    s2, r2, _ = minus_weg(tup(r1), (0, 3, 4))
    assert r1 == 2 + Fraction(1, 4) and r2 == 1 + Fraction(1, 2)
    f_vergessen = r1                                            # Kuchen vergessen
    f_vertauscht = 2 + (Fraction(3, 4) - Fraction(1, 4))        # bei 2 1/4 − 3/4 die Bruchteile vertauscht: 2 2/4
    f_uebern = (3 + Fraction(3, 4)) - Fraction(3, 4)            # 4 − 1 3/4 falsch als 3 3/4 (Bruchteil hingeschrieben), dann − 3/4
    ablenker = [T(f_vergessen), T(f_vertauscht), T(f_uebern)]
    assert ablenker == ["2 1/4", "2 1/2", "3"]
    mc_falsch_pruefen(r2, ablenker)
    t.append(mc("Lea hat 4 kg Mehl. Für Brot braucht sie 1 3/4 kg. Für Kuchen braucht sie 3/4 kg. Wie viel Mehl bleibt übrig?",
                f"{T(r2)} kg", [f"{x} kg" for x in ablenker], D,
                tipp="Ziehe beide Mengen nacheinander ab.",
                info=f"Erst das Brot: {s1}. Dann der Kuchen: {s2}. Es bleiben {T(r2)} kg. "
                     "2 1/4 kg bleiben nur, wenn man den Kuchen vergisst. 2 1/2 kg entsteht, wenn man bei 2 1/4 − 3/4 die Bruchteile vertauscht. "
                     "3 kg entsteht, wenn man bei 4 − 1 3/4 die 3/4 einfach hinschreibt."))
    # D7 tf falsch
    txt, r, _ = minus_weg(6, (2, 2, 5))
    assert r == 3 + Fraction(3, 5) and r != 4 + Fraction(3, 5)
    t.append(tf("Ein Seil ist 6 m lang. Tim schneidet 2 2/5 m ab. Es bleiben 4 3/5 m übrig.", False, D, lesen=[T_NAT, T_SACH],
                info=f"Richtig ist {txt} m. Bei 4 3/5 wurde 6 = 6 5/5 geschrieben. Bei den Ganzen muss aber 1 weg: 6 = 5 5/5."))
    # D8 Ordnen nach dem Ergebnis
    roh = [((5, 1, 4), (3, 3, 4)), (4, (1, 5, 6)), ((6, 2, 3), (4, 1, 3)), ((3, 7, 8), (0, 3, 4))]
    erg = [(f"{tx(a)} {M} {tx(b)}", minus_weg(a, b)) for a, b in roh]
    werte = [x[1][1] for x in erg]
    assert werte == sorted(werte) and len(set(werte)) == len(werte)
    t.append(reihenfolge("Rechne jede Aufgabe aus. Ordne die Aufgaben nach ihrem Ergebnis. Beginne mit dem kleinsten Ergebnis.",
                         [x[0] for x in erg], D, lesen=[T_GEM, T_UMW, T_NAT],
                         info="; ".join(x[1][0] for x in erg) + ". Also 1 1/2 < 2 1/6 < 2 1/3 < 3 1/8."))
    assert [T(w) for w in werte] == ["1 1/2", "2 1/6", "2 1/3", "3 1/8"]
    # D9 Pizza im Bild
    da = (3, 1, 4)
    txt, r, _ = minus_weg(da, (1, 3, 4))
    assert r == 1 + Fraction(1, 2)
    t.append(luecke("Auf dem Tisch liegen Pizzen. Jede ist in 4 gleiche Stücke geteilt. Die gefärbten Stücke sind noch da. "
                    "Die Kinder essen 1 3/4 Pizzen. Wie viel Pizza bleibt übrig? " + FORM_GEM,
                    f"Da sind {LW(wg(da))} Pizzen.\nEs bleiben {LW(r)} Pizzen übrig.", D, wortbank=False, lesen=[T_SACH, T_UMW],
                    bild=svg_kreise([(4, 4), (4, 4), (4, 4), (4, 1)], r=60),
                    bildAlt="Vier Pizzen, jede in 4 gleich große Stücke geteilt. Einige Stücke sind gefärbt. Wie viele, siehst du im Bild.",
                    info=f"Drei Pizzen sind ganz da, von der vierten noch 1 Stück: 3 1/4 Pizzen. Übrig: {txt}."))
    return t


# ---------------------------------------------------------------- Block E: Klassenarbeits-Mix

def bl_e():
    t = []

    def aufgaben_zeilen(items):
        zeilen, infos = [], []
        for i, (a, b) in enumerate(items):
            txt, r, _ = minus_weg(a, b)
            zeilen.append(f"{abc(i)} {tx(a)} {M} {tx(b)} = {LW(r)}")
            infos.append(txt)
        return "\n".join(zeilen), "; ".join(infos) + "."

    # E1 ohne Umwandeln
    items = [((8, 7, 9), (5, 4, 9)), ((6, 5, 8), (2, 1, 4))]
    assert not any(minus_weg(a, b)[2]["umgewandelt"] for a, b in items)
    z, i_ = aufgaben_zeilen(items)
    t.append(luecke("Berechne. " + FORM_GEM, z, E, wortbank=False, lesen=T_GEM, info=i_))
    # E2 mit Umwandeln
    items = [((8, 2, 7), (3, 5, 7)), ((8, 1, 6), (2, 2, 3))]
    assert all(minus_weg(a, b)[2]["umgewandelt"] for a, b in items)
    z, i_ = aufgaben_zeilen(items)
    t.append(luecke("Berechne. " + FORM_GEM, z, E, wortbank=False, lesen=T_UMW,
                    tipp="Prüfe zuerst, ob der Bruchteil vorne reicht.", info=i_))
    # E3 natürliche Zahl
    items = [(9, (4, 5, 12)), (4, (0, 3, 7))]
    z, i_ = aufgaben_zeilen(items)
    t.append(luecke("Berechne. " + FORM_GEM, z, E, wortbank=False, lesen=T_NAT, info=i_))
    # E4 ungleichnamig und umwandeln
    items = [((6, 1, 4), (2, 3, 5)), ((7, 3, 10), (4, 1, 2))]
    assert all(minus_weg(a, b)[2]["umgewandelt"] for a, b in items)
    z, i_ = aufgaben_zeilen(items)
    t.append(luecke("Berechne. " + FORM_GEM, z, E, wortbank=False, lesen=[T_GEM, T_UMW],
                    tipp="Hauptnenner: a) 20, b) 10.", info=i_))
    # E5 mehrere richtige
    aussagen = [(((4, 3, 8), (1, 5, 8)), "2 3/4"), ((5, (2, 1, 3)), "3 1/3"), (((3, 5, 6), (1, 1, 3)), "2 1/2"),
                (((6, 1, 2), (2, 3, 4)), "4 1/4"), (((7, 2, 5), (0, 7, 10)), "6 7/10")]
    richtig, falsch, infos = [], [], []
    for (a, b), beh in aussagen:
        txt, r, _ = minus_weg(a, b)
        s = f"{tx(a)} {M} {tx(b)} = {beh}"
        (richtig if wert(beh) == r else falsch).append(s)
        infos.append(txt)
    assert len(richtig) == 3 and len(falsch) == 2
    t.append(mc("Welche Rechnungen sind richtig? Mehrere sind richtig.", richtig, falsch, E, lesen=[T_UMW, T_NAT, T_FEHLER],
                tipp="Rechne selbst nach oder mache die Probe mit Plus.",
                info="; ".join(infos) + "."))
    # E6 Sachaufgabe Restzeit
    txt, r, _ = minus_weg((2, 1, 4), (1, 2, 3))
    minuten = r * 60
    assert r == Fraction(7, 12) and minuten == 35
    t.append(kurz_zahl("Ein Film dauert 2 1/4 Stunden. Emma hat schon 1 2/3 Stunden geschaut. Wie viele Minuten dauert der Film noch?",
                       int(minuten), E, einheit="min", lesen=T_SACH,
                       tipp="1 Stunde hat 60 Minuten. Du kannst auch zuerst alles in Minuten umrechnen.",
                       info=f"Weg 1: 2 1/4 h = 135 min und 1 2/3 h = 100 min. 135 min − 100 min = 35 min. "
                            f"Weg 2: {txt} h. 60 : 12 · 7 = 35 min."))
    # E7 Zahlenrätsel
    s, r = plus_weg((2, 1, 2), (1, 3, 4))
    assert r == 4 + Fraction(1, 4) and r - wg((1, 3, 4)) == wg((2, 1, 2))
    t.append(luecke("Zahlenrätsel: Ich denke mir eine Zahl. Ich subtrahiere 1 3/4. Ich erhalte 2 1/2. Welche Zahl habe ich gedacht? " + FORM_FEHLT,
                    f"Die Zahl ist {LW(r)}.", E, wortbank=False, lesen=T_SACH,
                    tipp="Mache das Minus mit Plus rückgängig.",
                    info=f"Rückwärts rechnen: {s}. Probe: {minus_weg((4, 1, 4), (1, 3, 4))[0]}."))
    # E8 frei: Fehler erklären
    txt, r, _ = minus_weg(7, (2, 1, 4))
    assert r == 4 + Fraction(3, 4)
    t.append(frei("Finn rechnet 7 − 2 1/4 = 5 1/4. Erkläre seinen Fehler. Rechne die Aufgabe richtig.",
                  f"Finn hat nur 7 − 2 = 5 gerechnet und die 1/4 einfach hingeschrieben. Aber die 1/4 muss auch abgezogen werden. "
                  f"Man wandelt ein Ganzes um: 7 = 6 4/4. Dann: {txt}.",
                  ["Fehler: Die 1/4 wurde nicht abgezogen, sondern einfach hingeschrieben.",
                   "Richtig: 7 = 6 4/4 und 6 4/4 − 2 1/4 = 4 3/4."], 2, E, lesen=[T_NAT, T_FEHLER]))
    # E9 tf Probe wahr
    txt, r, _ = minus_weg((3, 2, 3), (1, 5, 6))
    ptxt, pr = plus_weg((1, 5, 6), (1, 5, 6))
    assert r == 1 + Fraction(5, 6) and pr == 3 + Fraction(2, 3)
    t.append(tf("Mia rechnet 3 2/3 − 1 5/6 = 1 5/6. Ihre Probe: 1 5/6 + 1 5/6 = 3 2/3. Die Rechnung stimmt.", True, E, lesen=T_FEHLER,
                info=f"Probe: {ptxt}. Das ist die erste Zahl. Mias Rechnung: {txt}."))
    return t


def aufgaben():
    return bl_a() + bl_b() + bl_c() + bl_d() + bl_e()


def build():
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), aufgaben(), hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: T_GEM, B: T_UMW, C: T_NAT, D: T_SACH, E: [T_GEM, T_UMW, T_NAT, T_SACH, T_FEHLER]})
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
