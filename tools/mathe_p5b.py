"""Mathe Teil 5b: Gemischte Zahlen addieren (Mathearbeit 15.12.2026).

Ganze + Ganze und Bruchteil + Bruchteil (gleich- und ungleichnamig), Übertrag (3 5/4 = 4 1/4), gemischte Zahl + Bruch,
natürliche Zahl + gemischte Zahl, zweiter Weg über unechte Brüche, Sachaufgaben (kg, l, h, km), Zahlenrätsel mit Rückgängigmachen
(? − 3/7 = …) und fehlende Zahlen. Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.

Eigene Helfer (nicht in mathe_lib): gx (gemischte Zahl wie geschrieben, auch mit unechtem Bruchteil wie 3 5/4),
weg_getrennt (Rechenweg Ganze und Bruchteile getrennt, mit Übertrag und Kürzen), weg_unecht (Rechenweg über unechte Brüche),
svg_pizzen (Kreise mit zwei Farben), svg_rueckwaerts (Rechnung und Umkehrrechnung mit Pfeilen).
"""
from mathe_lib import *   # noqa: F401,F403
from mathe_lib import _svg, _label, _sektor, _kasten, _bogen   # noqa: F401

ID = "mathe-5b-gemischte-zahlen-addieren"
TITEL = "Mathe Teil 5b: Gemischte Zahlen addieren"
BESCHREIBUNG = ("Gemischte Zahlen addieren: Ganze und Bruchteile getrennt oder über unechte Brüche, mit Übertrag, wenn der Bruchteil größer als 1 wird. "
                "Mit Sachaufgaben und Zahlenrätseln.")
HINWEIS = ("Gemischte Zahlen tippst du in drei Felder: erst die Ganzen, dann den Zähler, dann den Nenner. Brüche tippst du in zwei Felder. "
           "Kürze jedes Ergebnis vollständig. Alle Aufgaben und Namen sind selbst ausgedacht. "
           "Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_GEMISCHT = "Gemischte Zahlen addieren"
T_UEBERTRAG = "Wenn der Bruchteil größer als 1 wird"
T_UNECHT = "Zweiter Weg: über unechte Brüche"
T_SACH = "Sachaufgaben und Zahlenrätsel"

A = "A – Gemischte Zahlen addieren"
B = "B – Übertrag: Der Bruchteil wird größer als 1"
C = "C – Zweiter Weg: über unechte Brüche"
D = "D – Sachaufgaben und Zahlenrätsel"
E = "E – Klassenarbeits-Mix"

FORM_KURZ = "Kürze vollständig."
FORM_UEB = "Ist der Bruchteil 1 oder größer, gib ein Ganzes weiter. Kürze vollständig."


# ---------------------------------------------------------------- eigene Helfer

def fr(z, n):
    return f"{z}/{n}"


def gx(g, z, n):
    """Zahl wie geschrieben: (2, 3, 4) -> '2 3/4', (3, 5, 4) -> '3 5/4' (unechter Bruchteil erlaubt), (3, 0, n) -> '3', (0, 3, 4) -> '3/4'."""
    if z == 0:
        return str(g)
    if g == 0:
        return fr(z, n)
    return f"{g} {z}/{n}"


def W(x):
    """Wert einer Zahl (g, z, n)."""
    g, z, n = x
    return g + Fraction(z, n)


def M(s):
    """'2 3/4' -> (2, 3, 4); '3/4' -> (0, 3, 4); '3' -> (3, 0, 1)."""
    s = s.strip()
    if "/" not in s:
        return (int(s), 0, 1)
    if " " in s:
        g, b = s.split()
        z, n = b.split("/")
        return (int(g), int(z), int(n))
    z, n = s.split("/")
    return (0, int(z), int(n))


def gz(x):
    """Lücken für eine Zahl wie geschrieben (auch 3 5/4) mit vorgegebenem Nenner: '{{3}} {{5}}/4'."""
    g, z, n = x
    return f"{L(g)} {L(z)}/{n}"


def weg_getrennt(*zahlen):
    """Rechenweg: Bruchteile gleichnamig machen, Ganze + Ganze, Bruchteil + Bruchteil, Übertrag, Kürzen.
    zahlen: Texte ('2 1/4', '3', '5/8') oder Tupel (g, z, n). Gibt ein dict zurück:
    hn, erw (erweiterte Zahlen), G, Z (Zwischenergebnis G Z/hn), G2, R (nach dem Übertrag G2 R/hn), wert (Fraction), text."""
    zahlen = [M(x) if isinstance(x, str) else x for x in zahlen]
    nenner = [n for g, z, n in zahlen if z]
    hn = hauptnenner(*nenner) if nenner else 1
    erw = [(g, z * (hn // n), hn) if z else (g, 0, hn) for g, z, n in zahlen]
    G = sum(g for g, _, _ in erw)
    Z = sum(z for _, z, _ in erw)
    wert_ = sum((W(x) for x in zahlen), Fraction(0))
    assert G + Fraction(Z, hn) == wert_
    teile = []
    if any(n != hn for g, z, n in zahlen if z):
        teile.append(f"Bruchteile gleichnamig machen (Hauptnenner {hn}): "
                     + " + ".join(gx(*x) for x in zahlen) + " = " + " + ".join(gx(*x) for x in erw) + ".")
    gs = [str(g) for g, _, _ in erw if g]
    zs = [fr(z, hn) for _, z, _ in erw if z]
    if len(gs) > 1:
        teile.append(f"Ganze: {' + '.join(gs)} = {G}.")
    else:
        teile.append(f"Ganze: {G}.")
    if len(zs) > 1:
        teile.append(f"Bruchteile: {' + '.join(zs)} = {fr(Z, hn)}.")
    else:
        teile.append(f"Bruchteil: {fr(Z, hn)}.")
    zwischen = gx(G, Z, hn)
    q, R = divmod(Z, hn)
    G2 = G + q
    if q:
        if R:
            teile.append(f"{fr(Z, hn)} ist größer als 1: {fr(Z, hn)} = {gx(q, R, hn)}. Ein Ganzes weitergeben: {zwischen} = {gx(G2, R, hn)}.")
        else:
            teile.append(f"{fr(Z, hn)} = {q}. Also {zwischen} = {G2}.")
    elif len(zahlen) > 1:
        teile.append(f"Zusammen: {zwischen}.")
    if R and ggt(R, hn) > 1:
        k = ggt(R, hn)
        teile.append(f"Bruchteil kürzen durch {k}: {gx(G2, R, hn)} = {T(wert_)}.")
    assert T(wert_) == gx(G2, R // ggt(R, hn), hn // ggt(R, hn)) if R else T(wert_) == str(G2)
    return {"hn": hn, "erw": erw, "G": G, "Z": Z, "G2": G2, "R": R, "wert": wert_, "text": " ".join(teile)}


def unecht(x):
    """(g, z, n) -> Zähler des unechten Bruchs g·n + z."""
    g, z, n = x
    return g * n + z


def weg_unecht(*zahlen):
    """Rechenweg über unechte Brüche. Gibt dict zurück: u (Liste der Zähler der unechten Brüche, Nenner wie vorher), hn, ue (Zähler auf
    dem Hauptnenner), summe (Zähler der Summe auf dem Hauptnenner), wert, text."""
    zahlen = [M(x) if isinstance(x, str) else x for x in zahlen]
    u = [unecht(x) for x in zahlen]
    hn = hauptnenner(*(n for _, _, n in zahlen))
    ue = [ui * (hn // n) for ui, (_, _, n) in zip(u, zahlen)]
    s = sum(ue)
    wert_ = sum((W(x) for x in zahlen), Fraction(0))
    assert Fraction(s, hn) == wert_
    teile = ["Umwandeln: " + ", ".join(f"{gx(*x)} = ({x[0]} · {x[2]} + {x[1]})/{x[2]} = {fr(ui, x[2])}" if x[0] else f"{gx(*x)} bleibt"
                                       for x, ui in zip(zahlen, u)) + "."]
    if any(n != hn for _, _, n in zahlen):
        teile.append(f"Gleichnamig machen (Hauptnenner {hn}): " + " + ".join(fr(ui, x[2]) for x, ui in zip(zahlen, u))
                     + " = " + " + ".join(fr(v, hn) for v in ue) + ".")
    teile.append(f"Addieren: " + " + ".join(fr(v, hn) for v in ue) + f" = {fr(s, hn)}.")
    k = ggt(s, hn)
    f = Fraction(s, hn)
    if k > 1 and f.denominator > 1:
        teile.append(f"Kürzen durch {k}: {fr(s, hn)} = {fr(f.numerator, f.denominator)}.")
    if f.denominator == 1:
        teile.append(f"{fr(s, hn)} = {f.numerator}.")
    else:
        G, r = divmod(f.numerator, f.denominator)
        teile.append(f"Zurück: {f.numerator} : {f.denominator} = {G} Rest {r}, also {T(f)}.")
    return {"u": u, "hn": hn, "ue": ue, "summe": s, "wert": wert_, "text": " ".join(teile)}


def svg_pizzen(reihen, r=40):
    """Reihen von Kreisen („Pizzen“), jeder Kreis ein Ganzes. reihen: [(links, [(n, [(k, farbe), ...]), ...])].
    Jeder Kreis hat n gleich große Stücke, die der Reihe nach gefärbt werden (k Stücke je Farbe). links: Text oder None."""
    x0 = 120 if any(l for l, _ in reihen) else 16
    abst = 2 * r + 16
    hz = 2 * r + 20
    maxk = max(len(k) for _, k in reihen)
    W_ = x0 + maxk * abst + 6
    g = []
    for i, (links, kreise) in enumerate(reihen):
        cy = 12 + r + i * hz
        if links:
            g.append(_label(x0 - 18, cy + 9, links, anchor="end", size=24, weight="bold"))
        for j, (n, seg) in enumerate(kreise):
            cx = x0 + r + j * abst
            farben = [f for k, f in seg for _ in range(k)]
            assert len(farben) <= n, (n, seg)
            for s in range(n):
                g.append(_sektor(cx, cy, r, 360 * s / n, 360 * (s + 1) / n, farben[s] if s < len(farben) else "#ffffff"))
    return _svg(W_, 14 + len(reihen) * hz, "".join(g))


def ganze_kreise(x, farbe):
    """Kreise für eine gemischte Zahl (g, z, n): g ganze Kreise und ein Kreis mit z von n Stücken."""
    g, z, n = x
    k = [(n, [(n, farbe)]) for _ in range(g)]
    if z:
        k.append((n, [(z, farbe)]))
    return k


def svg_rueckwaerts(links, hin, rechts, zurueck):
    """Zahlenrätsel als Bild: Kasten links --hin--> Kasten rechts (Bogen oben), Kasten rechts --zurueck--> Kasten links (Bogen unten)."""
    xa, xb, y = 130, 470, 120
    g = [_kasten(xa, y, links, w=110), _kasten(xb, y, rechts, w=130)]
    g.append(_bogen(xa + 40, y - 30, xb - 50, y - 30, 46, farbe=BLAU))
    g.append(_label((xa + xb) / 2, y - 66, hin, size=24, weight="bold", fill=BLAU))
    g.append(_bogen(xb - 50, y + 30, xa + 40, y + 30, -46))
    g.append(_label((xa + xb) / 2, y + 92, zurueck, size=24, weight="bold", fill=ORANGE))
    return _svg(600, 240, "".join(g))


def abc(i):
    return "abcd"[i] + ")"


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    b1 = weg_getrennt("2 1/4", "1 2/4")
    assert b1["wert"] == 3 + Fraction(3, 4)
    b2 = weg_getrennt("1 1/2", "2 1/3")
    assert b2["hn"] == 6 and b2["erw"] == [(1, 3, 6), (2, 2, 6)] and b2["wert"] == 3 + Fraction(5, 6)
    assert W(M("3")) + W(M("2 4/7")) == 5 + Fraction(4, 7)
    b3 = weg_getrennt("4 1/8", "5/8")
    assert b3["Z"] == 6 and b3["wert"] == 4 + Fraction(3, 4)
    u1 = weg_getrennt("1 4/5", "2 2/5")
    assert (u1["G"], u1["Z"], u1["G2"], u1["R"]) == (3, 6, 4, 1) and u1["wert"] == 4 + Fraction(1, 5)
    u2 = weg_getrennt("2 3/8", "1 5/8")
    assert (u2["G"], u2["Z"], u2["wert"]) == (3, 8, 4)
    u3 = weg_getrennt("1 5/6", "2 1/2")
    assert u3["erw"] == [(1, 5, 6), (2, 3, 6)] and (u3["G"], u3["Z"], u3["G2"], u3["R"]) == (3, 8, 4, 2) and u3["wert"] == 4 + Fraction(1, 3)
    w1 = weg_unecht("1 4/5", "2 2/5")
    assert w1["u"] == [9, 12] and w1["summe"] == 21 and w1["wert"] == u1["wert"]
    w2 = weg_unecht("1 1/2", "1 2/3")
    assert w2["u"] == [3, 5] and w2["ue"] == [9, 10] and w2["summe"] == 19 and w2["wert"] == 3 + Fraction(1, 6)
    assert unecht((2, 3, 4)) == 11
    s1 = weg_getrennt("1 1/2", "3/4")
    assert s1["wert"] == 2 + Fraction(1, 4) and s1["erw"] == [(1, 2, 4), (0, 3, 4)]
    r1 = weg_getrennt("1 1/10", "3/10")
    assert r1["Z"] == 4 and r1["wert"] == 1 + Fraction(2, 5)
    r2 = W(M("4 5/7")) - W(M("1 2/7"))
    assert r2 == 3 + Fraction(3, 7)
    return [
        lb(T_GEMISCHT,
           "Eine **gemischte Zahl** besteht aus Ganzen und einem Bruch. 2 3/4 liest man ‚zwei drei Viertel‘ und meint 2 + 3/4. "
           "Die Zahl vorne zählt die **Ganzen**. Der Bruch dahinter heißt **Bruchteil**.\n\n"
           "So addierst du zwei gemischte Zahlen:\n\n"
           "- Addiere die Ganzen.\n"
           "- Addiere die Bruchteile. Haben sie verschiedene Nenner, mache sie zuerst **gleichnamig**.\n"
           "- Kürze den Bruchteil vollständig.\n\n"
           f"Beispiel 1: 2 1/4 + 1 2/4. Ganze: 2 + 1 = 3. Bruchteile: 1/4 + 2/4 = 3/4. Ergebnis: {T(b1['wert'])}. Im Bild siehst du die Pizzen.\n\n"
           f"Beispiel 2: 1 1/2 + 2 1/3. Der Hauptnenner von 2 und 3 ist {b2['hn']}. 1 1/2 = {gx(*b2['erw'][0])} und 2 1/3 = {gx(*b2['erw'][1])}. "
           f"Ergebnis: {T(b2['wert'])}.\n\n"
           f"Eine natürliche Zahl hat keinen Bruchteil: 3 + 2 4/7 = {T(W(M('3')) + W(M('2 4/7')))}. "
           f"Ein Bruch hat keine Ganzen: 4 1/8 + 5/8 = 4 6/8 = {T(b3['wert'])}.",
           merke="Ganze zu Ganzen, Bruchteil zu Bruchteil. Die Bruchteile müssen dafür gleichnamig sein.",
           bild=svg_pizzen([("2 1/4", ganze_kreise((2, 1, 4), BLAU)),
                            ("+ 1 2/4", ganze_kreise((1, 2, 4), ORANGE)),
                            ("= 3 3/4", [(4, [(4, BLAU)]), (4, [(4, BLAU)]), (4, [(4, ORANGE)]), (4, [(1, BLAU), (2, ORANGE)])])]),
           bildAlt="Pizzen in Vierteln. Oben 2 ganze blaue Pizzen und 1 Viertel. In der Mitte 1 ganze orange Pizza und 2 Viertel. "
                   "Unten zusammen 3 ganze Pizzen und 3 Viertel."),
        lb(T_UEBERTRAG,
           "Manchmal sind die Bruchteile zusammen 1 oder mehr. Dann steckt im Bruchteil noch ein Ganzes. "
           "Dieses Ganze gibst du an die Ganzen weiter.\n\n"
           f"Beispiel: 1 4/5 + 2 2/5. Ganze: 1 + 2 = {u1['G']}. Bruchteile: 4/5 + 2/5 = {fr(u1['Z'], 5)}. "
           f"Zwischenergebnis: {gx(u1['G'], u1['Z'], 5)}. Aber {fr(u1['Z'], 5)} ist mehr als ein Ganzes: {fr(u1['Z'], 5)} = 5/5 + 1/5 = 1 1/5. "
           f"Also {gx(u1['G'], u1['Z'], 5)} = {T(u1['wert'])}.\n\n"
           "Ein Ergebnis wie 3 6/5 ist noch nicht fertig. In einer gemischten Zahl muss der Bruchteil immer kleiner als 1 sein.\n\n"
           f"Ist der Bruchteil genau 1, kommt eine natürliche Zahl heraus: 2 3/8 + 1 5/8 = {gx(u2['G'], u2['Z'], 8)} = {T(u2['wert'])}.\n\n"
           f"Mit verschiedenen Nennern: 1 5/6 + 2 1/2 = {gx(*u3['erw'][0])} + {gx(*u3['erw'][1])} = {gx(u3['G'], u3['Z'], 6)} = {gx(u3['G2'], u3['R'], 6)}. "
           f"Am Ende kürzen: {gx(u3['G2'], u3['R'], 6)} = {T(u3['wert'])}.",
           merke="Ist der Bruchteil 1 oder größer, gibst du ein Ganzes an die Ganzen weiter.",
           bild=svg_rechnung([[(1, 4, 5), "+", (2, 2, 5), "=", (3, 6, 5), "=", (4, 1, 5)],
                              [(6, 5), "=", (5, 5), "+", (1, 5), "=", (1, 1, 5)]]),
           bildAlt="Rechnung: 1 4/5 + 2 2/5 = 3 6/5 = 4 1/5. Darunter: 6/5 = 5/5 + 1/5 = 1 1/5."),
        lb(T_UNECHT,
           "Es gibt noch einen zweiten Weg. Er klappt immer.\n\n"
           "- Wandle beide gemischten Zahlen in **unechte Brüche** um.\n"
           "- Mache die Brüche gleichnamig, wenn die Nenner verschieden sind.\n"
           "- Addiere die Zähler.\n"
           "- Wandle das Ergebnis zurück in eine gemischte Zahl und kürze vollständig.\n\n"
           f"So wandelst du um: Ganze mal Nenner, dann den Zähler dazu. Der Nenner bleibt. Beispiel: 2 3/4 = (2 · 4 + 3)/4 = {fr(unecht((2, 3, 4)), 4)}.\n\n"
           f"Beispiel 1: 1 4/5 + 2 2/5 = {fr(w1['u'][0], 5)} + {fr(w1['u'][1], 5)} = {fr(w1['summe'], 5)}. "
           f"Zurück: 21 : 5 = 4 Rest 1, also {T(w1['wert'])}. Das ist dasselbe Ergebnis wie beim ersten Weg.\n\n"
           f"Beispiel 2: 1 1/2 + 1 2/3 = {fr(w2['u'][0], 2)} + {fr(w2['u'][1], 3)} = {fr(w2['ue'][0], 6)} + {fr(w2['ue'][1], 6)} = {fr(w2['summe'], 6)} = {T(w2['wert'])}.\n\n"
           "Vorteil: Du musst kein Ganzes weitergeben. Nachteil: Bei vielen Ganzen werden die Zahlen groß.",
           merke="Beide Wege führen zum selben Ergebnis. Nimm den Weg, mit dem du sicherer rechnest.",
           bild=svg_rechnung([[(1, 4, 5), "+", (2, 2, 5)],
                              ["=", (9, 5), "+", (12, 5)],
                              ["=", (21, 5), "=", (4, 1, 5)]]),
           bildAlt="Rechnung über unechte Brüche: 1 4/5 + 2 2/5 = 9/5 + 12/5 = 21/5 = 4 1/5."),
        lb(T_SACH,
           "In Sachaufgaben stehen oft Mengen mit Einheiten: kg, l, km oder h. Wörter wie zusammen, insgesamt oder dazu zeigen dir: Hier wird addiert. "
           "Schreibe am Ende einen Antwortsatz mit Einheit.\n\n"
           f"Beispiel: Lena kauft 1 1/2 kg Kartoffeln und 3/4 kg Möhren. Wie schwer ist alles zusammen? "
           f"1 1/2 + 3/4 = {gx(*s1['erw'][0])} + 3/4 = {gx(s1['G'], s1['Z'], 4)} = {T(s1['wert'])}. Antwort: Alles wiegt {T(s1['wert'])} kg.\n\n"
           "Bei einem **Zahlenrätsel** rechnest du rückwärts. Minus wird durch Plus rückgängig gemacht. Plus wird durch Minus rückgängig gemacht.\n\n"
           f"Beispiel: Ich denke mir eine Zahl. Ich subtrahiere 3/10. Ich erhalte 1 1/10. Als Rechnung: ? − 3/10 = 1 1/10. "
           f"Rückgängig: ? = 1 1/10 + 3/10 = {gx(1, r1['Z'], 10)} = {T(r1['wert'])}. Probe: 1 4/10 − 3/10 = 1 1/10. Es stimmt.\n\n"
           f"Fehlt ein Teil einer Summe, rechnest du Ganze und Bruchteile getrennt: 1 2/7 + ? = 4 5/7. Ganze: Von 1 bis 4 fehlen 3. "
           f"Bruchteil: Von 2/7 bis 5/7 fehlen 3/7. Also ist ? = {T(r2)}.",
           merke="Minus machst du mit Plus rückgängig. Mache am Ende die Probe.",
           bild=svg_rueckwaerts("?", "− 3/10", "1 1/10", "+ 3/10"),
           bildAlt="Zahlenrätsel als Pfeilbild: Von der gesuchten Zahl führt ein Pfeil mit minus 3/10 zu 1 1/10. Ein Pfeil zurück mit plus 3/10 führt wieder zur gesuchten Zahl."),
    ]


# ---------------------------------------------------------------- Block A: Ganze und Bruchteile getrennt

def bl_a():
    t = []
    # A1: Pizzen ablesen
    a, b = (1, 1, 3), (2, 1, 3)
    w = weg_getrennt(a, b)
    assert w["Z"] < 3 and w["wert"] == 3 + Fraction(2, 3)
    t.append(luecke("Jeder Kreis ist ein Ganzes. Lies die Zahlen in Reihe A und Reihe B ab. Addiere dann.",
                    f"A: {L(a[0])} {L(a[1])}/3\nB: {L(b[0])} {L(b[1])}/3\nA + B: {L(w['G2'])} {L(w['R'])}/3", A, wortbank=False,
                    bild=svg_pizzen([("A", ganze_kreise(a, BLAU)), ("B", ganze_kreise(b, ORANGE))]),
                    bildAlt="Zwei Reihen mit Kreisen. Reihe A ist blau, Reihe B ist orange. Jede Reihe hat ganze Kreise und einen Kreis, von dem nur ein Teil gefärbt ist. Wie viel es ist, siehst du im Bild.",
                    info=f"Reihe A: {a[0]} ganzer Kreis und 1 Drittel, also {gx(*a)}. Reihe B: {b[0]} ganze Kreise und 1 Drittel, also {gx(*b)}. {w['text']}"))
    # A2: mc
    a, b = M("3 1/5"), M("2 3/5")
    w = weg_getrennt(a, b)
    falsch = [gx(a[0] + b[0], a[1] + b[1], a[2] + b[2]), T(w["wert"] + 1), gx(a[0] + b[0], a[1] * b[1], a[2] * b[2])]
    assert falsch == ["5 4/10", "6 4/5", "5 3/25"]
    mc_falsch_pruefen(w["wert"], falsch)
    t.append(mc(f"Was ergibt {gx(*a)} + {gx(*b)}?", T(w["wert"]), falsch, A,
                info=f"{w['text']} Bei 5 4/10 wurden die Nenner addiert. Das darf man nicht."))
    # A3: gleichnamig, ohne Übertrag
    items = [("2 1/7", "3 4/7"), ("1 1/9", "4 7/9"), ("6 2/11", "1 7/11")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] < w["hn"] and ggt(w["Z"], w["hn"]) == 1
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    t.append(luecke(f"Addiere die Ganzen und die Bruchteile. {FORM_KURZ}", "\n".join(zeilen), A, wortbank=False,
                    info=" ".join(infos)))
    # A4: Bruchteil kürzen
    items = [("1 1/8", "2 5/8"), ("4 7/10", "1 1/10")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] < w["hn"] and ggt(w["Z"], w["hn"]) > 1
        zeilen.append(f"{abc(i)} {x} + {y} = {gz((w['G'], w['Z'], w['hn']))} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    t.append(luecke(f"Addiere. Kürze dann den Bruchteil vollständig.", "\n".join(zeilen), A, wortbank=False,
                    tipp="Die Ganzen bleiben beim Kürzen gleich. Du kürzt nur den Bruchteil.",
                    info=" ".join(infos)))
    # A5: natürliche Zahl + gemischte Zahl / Bruch
    items = [("4", "2 3/5"), ("1 5/6", "3"), ("7", "3/8")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {x} + {y} = {T(w['wert'])}")
    assert [T(weg_getrennt(*x)["wert"]) for x in items] == ["6 3/5", "4 5/6", "7 3/8"]
    t.append(luecke("Addiere. Schreibe das Ergebnis als gemischte Zahl.", "\n".join(zeilen), A, wortbank=False,
                    info="Eine natürliche Zahl hat keinen Bruchteil. Du addierst nur die Ganzen, der Bruchteil bleibt: " + "; ".join(infos) + "."))
    # A6: gemischte Zahl + Bruch
    items = [("2 1/6", "4/6"), ("5 2/9", "1/3"), ("3 1/12", "3/4")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] < w["hn"]
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    t.append(luecke(f"Addiere. Haben die Bruchteile verschiedene Nenner, mache sie zuerst gleichnamig. {FORM_KURZ}", "\n".join(zeilen), A, wortbank=False,
                    tipp="Ein Bruch hat keine Ganzen. Die Ganzen der gemischten Zahl bleiben also stehen.",
                    info=" ".join(infos)))
    # A7: tf wahr
    w = weg_getrennt("5 3/10", "2 4/10")
    assert T(w["wert"]) == "7 7/10"
    t.append(tf("Bei 5 3/10 + 2 4/10 rechnet man 5 + 2 = 7 und 3/10 + 4/10 = 7/10. Das Ergebnis ist 7 7/10.", True, A,
                info=f"Richtig. Ganze zu Ganzen, Bruchteil zu Bruchteil. {w['text']}"))
    # A8: Hauptnenner vorgegeben
    w = weg_getrennt("2 1/4", "1 1/6")
    assert w["hn"] == 12 and w["Z"] < 12 and w["wert"] == 3 + Fraction(5, 12)
    t.append(luecke(f"Der Hauptnenner der Bruchteile ist {w['hn']}. Erweitere die Bruchteile. Addiere dann. {FORM_KURZ}",
                    f"2 1/4 + 1 1/6 = 2 {L(w['erw'][0][1])}/12 + 1 {L(w['erw'][1][1])}/12 = {LW(w['wert'])}", A, wortbank=False,
                    info=w["text"]))
    # A9: ungleichnamig ohne Zwischenschritte
    items = [("1 2/5", "2 1/10"), ("3 1/6", "2 2/3")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] < w["hn"]
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    t.append(luecke(f"Mache die Bruchteile gleichnamig. Addiere dann. {FORM_KURZ}", "\n".join(zeilen), A, wortbank=False,
                    tipp="Bei a) passt 5 in 10, bei b) passt 3 in 6.",
                    info=" ".join(infos)))
    # A10: zuordnen
    aufg = [("1 1/5", "2 2/5"), ("2 1/4", "1/8"), ("3", "1 1/3"), ("1 1/10", "1 1/2")]
    pz = [(f"{x} + {y}", T(weg_getrennt(x, y)["wert"])) for x, y in aufg]
    assert [r for _, r in pz] == ["3 3/5", "2 3/8", "4 1/3", "2 3/5"]
    extra = ["3 3/10", "2 2/12"]
    links = [weg_getrennt(x, y)["wert"] for x, y in aufg]
    assert len(set(links)) == 4 and all(wert(e) not in links for e in extra)
    t.append(zuordnen("Ordne jeder Aufgabe das Ergebnis zu. Die Ergebnisse sind vollständig gekürzt.", pz, A, extra=extra,
                      info=" ".join(f"{l}: {weg_getrennt(*a)['text']}" for (l, _), a in zip(pz, aufg))
                           + " 3 3/10 und 2 2/12 passen nicht: Dort wurden die Nenner addiert."))
    return t


# ---------------------------------------------------------------- Block B: Übertrag

def bl_b():
    t = []
    # B1: nur Übertrag
    items = [(2, 7, 5), (4, 9, 8), (1, 8, 6)]
    zeilen, infos = [], []
    for i, x in enumerate(items):
        g, z, n = x
        v = W(x)
        q, r = divmod(z, n)
        assert q == 1 and r > 0
        zeilen.append(f"{abc(i)} {gx(*x)} = {LW(v)}")
        s = f"{abc(i)} {fr(z, n)} = {gx(q, r, n)}, also {gx(*x)} = {gx(g + q, r, n)}"
        if ggt(r, n) > 1:
            s += f" = {T(v)} (gekürzt durch {ggt(r, n)})"
        infos.append(s)
    t.append(luecke(f"Der Bruchteil ist größer als 1. Gib ein Ganzes an die Ganzen weiter. {FORM_KURZ}", "\n".join(zeilen), B, wortbank=False,
                    info="Im Bruchteil steckt ein Ganzes: " + "; ".join(infos) + "."))
    # B2: mc
    x = (3, 7, 4)
    v = W(x)
    falsch = [gx(3, 3, 4), gx(5, 3, 4), gx(4, 1, 4)]
    mc_falsch_pruefen(v, falsch)
    t.append(mc(f"Wie schreibt man {gx(*x)} richtig als gemischte Zahl?", T(v), falsch, B,
                info=f"7/4 = 4/4 + 3/4 = 1 3/4. Das Ganze gibst du weiter: {gx(*x)} = {T(v)}. Bei 3 3/4 wurde das Ganze vergessen."))
    # B3: Pizzen mit Übertrag
    a, b = (1, 3, 4), (2, 3, 4)
    w = weg_getrennt(a, b)
    assert (w["G"], w["Z"]) == (3, 6) and w["wert"] == 4 + Fraction(1, 2)
    t.append(luecke(f"Das Bild zeigt {gx(*a)} + {gx(*b)}. Jeder Kreis ist ein Ganzes. Zähle zuerst die ganzen Kreise. "
                    f"Zähle dann die Viertel in den Kreisen, die nicht ganz gefärbt sind. {FORM_KURZ}",
                    f"Ganze Kreise: {L(w['G'])}\nEinzelne Viertel zusammen: 3/4 + 3/4 = {L(w['Z'])}/4\nErgebnis: {LW(w['wert'])}", B, wortbank=False,
                    bild=svg_pizzen([(gx(*a), ganze_kreise(a, BLAU)), ("+ " + gx(*b), ganze_kreise(b, ORANGE))]),
                    bildAlt=f"Pizzen in Vierteln. Oben {gx(*a)} in Blau: ein ganzer Kreis und ein Kreis mit 3 von 4 Stücken. "
                            f"Unten {gx(*b)} in Orange: zwei ganze Kreise und ein Kreis mit 3 von 4 Stücken.",
                    tipp="Aus 4 Vierteln kannst du einen ganzen Kreis machen.",
                    info=w["text"]))
    # B4: gleichnamig mit Übertrag, mit Zwischenschritt
    items = [("2 4/5", "1 3/5"), ("3 5/6", "2 5/6"), ("1 7/9", "4 2/9")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] >= w["hn"]
        zeilen.append(f"{abc(i)} {x} + {y} = {gz((w['G'], w['Z'], w['hn']))} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    assert weg_getrennt(*items[2])["wert"] == 6
    t.append(luecke(f"Addiere. {FORM_UEB} Kommt eine natürliche Zahl heraus, schreibe nur diese Zahl.", "\n".join(zeilen), B, wortbank=False,
                    info=" ".join(infos)))
    # B5: tf falsch
    w = weg_getrennt("2 5/8", "1 6/8")
    assert (w["G"], w["Z"]) == (3, 11)
    t.append(tf(f"Ben rechnet 2 5/8 + 1 6/8 = {gx(w['G'], w['Z'], 8)}. So ist das Ergebnis fertig.", False, B,
                info=f"Falsch. Der Bruchteil 11/8 ist größer als 1. {w['text']}"))
    # B6: Hauptnenner vorgegeben, mit Übertrag
    w = weg_getrennt("3 1/3", "1 3/4")
    assert w["hn"] == 12 and w["Z"] > 12 and w["wert"] == 5 + Fraction(1, 12)
    t.append(luecke(f"Der Hauptnenner der Bruchteile ist {w['hn']}. Rechne Schritt für Schritt. {FORM_UEB}",
                    f"3 1/3 + 1 3/4 = 3 {L(w['erw'][0][1])}/12 + 1 {L(w['erw'][1][1])}/12 = {gz((w['G'], w['Z'], 12))} = {LW(w['wert'])}", B, wortbank=False,
                    info=w["text"]))
    # B7: ungleichnamig mit Übertrag, ohne Zwischenschritte
    items = [("3 3/4", "2 3/8"), ("4 7/8", "1 1/2"), ("1 3/5", "2 7/10")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] > w["hn"]
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    t.append(luecke(f"Addiere. {FORM_UEB}", "\n".join(zeilen), B, wortbank=False,
                    tipp="Mache zuerst die Bruchteile gleichnamig. Prüfe dann: Ist der Bruchteil größer als 1?",
                    info=" ".join(infos)))
    # B8: gemischte Zahl + Bruch mit Übertrag
    items = [("3 5/8", "7/8"), ("2 2/3", "5/9")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        assert w["Z"] > w["hn"]
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    t.append(luecke(f"Addiere. {FORM_UEB}", "\n".join(zeilen), B, wortbank=False,
                    info=" ".join(infos)))
    # B9: reihenfolge
    w = weg_getrennt("1 3/4", "2 4/5")
    assert w["hn"] == 20 and w["R"] and ggt(w["R"], 20) == 1 and w["wert"] == 4 + Fraction(11, 20)
    schritte = [f"Hauptnenner der Bruchteile finden: {w['hn']}",
                f"Bruchteile erweitern: {gx(*w['erw'][0])} + {gx(*w['erw'][1])}",
                f"Ganze und Bruchteile addieren: {gx(w['G'], w['Z'], w['hn'])}",
                f"Ein Ganzes weitergeben: {T(w['wert'])}"]
    t.append(reihenfolge("Bringe die Schritte für 1 3/4 + 2 4/5 in die richtige Reihenfolge.", schritte, B,
                         info=w["text"]))
    # B10: wie viele Ganze?
    w = weg_getrennt("5 7/9", "2 8/9")
    G = int(w["wert"])
    assert G == 8
    t.append(kurz_zahl("Rechne 5 7/9 + 2 8/9. Wie viele Ganze hat das Ergebnis?", G, B,
                       tipp="Prüfe, ob die Bruchteile zusammen 1 oder mehr ergeben.",
                       info=w["text"]))
    return t


# ---------------------------------------------------------------- Block C: über unechte Brüche

def bl_c():
    t = []
    # C1: umwandeln
    items = ["2 3/5", "1 7/8", "3 1/7"]
    zeilen, infos = [], []
    for i, s in enumerate(items):
        x = M(s)
        u = unecht(x)
        assert Fraction(u, x[2]) == W(x)
        zeilen.append(f"{abc(i)} {s} = {L(u)}/{x[2]}")
        infos.append(f"{abc(i)} {x[0]} · {x[2]} + {x[1]} = {u}, also {fr(u, x[2])}")
    t.append(luecke("Schreibe als unechten Bruch. Der Nenner bleibt gleich.", "\n".join(zeilen), C, wortbank=False,
                    info="Ganze mal Nenner, dann den Zähler dazu: " + "; ".join(infos) + "."))
    # C2: gleichnamig über unechte Brüche
    w = weg_unecht("1 2/5", "2 1/5")
    assert w["hn"] == 5 and w["summe"] == 18
    t.append(luecke(f"Rechne über unechte Brüche. Schreibe das Ergebnis am Ende als gemischte Zahl. {FORM_KURZ}",
                    f"1 2/5 + 2 1/5 = {L(w['u'][0])}/5 + {L(w['u'][1])}/5 = {L(w['summe'])}/5 = {LW(w['wert'])}", C, wortbank=False,
                    info=w["text"]))
    # C3: ungleichnamig über unechte Brüche
    w = weg_unecht("1 1/2", "1 2/5")
    assert w["hn"] == 10 and w["u"] == [3, 7] and w["ue"] == [15, 14] and w["wert"] == 2 + Fraction(9, 10)
    t.append(luecke(f"Rechne über unechte Brüche. {FORM_AUTO}",
                    f"1 1/2 + 1 2/5 = {L(w['u'][0])}/2 + {L(w['u'][1])}/5 = {L(w['ue'][0])}/10 + {L(w['ue'][1])}/10 = {LW(w['wert'])}", C, wortbank=False,
                    tipp="Erst umwandeln, dann auf den Nenner 10 erweitern.",
                    info=w["text"]))
    # C4: mc
    w = weg_unecht("2 1/4", "1 3/4")
    assert w["u"] == [9, 7] and w["wert"] == 4
    richtig = f"{fr(9, 4)} + {fr(7, 4)} = {fr(16, 4)} = 4"
    falsch = [f"{fr(2 + 1, 4)} + {fr(1 + 3, 4)} = {fr(7, 4)}", f"{fr(9, 4)} + {fr(7, 4)} = {fr(16, 8)} = 2", f"{fr(2 * 4, 4)} + {fr(1 * 4 + 3, 4)} = {fr(15, 4)}"]
    assert Fraction(3, 4) + Fraction(4, 4) == Fraction(7, 4) != 4 and Fraction(15, 4) != 4
    t.append(mc("Sara rechnet 2 1/4 + 1 3/4 über unechte Brüche. Welche Rechnung ist richtig?", richtig, falsch, C,
                info=f"{w['text']} Ganze und Zähler werden nicht einfach addiert. Und die Nenner werden nie addiert."))
    # C5: tf wahr
    a = weg_getrennt("2 1/2", "1 1/2")
    b = weg_unecht("2 1/2", "1 1/2")
    assert a["wert"] == b["wert"] == 4 and b["u"] == [5, 3]
    t.append(tf("Man kann gemischte Zahlen auf zwei Wegen addieren: Ganze und Bruchteile getrennt oder über unechte Brüche. Beide Wege geben immer dasselbe Ergebnis.",
                True, C,
                info="Richtig. Beide Wege rechnen dieselbe Summe aus, nur auf eine andere Art. Beispiel 2 1/2 + 1 1/2. "
                     "Getrennt: Ganze 2 + 1 = 3, Bruchteile 1/2 + 1/2 = 1, zusammen 4. "
                     "Über unechte Brüche: 5/2 + 3/2 = 8/2 = 4."))
    # C6: zuordnen gemischt -> unecht
    items = ["2 1/3", "1 4/5", "3 3/4", "4 1/2"]
    pz = [(s, fr(unecht(M(s)), M(s)[2])) for s in items]
    assert [r for _, r in pz] == ["7/3", "9/5", "15/4", "9/2"]
    extra = [fr(3 * 3 + 4, 4), "7/5"]   # 13/4: Ganze mal Zähler plus Nenner gerechnet
    links = [W(M(s)) for s in items]
    assert all(wert(e) not in links for e in extra)
    t.append(zuordnen("Ordne jeder gemischten Zahl den unechten Bruch zu.", pz, C, extra=extra,
                      info="Ganze mal Nenner plus Zähler: " + "; ".join(f"{s} = ({M(s)[0]} · {M(s)[2]} + {M(s)[1]})/{M(s)[2]} = {r}" for s, r in pz) + "."))
    # C7: frei, welcher Weg ist einfacher?
    a = weg_getrennt("12 3/4", "15 3/4")
    b = weg_unecht("12 3/4", "15 3/4")
    assert b["u"] == [51, 63] and b["summe"] == 114 and a["wert"] == b["wert"] == 28 + Fraction(1, 2)
    t.append(frei("Aufgabe: 12 3/4 + 15 3/4. Warum ist hier der Weg mit Ganzen und Bruchteilen getrennt einfacher? Rechne.",
                  f"Die Ganzen sind groß. Darum werden die unechten Brüche groß: 12 3/4 = 51/4 und 15 3/4 = 63/4. "
                  f"Getrennt geht es leicht: 12 + 15 = 27 und 3/4 + 3/4 = 6/4 = 1 1/2. Ergebnis: 27 + 1 1/2 = {T(a['wert'])}.",
                  ["Begründung: Die Ganzen sind groß. Darum werden die unechten Brüche groß (51/4 und 63/4).",
                   "Getrennt gerechnet: 12 + 15 = 27 und 3/4 + 3/4 = 1 1/2.",
                   f"Richtiges Ergebnis: {T(a['wert'])}."],
                  3, C))
    # C8: ungleichnamig, mit Kürzen
    w = weg_unecht("2 2/3", "1 5/6")
    assert w["u"] == [8, 11] and w["ue"] == [16, 11] and w["wert"] == 4 + Fraction(1, 2)
    t.append(luecke(f"Rechne über unechte Brüche. {FORM_AUTO}",
                    f"2 2/3 + 1 5/6 = {L(w['u'][0])}/3 + {L(w['u'][1])}/6 = {L(w['ue'][0])}/6 + 11/6 = {LW(w['wert'])}", C, wortbank=False,
                    tipp="Am Ende kannst du kürzen.",
                    info=w["text"]))
    return t


# ---------------------------------------------------------------- Block D: Sachaufgaben und Zahlenrätsel

def bl_d():
    t = []
    # D1: kg
    w = weg_getrennt("2 1/4", "1 3/8")
    assert w["wert"] == 3 + Fraction(5, 8)
    t.append(luecke(f"Ben kauft 2 1/4 kg Äpfel und 1 3/8 kg Birnen. Wie schwer ist das Obst zusammen? {FORM_AUTO}",
                    f"Das Obst wiegt {LW(w['wert'])} kg.", D, wortbank=False,
                    info=f"Zusammen heißt: addieren. {w['text']} Das Obst wiegt {T(w['wert'])} kg."))
    # D2: Liter
    w = weg_getrennt("1 3/4", "7/8")
    assert w["wert"] == 2 + Fraction(5, 8)
    t.append(luecke(f"In einer Kanne sind 1 3/4 l Saft. Anna gießt 7/8 l dazu. Wie viel Saft ist jetzt in der Kanne? {FORM_AUTO}",
                    f"In der Kanne sind {LW(w['wert'])} l Saft.", D, wortbank=False,
                    info=f"Dazu heißt: addieren. {w['text']}"))
    # D3: Stunden
    w = weg_getrennt("1 1/4", "1 1/2")
    assert w["wert"] == 2 + Fraction(3, 4)
    t.append(luecke(f"Jonas lernt am Samstag 1 1/4 h und am Sonntag 1 1/2 h. Wie lange lernt er insgesamt? {FORM_AUTO}",
                    f"Jonas lernt {LW(w['wert'])} h.", D, wortbank=False,
                    info=f"Insgesamt heißt: addieren. {w['text']} Jonas lernt {T(w['wert'])} Stunden."))
    # D4: drei Strecken
    w = weg_getrennt("2 1/2", "1 3/4", "3 1/4")
    assert w["wert"] == 7 + Fraction(1, 2)
    t.append(luecke(f"Ein Wanderweg hat drei Teile: 2 1/2 km, 1 3/4 km und 3 1/4 km. Wie lang ist der ganze Weg? {FORM_AUTO}",
                    f"Der Weg ist {LW(w['wert'])} km lang.", D, wortbank=False,
                    tipp="Addiere zuerst alle Ganzen, dann alle Bruchteile.",
                    info=w["text"]))
    # D5: Zahlenrätsel einfach
    v = Fraction(1, 7) + Fraction(3, 7)
    assert v - Fraction(3, 7) == Fraction(1, 7) and v == Fraction(4, 7)
    t.append(luecke(f"Ich denke mir eine Zahl. Ich subtrahiere 3/7. Ich erhalte 1/7. Welche Zahl habe ich gedacht? {FORM_KURZ}",
                    f"Die Zahl ist {LW(v)}.", D, wortbank=False,
                    info=f"Als Rechnung: ? − 3/7 = 1/7. Minus machst du mit Plus rückgängig: ? = 1/7 + 3/7 = {T(v)}. Probe: {T(v)} − 3/7 = 1/7."))
    # D6: Rückgängig machen, drei Teile
    items = [("2/11", "6/11"), ("3/4", "1 1/4"), ("3/8", "2 1/2")]
    zeilen, infos = [], []
    for i, (minus, erg) in enumerate(items):
        w = weg_getrennt(erg, minus)
        assert w["wert"] - wert(minus) == wert(erg)
        zeilen.append(f"{abc(i)} ? − {minus} = {erg}, also ? = {LW(w['wert'])}")
        infos.append(f"{abc(i)} ? = {erg} + {minus} = {T(w['wert'])}")
    assert [T(weg_getrennt(e, m)["wert"]) for m, e in items] == ["8/11", "2", "2 7/8"]
    t.append(luecke(f"Mache die Rechnung rückgängig. {FORM_AUTO} Ist es eine natürliche Zahl, schreibe nur diese Zahl.", "\n".join(zeilen), D, wortbank=False,
                    tipp="Minus machst du mit Plus rückgängig.",
                    info="Rechne das Ergebnis plus die abgezogene Zahl: " + "; ".join(infos) + "."))
    # D7: mc Umkehrung
    w = weg_getrennt("1 1/8", "5/8")
    assert w["wert"] - Fraction(5, 8) == W(M("1 1/8")) and w["wert"] == 1 + Fraction(3, 4)
    t.append(mc("Wie findest du die gesuchte Zahl bei ? − 5/8 = 1 1/8?", "? = 1 1/8 + 5/8", ["? = 1 1/8 − 5/8", "? = 5/8 − 1 1/8"], D,
                info=f"Minus wird durch Plus rückgängig gemacht: ? = 1 1/8 + 5/8. {w['text']} Probe: 1 6/8 − 5/8 = 1 1/8."))
    # D8: fehlende Zahl ergänzen
    a = W(M("3 4/5")) - W(M("2 1/5"))
    b = W(M("5 5/6")) - W(M("2 4/6"))
    c = W(M("3 3/8")) - W(M("1 3/8"))
    assert a == 1 + Fraction(3, 5) and b == 3 + Fraction(1, 6) and c == 2
    t.append(luecke("Welche Zahl fehlt? Rechne Ganze und Bruchteile getrennt.",
                    f"a) 2 1/5 + {L(1)} {L(3)}/5 = 3 4/5\nb) {L(3)} 1/6 + 2 4/6 = 5 5/6\nc) 1 3/8 + {L(2)} = 3 3/8", D, wortbank=False,
                    tipp="Frage dich: Wie viele Ganze fehlen noch? Wie viele Teile fehlen noch?",
                    info=f"a) Ganze: Von 2 bis 3 fehlt 1. Bruchteil: Von 1/5 bis 4/5 fehlen 3/5. Also {T(a)}. "
                         f"b) Bruchteile: 1/6 + 4/6 = 5/6, das passt. Ganze: {int(b)} + 2 = 5. Also {T(b)}. "
                         f"c) Die Bruchteile sind gleich. Von 1 bis 3 fehlen {int(c)} Ganze."))
    # D9: tf falsch
    w = weg_getrennt("1 5/6", "2 1/4")
    assert w["wert"] == 4 + Fraction(1, 12)
    t.append(tf("Emma braucht für einen Kuchen 1 5/6 Tassen Mehl. Für Kekse braucht sie 2 1/4 Tassen Mehl. Sie hat 4 Tassen Mehl. Das reicht für beides.",
                False, D,
                info=f"Falsch. {w['text']} Emma braucht {T(w['wert'])} Tassen. Das ist mehr als 4."))
    # D10: frei, Finn
    richtig = W(M("1 1/5")) + Fraction(2, 5)
    assert richtig == 1 + Fraction(3, 5) and W(M("1 1/5")) - Fraction(2, 5) == Fraction(4, 5)
    t.append(frei("Finn soll ? − 2/5 = 1 1/5 lösen. Er rechnet: ? = 1 1/5 − 2/5 = 4/5. Hat Finn recht? Begründe.",
                  f"Nein. Minus macht man mit Plus rückgängig. Richtig ist: ? = 1 1/5 + 2/5 = {T(richtig)}. "
                  f"Probe: {T(richtig)} − 2/5 = 1 1/5. Bei Finns Zahl stimmt die Probe nicht: 4/5 − 2/5 = 2/5, nicht 1 1/5.",
                  ["Antwort: Nein. Finn hätte addieren müssen (Minus wird durch Plus rückgängig gemacht).",
                   f"Richtiges Ergebnis: {T(richtig)}, am besten mit Probe."],
                  2, D))
    return t


# ---------------------------------------------------------------- Block E: Klassenarbeits-Mix

def bl_e():
    t = []
    # E1
    items = [("3 2/7", "1 3/7"), ("2 5/12", "1 11/12"), ("6", "2 7/10")]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    assert [T(weg_getrennt(*x)["wert"]) for x in items] == ["4 5/7", "4 1/3", "8 7/10"]
    t.append(luecke(f"Berechne. {FORM_AUTO}", "\n".join(zeilen), E, wortbank=False,
                    info=" ".join(infos), lesen=[T_GEMISCHT, T_UEBERTRAG]))
    # E2
    items = [("1 3/4", "2 1/5"), ("4 3/8", "2 5/6"), ("1 3/10", "2 1/6")]
    zeilen, infos, hns = [], [], []
    for i, (x, y) in enumerate(items):
        w = weg_getrennt(x, y)
        hns.append(w["hn"])
        zeilen.append(f"{abc(i)} {x} + {y} = {LW(w['wert'])}")
        infos.append(f"{abc(i)} {w['text']}")
    assert hns == [20, 24, 30]
    t.append(luecke(f"Berechne. {FORM_AUTO}", "\n".join(zeilen), E, wortbank=False,
                    tipp=f"Die Hauptnenner der Bruchteile sind a) {hns[0]}, b) {hns[1]} und c) {hns[2]}.",
                    info=" ".join(infos), lesen=[T_GEMISCHT, T_UEBERTRAG]))
    # E3: mc
    w = weg_getrennt("1 7/8", "2 1/4")
    falsch = ["3 1/8", "3 8/12", "4 3/8"]
    assert T(w["wert"]) == "4 1/8" and w["hn"] == 8
    mc_falsch_pruefen(w["wert"], falsch)
    t.append(mc("Was ergibt 1 7/8 + 2 1/4?", T(w["wert"]), falsch, E,
                info=f"{w['text']} Bei 3 1/8 wurde das Ganze vergessen. Bei 3 8/12 wurden die Nenner addiert.",
                lesen=T_UEBERTRAG))
    # E4: Sachaufgabe Liter
    w = weg_getrennt("2 1/2", "1 3/5")
    assert w["hn"] == 10 and w["wert"] == 4 + Fraction(1, 10)
    t.append(luecke(f"Leonie gießt Blumen. Im Garten braucht sie 2 1/2 l Wasser. Auf dem Balkon braucht sie 1 3/5 l. Wie viel Wasser braucht sie insgesamt? {FORM_AUTO}",
                    f"Leonie braucht {LW(w['wert'])} l Wasser.", E, wortbank=False,
                    info=w["text"], lesen=T_SACH))
    # E5: über unechte Brüche
    w = weg_unecht("1 1/2", "2 1/8")
    assert w["u"] == [3, 17] and w["ue"] == [12, 17] and w["hn"] == 8 and w["wert"] == 3 + Fraction(5, 8)
    t.append(luecke(f"Rechne über unechte Brüche. {FORM_AUTO}",
                    f"1 1/2 + 2 1/8 = {L(3)}/2 + {L(17)}/8 = {L(12)}/8 + {L(17)}/8 = {LW(w['wert'])}", E, wortbank=False,
                    info=w["text"], lesen=T_UNECHT))
    # E6: Zahlenrätsel
    w = weg_getrennt("2 3/10", "1 3/5")
    assert w["wert"] - W(M("1 3/5")) == W(M("2 3/10")) and w["wert"] == 3 + Fraction(9, 10)
    t.append(luecke(f"Ich denke mir eine Zahl. Ich subtrahiere 1 3/5. Ich erhalte 2 3/10. Wie heißt meine Zahl? {FORM_AUTO}",
                    f"Meine Zahl ist {LW(w['wert'])}.", E, wortbank=False,
                    info=f"? − 1 3/5 = 2 3/10. Rückgängig mit Plus: ? = 2 3/10 + 1 3/5. {w['text']} Probe: {T(w['wert'])} − 1 6/10 = 2 3/10.",
                    lesen=T_SACH))
    # E7: tf wahr
    w = weg_getrennt("2 5/7", "3 4/7")
    assert T(w["wert"]) == "6 2/7"
    t.append(tf("2 5/7 + 3 4/7 = 6 2/7", True, E, info=f"Richtig. {w['text']}", lesen=T_UEBERTRAG))
    # E8: frei, Sara
    w = weg_getrennt("1 4/5", "2 2/3")
    assert T(w["wert"]) == "4 7/15" and w["hn"] == 15 and w["erw"] == [(1, 12, 15), (2, 10, 15)] and w["Z"] == 22
    t.append(frei("Sara rechnet: 1 4/5 + 2 2/3 = 3 6/8. Finde den Fehler. Rechne dann richtig.",
                  f"Sara hat bei den Bruchteilen die Zähler und die Nenner addiert: 4 + 2 = 6 und 5 + 3 = 8. Das ist falsch. "
                  f"Richtig: Bruchteile gleichnamig machen mit dem Hauptnenner 15. 1 4/5 = 1 12/15 und 2 2/3 = 2 10/15. "
                  f"Dann 3 22/15. Weil 22/15 = 1 7/15 ist, gibt man ein Ganzes weiter: {T(w['wert'])}.",
                  ["Fehler erkannt: Sara hat die Nenner addiert.", "Gleichnamig gemacht: 1 12/15 + 2 10/15.",
                   f"Übertrag richtig, Ergebnis {T(w['wert'])}."],
                  3, E, lesen=[T_GEMISCHT, T_UEBERTRAG]))
    # E9: reihenfolge nach Größe
    summen = [("1 1/3", "1 1/3"), ("2 1/4", "3/4"), ("1 3/5", "1 3/5"), ("2 3/4", "3/4")]
    werte = [weg_getrennt(*s)["wert"] for s in summen]
    assert werte == sorted(werte) and len(set(werte)) == 4
    t.append(reihenfolge("Rechne jede Summe aus. Ordne dann vom kleinsten zum größten Ergebnis.", [f"{x} + {y}" for x, y in summen], E,
                         tipp="Schreibe dir jedes Ergebnis auf, bevor du ordnest.",
                         info="Die Ergebnisse: " + "; ".join(f"{x} + {y} = {T(v)}" for (x, y), v in zip(summen, werte)) + ".",
                         lesen=[T_GEMISCHT, T_UEBERTRAG]))
    return t


def aufgaben():
    return bl_a() + bl_b() + bl_c() + bl_d() + bl_e()


def build():
    auf = aufgaben()
    assert 40 <= len(auf) <= 48, len(auf)
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), auf, hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: T_GEMISCHT, B: T_UEBERTRAG, C: T_UNECHT, D: T_SACH,
                  E: [T_GEMISCHT, T_UEBERTRAG, T_UNECHT, T_SACH]})
    for tk in p["aufgaben"]:
        if tk["abschnitt"] == E:
            assert "lesen" in tk, tk["frage"][:50]
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
