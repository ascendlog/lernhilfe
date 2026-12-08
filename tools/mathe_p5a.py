"""Mathe Teil 5a: Brüche addieren, gleichnamig und ungleichnamig (Mathearbeit 15.12.2026).

Gleichnamige Brüche addieren, das Ergebnis vollständig kürzen und als gemischte Zahl schreiben, ungleichnamige Brüche
über den Hauptnenner addieren (auch drei Summanden), typische Fehler (Nenner addiert) und Sachaufgaben mit Anteilen.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.

Eigene Helfer (nicht in mathe_lib): svg_balken (Bruchstreifen mit zwei Farben), svg_pizzen (Kreise mit zwei Farben),
fertig (Erklärtext Kürzen und Umwandeln), plus_weg (Rechenweg über den Hauptnenner), gleich_weg (gleichnamig addieren).
"""
from mathe_lib import *   # noqa: F401,F403
from mathe_lib import _svg, _label, _bruch_svg, _sektor   # noqa: F401

ID = "mathe-5a-addieren"
TITEL = "Mathe Teil 5a: Brüche addieren (gleichnamig und ungleichnamig)"
BESCHREIBUNG = ("Brüche mit gleichem und mit verschiedenem Nenner addieren, das Ergebnis vollständig kürzen und als gemischte Zahl schreiben. "
                "Mit Sachaufgaben und typischen Fehlern.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder: Ganze, Zähler, Nenner. "
           "Kürze jedes Ergebnis vollständig. Alle Aufgaben und Namen sind selbst ausgedacht. "
           "Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_GLEICH = "Gleichnamige Brüche addieren"
T_KUERZEN = "Ergebnis kürzen und umwandeln"
T_UNGLEICH = "Ungleichnamige Brüche addieren"
T_FEHLER = "Typische Fehler beim Addieren"

A = "A – Gleichnamige Brüche addieren"
B = "B – Ergebnis kürzen und umwandeln"
C = "C – Ungleichnamige Brüche addieren"
D = "D – Sachaufgaben und Fehler finden"
E = "E – Klassenarbeits-Mix"

FORM_KURZ = "Kürze vollständig."

# Fachwörter: richtige Schreibung plus typische LRS-Schreibungen (gleicher Laut, anderer Buchstabe). Groß/klein egal (App).
VARIANTEN_GLEICHNAMIG = ["gleichnamig", "gleichnamige", "gleichnamige Brüche", "gleich namig", "gleich-namig",
                         "gleichnahmig", "gleichnahmige", "gleichnamick", "gleichnamich", "gleichnamik", "gleichnamieg",
                         "gleichnammig", "glaichnamig", "gleichnamig Brüche"]
VARIANTEN_HAUPTNENNER = ["Hauptnenner", "der Hauptnenner", "Haupt-Nenner", "Haupt Nenner", "Hauptnener", "Hauptnänner",
                         "Hauptnennr", "Hauptnenna", "Haubtnenner", "Haubtnener", "Hauptnehner", "Hauptnennner", "Hautnenner"]


# ---------------------------------------------------------------- eigene Helfer

def fr(z, n):
    return f"{z}/{n}"


def fertig(z, n):
    """Rohes Ergebnis z/n nach dem Addieren -> Erklärung bis zur Endform (vollständig gekürzt, größer als 1 als gemischte Zahl,
    ganze Zahl als Zahl). Beispiel: fertig(9, 6) -> '9/6 = 3/2 (gekürzt durch 3) = 1 1/2 (3 : 2 = 1 Rest 1)'."""
    f = Fraction(z, n)
    if f.denominator == 1:
        return f"{fr(z, n)} = {f.numerator} ({z} : {n} = {f.numerator})"
    s = fr(z, n)
    g = ggt(z, n)
    if g > 1:
        s += f" = {fr(f.numerator, f.denominator)} (gekürzt durch {g})"
    if f > 1:
        G, r = divmod(f.numerator, f.denominator)
        s += f" = {T(f)} ({f.numerator} : {f.denominator} = {G} Rest {r})"
    return s


def ist_fertig(z, n):
    """Ist z/n schon die Endform (echter, vollständig gekürzter Bruch)?"""
    return ggt(z, n) == 1 and z < n


def gleich_weg(zaehler, n):
    """Gleichnamig addieren: Text und Wert. zaehler: Liste der Zähler, n: gemeinsamer Nenner."""
    s = sum(zaehler)
    f = sum((Fraction(z, n) for z in zaehler), Fraction(0))
    assert Fraction(s, n) == f
    text = f"Zähler addieren: {' + '.join(map(str, zaehler))} = {s}. Der Nenner {n} bleibt: {fr(s, n)}."
    if not ist_fertig(s, n):
        text += f" Dann {fertig(s, n)}."
    return text, f


def plus_weg(*br):
    """Rechenweg für eine Summe von Brüchen br = (z, n), ... über den Hauptnenner.
    Gibt (Hauptnenner, erweiterte Zähler, Wert, Text) zurück."""
    hn = hauptnenner(*(n for _, n in br))
    zs, teile = [], []
    for z, n in br:
        k = hn // n
        zs.append(z * k)
        teile.append(f"{fr(z, n)} bleibt" if k == 1 else f"{fr(z, n)} = {fr(z * k, hn)} (erweitert mit {k})")
    roh = sum(zs)
    f = sum((Fraction(z, n) for z, n in br), Fraction(0))
    assert Fraction(roh, hn) == f
    if all(n == hn for _, n in br):
        text = "Gleicher Nenner: " + " + ".join(fr(z, hn) for z in zs) + f" = {fr(roh, hn)}."
    else:
        text = (f"Hauptnenner {hn}. " + ", ".join(teile) + ". "
                + " + ".join(fr(z, hn) for z in zs) + f" = {fr(roh, hn)}.")
    if not ist_fertig(roh, hn):
        text += f" Dann {fertig(roh, hn)}."
    return hn, zs, f, text


def summe(*br):
    return sum((Fraction(z, n) for z, n in br), Fraction(0))


def svg_balken(zeilen, breite=520):
    """Bruchstreifen untereinander; jedes Ganze ist gleich lang.
    zeilen: [(n, [(k, farbe), ...], links, vor)] oder mit 5. Eintrag ganze (Anzahl Ganze nebeneinander, Standard 1).
    n: Teile je Ganzes; die Teile werden der Reihe nach gefärbt (k Teile je Farbe), der Rest bleibt weiß.
    links: (z, n) für einen gestapelten Bruch, ein Text oder None. vor: '+', '=' oder '' (Zeichen ganz links)."""
    x0, h, abst, luecke_x = 110, 40, 70, 16
    maxg = max((z[4] if len(z) > 4 else 1) for z in zeilen)
    W = x0 + maxg * breite + (maxg - 1) * luecke_x + 20
    g = []
    for i, z in enumerate(zeilen):
        n, seg, links, vor = z[:4]
        ganze = z[4] if len(z) > 4 else 1
        y = 20 + i * abst
        w = breite / n
        farben = [f for k, f in seg for _ in range(k)]
        assert len(farben) <= n * ganze, z
        for gi in range(ganze):
            xg = x0 + gi * (breite + luecke_x)
            for j in range(n):
                idx = gi * n + j
                fill = farben[idx] if idx < len(farben) else "#ffffff"
                g.append(f'<rect x="{xg + j * w:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>')
        if isinstance(links, tuple):
            g.append(_bruch_svg(66, y + h / 2 - 2, links[0], links[1], size=22))
        elif links:
            g.append(_label(66, y + h / 2 + 9, links, size=24, weight="bold"))
        if vor:
            g.append(_label(18, y + h / 2 + 10, vor, size=30, weight="bold"))
    return _svg(W, 24 + len(zeilen) * abst, "".join(g))


def svg_pizzen(reihen, r=46):
    """Reihen von Kreisen („Pizzen“), jeder Kreis ein Ganzes. reihen: [(links, [(n, [(k, farbe), ...]), ...])].
    Jeder Kreis hat n gleich große Stücke, die der Reihe nach gefärbt werden (k Stücke je Farbe). links: Text oder None."""
    x0 = 150 if any(l for l, _ in reihen) else 16
    abst = 2 * r + 18
    hz = 2 * r + 22
    maxk = max(len(k) for _, k in reihen)
    W = x0 + maxk * abst + 6
    g = []
    for i, (links, kreise) in enumerate(reihen):
        cy = 14 + r + i * hz
        if links:
            g.append(_label(x0 - 18, cy + 9, links, anchor="end", size=24, weight="bold"))
        for j, (n, seg) in enumerate(kreise):
            cx = x0 + r + j * abst
            farben = [f for k, f in seg for _ in range(k)]
            assert len(farben) <= n, (n, seg)
            if n == 1:
                g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{farben[0] if farben else "#fff"}" stroke="#222" stroke-width="2"/>')
            else:
                for s in range(n):
                    g.append(_sektor(cx, cy, r, 360 * s / n, 360 * (s + 1) / n, farben[s] if s < len(farben) else "#ffffff"))
    return _svg(W, 18 + len(reihen) * hz, "".join(g))


def abc(i):
    return "abcd"[i] + ")"


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    # Beispiele, im Code geprüft
    assert Fraction(2, 8) + Fraction(3, 8) == Fraction(5, 8)
    assert Fraction(1, 9) + Fraction(2, 9) + Fraction(4, 9) == Fraction(7, 9)
    assert Fraction(1, 10) + Fraction(3, 10) == Fraction(4, 10) == Fraction(2, 5)
    assert Fraction(5, 6) + Fraction(4, 6) == Fraction(9, 6) == Fraction(3, 2) == 1 + Fraction(1, 2)
    assert Fraction(3, 7) + Fraction(4, 7) == 1
    hn, zs, f, _ = plus_weg((1, 3), (1, 4))
    assert hn == 12 and zs == [4, 3] and f == Fraction(7, 12)
    hn2, zs2, f2, _ = plus_weg((3, 4), (5, 8))
    assert hn2 == 8 and zs2 == [6, 5] and f2 == 1 + Fraction(3, 8)
    assert hauptnenner(4, 6) == 12 and 4 * 6 == 24
    assert Fraction(1, 2) + Fraction(1, 2) == 1 and Fraction(1, 3) + Fraction(1, 6) == Fraction(1, 2)
    assert Fraction(2, 9) < Fraction(1, 2) < Fraction(1, 2) + Fraction(1, 7) and hauptnenner(4, 10) == 20
    return [
        lb(T_GLEICH,
           "Zwei Brüche heißen **gleichnamig**, wenn sie den gleichen **Nenner** haben. Dann sind alle Stücke gleich groß. "
           "Du kannst die Stücke einfach zusammenzählen.\n\n"
           "Beispiel: 2/8 + 3/8. Das sind 2 Achtel und 3 Achtel. Zusammen sind es 5 Achtel. Also gilt 2/8 + 3/8 = 5/8. "
           "Im Bild sind 2 Achtel blau und 3 Achtel orange.\n\n"
           "Die Regel: Du addierst nur die **Zähler**. Der Nenner bleibt gleich. Der Nenner sagt nur, wie groß die Stücke sind. "
           "Beim Zusammenzählen werden die Stücke nicht kleiner. Es ist wie bei Äpfeln: 2 Äpfel + 3 Äpfel = 5 Äpfel. "
           "Genauso gilt: 2 Achtel + 3 Achtel = 5 Achtel.\n\n"
           f"Bei drei Brüchen geht es genauso: 1/9 + 2/9 + 4/9 = {fr(1 + 2 + 4, 9)}, denn 1 + 2 + 4 = {1 + 2 + 4}.",
           merke="Gleicher Nenner: Du addierst die Zähler, der Nenner bleibt gleich.",
           bild=svg_balken([(8, [(2, BLAU)], (2, 8), ""), (8, [(3, ORANGE)], (3, 8), "+"),
                            (8, [(2, BLAU), (3, ORANGE)], (5, 8), "=")]),
           bildAlt="Drei gleich lange Streifen in Achteln. Oben 2 Achtel blau, in der Mitte 3 Achtel orange, unten 2 Achtel blau und 3 Achtel orange, zusammen 5/8."),
        lb(T_KUERZEN,
           "Nach dem Addieren bist du noch nicht ganz fertig. Stelle dir zwei Fragen.\n\n"
           "- Kann ich kürzen? Dann kürze **vollständig**.\n"
           "- Ist das Ergebnis größer als 1? Dann schreibe es als **gemischte Zahl**.\n\n"
           f"Beispiel 1: 1/10 + 3/10 = 4/10. Zähler und Nenner kann man durch 2 teilen. Also 4/10 = {T(Fraction(4, 10))}.\n\n"
           "Beispiel 2: 5/6 + 4/6 = 9/6. Das ist ein **unechter Bruch**: Der Zähler ist größer als der Nenner. "
           "Erst kürzen: 9/6 = 3/2 (durch 3). Dann umwandeln: 3 : 2 = 1 Rest 1. Also 3/2 = 1 1/2. "
           "Du kannst auch erst umwandeln: 9/6 = 1 3/6 = 1 1/2. Im Bild siehst du: 9 Sechstel füllen ein Ganzes und die Hälfte vom zweiten.\n\n"
           "Eine gemischte Zahl besteht aus Ganzen und einem Bruch. 2 3/4 liest man ‚zwei drei Viertel‘ und meint 2 + 3/4.\n\n"
           "Beispiel 3: 3/7 + 4/7 = 7/7 = 1. Zähler und Nenner sind gleich. Das ist genau ein Ganzes.",
           merke="Am Ende immer vollständig kürzen und ein Ergebnis größer als 1 als gemischte Zahl schreiben.",
           bild=svg_balken([(6, [(5, BLAU)], (5, 6), "", 1), (6, [(4, ORANGE)], (4, 6), "+", 1),
                            (6, [(5, BLAU), (4, ORANGE)], (9, 6), "=", 2)], breite=300),
           bildAlt="Streifen in Sechsteln: 5/6 blau, darunter 4/6 orange. Unten zwei Ganze nebeneinander: Das erste ist ganz gefärbt, vom zweiten die Hälfte. Zusammen 9/6 = 1 1/2."),
        lb(T_UNGLEICH,
           "Bei **ungleichnamigen** Brüchen sind die Nenner verschieden. Dann sind die Stücke verschieden groß. "
           "Ein Drittel und ein Viertel kann man nicht einfach zusammenzählen. Du machst die Brüche zuerst gleichnamig.\n\n"
           "So gehst du vor:\n\n"
           "- Suche den **Hauptnenner**. Das ist die kleinste Zahl, in die beide Nenner passen.\n"
           "- **Erweitere** beide Brüche auf den Hauptnenner.\n"
           "- Addiere die Zähler. Der Nenner bleibt.\n"
           "- Kürze vollständig. Ist das Ergebnis größer als 1, schreibe es als gemischte Zahl.\n\n"
           f"Beispiel: 1/3 + 1/4. Die Vielfachen von 4 sind 4, 8, 12. Die 3 passt in 12. Der Hauptnenner ist {hn}. "
           f"1/3 = {fr(zs[0], hn)} (erweitert mit 4) und 1/4 = {fr(zs[1], hn)} (erweitert mit 3). Dann {fr(zs[0], hn)} + {fr(zs[1], hn)} = {T(f)}.\n\n"
           f"Passt ein Nenner in den anderen, ist der größere Nenner schon der Hauptnenner: 3/4 + 5/8 = {fr(zs2[0], hn2)} + {fr(zs2[1], hn2)} = {fr(sum(zs2), hn2)} = {T(f2)}.\n\n"
           f"Ein gemeinsamer Nenner geht immer: Du multiplizierst die Nenner. Bei 1/4 + 1/10 geht also 4 · 10 = {4 * 10}. "
           f"Der Hauptnenner ist aber {hauptnenner(4, 10)}. Mit dem Hauptnenner bleiben die Zahlen kleiner.",
           merke="Verschiedene Nenner: Erst auf den Hauptnenner erweitern, dann die Zähler addieren.",
           bild=svg_balken([(3, [(1, BLAU)], (1, 3), ""), (4, [(1, ORANGE)], (1, 4), "+"),
                            (12, [(4, BLAU), (3, ORANGE)], (7, 12), "=")]),
           bildAlt="Drei gleich lange Streifen. Oben 1/3 blau, in der Mitte 1/4 orange. Unten ein Streifen in Zwölfteln: 4 Zwölftel blau und 3 Zwölftel orange, zusammen 7/12."),
        lb(T_FEHLER,
           "Diese Fehler passieren oft. Wenn du sie kennst, kannst du sie vermeiden.\n\n"
           "- Nenner addiert: 1/2 + 1/2 = 2/4 ist falsch. Zwei halbe Pizzen sind eine ganze Pizza. Richtig ist 1/2 + 1/2 = 2/2 = 1.\n"
           "- Nicht gleichnamig gemacht: 1/3 + 1/6 = 2/6 ist falsch. Erst 1/3 = 2/6, dann 2/6 + 1/6 = 3/6 = 1/2.\n"
           "- Nur den Nenner erweitert: 1/3 = 1/6 ist falsch. Zähler und Nenner werden mit derselben Zahl multipliziert.\n"
           "- Nicht gekürzt: 3/6 ist richtig gerechnet, aber noch nicht fertig. Vollständig gekürzt ist es 1/2.\n"
           "- Unechten Bruch stehen gelassen: 7/4 schreibst du als 1 3/4.\n\n"
           "So prüfst du dein Ergebnis: Die Summe muss größer sein als jeder der beiden Brüche. "
           "Bei 1/2 + 1/7 = 2/9 stimmt das nicht, denn 2/9 ist kleiner als 1/2. Also ist ein Fehler drin.\n\n"
           "Ein schneller Überschlag mit 1/2: Sind beide Brüche größer als 1/2, ist die Summe größer als 1. "
           "Sind beide kleiner als 1/2, ist die Summe kleiner als 1.",
           merke="Nenner werden nie addiert: Der Nenner zeigt nur, wie groß die Stücke sind.",
           bild=svg_pizzen([("1/2 + 1/2", [(2, [(1, BLAU)]), (2, [(1, ORANGE)])]),
                            ("= 1", [(2, [(1, BLAU), (1, ORANGE)])])]),
           bildAlt="Oben zwei Pizzen, von jeder ist die Hälfte gefärbt. Unten eine ganze Pizza: Die beiden Hälften ergeben zusammen 1 Ganzes."),
    ]


# ---------------------------------------------------------------- Block A: gleichnamig addieren

def bl_a():
    t = []
    # A1: Streifen ablesen
    z1, z2, n = 4, 5, 10
    s = z1 + z2
    assert ist_fertig(s, n)
    t.append(luecke("Der Streifen ist ein Ganzes. Blau ist der erste Bruch, orange der zweite. Zähle die Teile. Schreibe die Rechnung auf.",
                    f"{L(z1, n)} + {L(z2, n)} = {L(s, n)}", A, wortbank=False,
                    bild=svg_balken([(n, [(z1, BLAU), (z2, ORANGE)], None, "")]),
                    bildAlt="Ein Streifen aus gleich großen Teilen. Einige Teile sind blau, einige orange, der Rest ist weiß. Wie viele es sind, siehst du im Bild.",
                    info=f"Der Streifen hat {n} gleich große Teile, also Zehntel. Blau sind {z1} Teile ({fr(z1, n)}), orange sind {z2} Teile ({fr(z2, n)}). "
                         f"Zusammen sind es {z1} + {z2} = {s} Teile: {fr(z1, n)} + {fr(z2, n)} = {fr(s, n)}."))
    # A2: mc
    z1, z2, n = 1, 7, 9
    r = Fraction(z1 + z2, n)
    falsch = [fr(z1 + z2, n + n), fr(z1 * z2, n * n), fr(z1 + z2, n * n)]
    mc_falsch_pruefen(r, falsch)
    t.append(mc(f"Was ergibt {fr(z1, n)} + {fr(z2, n)}?", fr(z1 + z2, n), falsch, A,
                info=f"Gleicher Nenner: Du addierst nur die Zähler, {z1} + {z2} = {z1 + z2}. Der Nenner {n} bleibt. Ergebnis {fr(z1 + z2, n)}. "
                     f"{fr(z1 + z2, n + n)} ist falsch, weil dort auch die Nenner addiert wurden."))
    # A3: drei Aufgaben
    items = [(1, 3, 5), (2, 4, 7), (3, 5, 11)]
    zeilen, infos = [], []
    for i, (a, b, n) in enumerate(items):
        assert ist_fertig(a + b, n)
        zeilen.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {L(a + b, n)}")
        infos.append(f"{abc(i)} {a} + {b} = {a + b}, also {fr(a + b, n)}")
    t.append(luecke(f"Addiere. {FORM_KURZ}", "\n".join(zeilen), A, wortbank=False,
                    info="Zähler addieren, Nenner bleibt: " + "; ".join(infos) + ". Kürzen kann man hier nicht."))
    # A4: Fachbegriff
    t.append(kurz("Wie nennt man Brüche mit gleichem Nenner? Schreibe das Fachwort.", VARIANTEN_GLEICHNAMIG, A,
                  info="Brüche mit gleichem Nenner heißen gleichnamig, zum Beispiel 3/8 und 5/8. Brüche mit verschiedenen Nennern heißen ungleichnamig."))
    # A5: tf falsch
    z1, z2, n = 3, 2, 7
    assert Fraction(z1 + z2, n + n) != Fraction(z1, n) + Fraction(z2, n)
    t.append(tf(f"{fr(z1, n)} + {fr(z2, n)} = {fr(z1 + z2, n + n)}", False, A,
                info=f"Falsch. Der Nenner bleibt gleich: {fr(z1, n)} + {fr(z2, n)} = {fr(z1 + z2, n)}. Die Nenner werden nie addiert."))
    # A6: zuordnen
    paare = [((1, 9), (4, 9)), ((1, 7), (5, 7)), ((2, 5), (2, 5)), ((4, 11), (5, 11))]
    pz = []
    for (a, n), (b, _) in paare:
        assert ist_fertig(a + b, n)
        pz.append((f"{fr(a, n)} + {fr(b, n)}", fr(a + b, n)))
    extra = [fr(1 + 4, 9 + 9), fr(4 + 5, 11 + 11)]
    werte_links = [summe(a, b) for a, b in paare]
    assert len({r for _, r in pz}) == len(pz) and all(wert(x) not in werte_links for x in extra)
    t.append(zuordnen("Ordne jeder Aufgabe das Ergebnis zu.", pz, A, extra=extra,
                      info="Zähler addieren, Nenner bleibt: " + "; ".join(f"{l} = {r}" for l, r in pz) + ". "
                           f"{extra[0]} und {extra[1]} passen nicht. Dort wurden die Nenner addiert."))
    # A7: fehlende Zahl
    zeilen, infos = [], []
    # a) Zähler des zweiten Bruchs, b) Zähler des ersten Bruchs, c) Nenner des zweiten Bruchs
    a1, n, ziel = 1, 8, 7
    a2 = ziel - a1
    assert Fraction(a1, n) + Fraction(a2, n) == Fraction(ziel, n)
    zeilen.append(f"a) {fr(a1, n)} + {L(a2)}/{n} = {fr(ziel, n)}")
    infos.append(f"a) {ziel} − {a1} = {a2}")
    b2, n, ziel = 6, 11, 10
    b1 = ziel - b2
    assert Fraction(b1, n) + Fraction(b2, n) == Fraction(ziel, n)
    zeilen.append(f"b) {L(b1)}/{n} + {fr(b2, n)} = {fr(ziel, n)}")
    infos.append(f"b) {ziel} − {b2} = {b1}")
    c1, c2, n, ziel = 1, 4, 6, 5
    assert Fraction(c1, n) + Fraction(c2, n) == Fraction(ziel, n)
    zeilen.append(f"c) {fr(c1, n)} + {c2}/{L(n)} = {fr(ziel, n)}")
    infos.append(f"c) Der Nenner bleibt beim Addieren gleich, also fehlt die {n}: {fr(c1, n)} + {fr(c2, n)} = {fr(ziel, n)}")
    t.append(luecke("Welche Zahl fehlt? Ergänze.", "\n".join(zeilen), A, wortbank=False,
                    tipp="Vergleiche mit dem Ergebnis rechts vom Gleichheitszeichen. Was fehlt noch?",
                    info="; ".join(infos) + "."))
    # A8: mc mit Pizza
    k1, k2, n = 2, 3, 6
    falsch = [fr(k1, n) + " + " + fr(k1 + k2, n), fr(k1, n) + " + " + fr(k2 + 1, n), fr(k2, n) + " + " + fr(k2, n)]
    richtig = fr(k1, n) + " + " + fr(k2, n)
    assert richtig not in falsch and falsch[0] == "2/6 + 5/6"
    t.append(mc("Welche Rechnung passt zum Bild? Blau ist der erste Bruch, orange der zweite.", richtig, falsch, A,
                bild=svg_pizzen([(None, [(n, [(k1, BLAU), (k2, ORANGE)])])], r=80),
                bildAlt="Eine Pizza in gleich große Stücke geteilt. Einige Stücke sind blau, einige orange, der Rest ist weiß. Wie viele es sind, siehst du im Bild.",
                info=f"Die Pizza hat {n} gleich große Stücke, also Sechstel. Blau sind {k1} Stücke, orange {k2}. "
                     f"Die Rechnung ist {richtig} = {fr(k1 + k2, n)}. Bei {falsch[0]} wurden alle gefärbten Stücke als zweiter Bruch gezählt."))
    # A9: tf wahr
    z1, z2, n = 5, 6, 12
    assert ist_fertig(z1 + z2, n)
    t.append(tf(f"Bei {fr(z1, n)} + {fr(z2, n)} bleibt der Nenner {n}.", True, A,
                info=f"Richtig. Gleicher Nenner: Der Nenner bleibt. {fr(z1, n)} + {fr(z2, n)} = {fr(z1 + z2, n)}."))
    return t


# ---------------------------------------------------------------- Block B: kürzen und umwandeln

def bl_b():
    t = []
    # B1: kürzen mit Zwischenschritt
    items = [(1, 3, 6), (3, 5, 10), (7, 5, 20)]
    zeilen, infos = [], []
    for i, (a, b, n) in enumerate(items):
        s = a + b
        f = Fraction(s, n)
        assert ggt(s, n) > 1 and f < 1
        zeilen.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {L(s)}/{n} = {LW(f)}")
        infos.append(f"{abc(i)} {fertig(s, n)}")
    t.append(luecke("Addiere. Kürze dann vollständig.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Suche die größte Zahl, durch die du Zähler und Nenner teilen kannst.",
                    info="Erst die Zähler addieren, dann kürzen: " + "; ".join(infos) + "."))
    # B2: zuordnen unecht -> gemischt
    paare = [(14, 10), (15, 9), (14, 8), (10, 4)]
    pz = [(fr(z, n), T(Fraction(z, n))) for z, n in paare]
    extra = ["1 1/4", "2 1/4"]
    links = [Fraction(z, n) for z, n in paare]
    assert len(set(links)) == len(links) and len({r for _, r in pz}) == len(pz)
    assert all(wert(x) not in links for x in extra)
    t.append(zuordnen("Das sind Ergebnisse von Plus-Aufgaben. Ordne jedem Bruch die gemischte Zahl zu.",
                      pz, B, extra=extra,
                      tipp="Kürze zuerst. Teile dann den Zähler durch den Nenner.",
                      info="; ".join(fertig(z, n) for z, n in paare) + "."))
    # B3: größer als 1 ohne Kürzen
    items = [(4, 3, 5), (5, 6, 7), (7, 6, 8)]
    zeilen, infos = [], []
    for i, (a, b, n) in enumerate(items):
        s = a + b
        f = Fraction(s, n)
        assert f > 1 and ggt(s, n) == 1
        zeilen.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {L(s)}/{n} = {LW(f)}")
        infos.append(f"{abc(i)} {fertig(s, n)}")
    t.append(luecke("Addiere. Das Ergebnis ist größer als 1. Schreibe es zuerst als unechten Bruch und dann als gemischte Zahl.",
                    "\n".join(zeilen), B, wortbank=False,
                    info="Zähler durch Nenner teilen: Das Ergebnis sind die Ganzen, der Rest ist der neue Zähler. " + "; ".join(infos) + "."))
    # B4: kürzen und umwandeln
    items = [(5, 5, 6), (7, 11, 12), (9, 3, 10)]
    zeilen, infos = [], []
    for i, (a, b, n) in enumerate(items):
        s = a + b
        f = Fraction(s, n)
        assert f > 1 and ggt(s, n) > 1 and f.denominator > 1
        zeilen.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {LW(f)}")
        infos.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {fertig(s, n)}")
    t.append(luecke(f"Addiere. {FORM_AUTO}", "\n".join(zeilen), B, wortbank=False,
                    tipp="Erst kürzen, dann umwandeln. Andersherum geht es auch.",
                    info="; ".join(infos) + "."))
    # B5: natürliche Zahlen
    items = [(4, 5, 9), (7, 5, 6), (5, 7, 4)]
    zeilen, infos = [], []
    for i, (a, b, n) in enumerate(items):
        s = a + b
        f = Fraction(s, n)
        assert f.denominator == 1
        zeilen.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {LW(f)}")
        infos.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {fertig(s, n)}")
    t.append(luecke("Addiere. Hier kommt jedes Mal eine natürliche Zahl heraus. Schreibe nur diese Zahl.", "\n".join(zeilen), B, wortbank=False,
                    info="Geht die Division ohne Rest auf, ist das Ergebnis eine natürliche Zahl: " + "; ".join(infos) + "."))
    # B6: mc mehrere richtige
    ziel = Fraction(3, 4)
    richtig = [((5, 12), (4, 12)), ((2, 8), (4, 8))]
    falsch = [((2, 8), (1, 8)), ((1, 6), (5, 6)), ((2, 6), (2, 6))]
    assert all(summe(*x) == ziel for x in richtig) and all(summe(*x) != ziel for x in falsch)
    txt = lambda x: f"{fr(*x[0])} + {fr(*x[1])}"   # noqa: E731
    t.append(mc("Welche Summen ergeben vollständig gekürzt 3/4? Es können mehrere richtig sein.",
                [txt(x) for x in richtig], [txt(x) for x in falsch], B,
                info="; ".join(f"{txt(x)} = {fertig(x[0][0] + x[1][0], x[0][1])}" for x in richtig + falsch) + ". Nur die ersten beiden ergeben 3/4."))
    # B7: tf falsch
    a, b, n = 3, 5, 14
    assert ggt(a + b, n) > 1
    t.append(tf(f"{fr(a, n)} + {fr(b, n)} = {fr(a + b, n)}. Dieses Ergebnis ist schon vollständig gekürzt.", False, B,
                info=f"Falsch. Die Rechnung stimmt, aber man kann noch kürzen: {fertig(a + b, n)}."))
    # B8: Kürzungszahl
    a, b, n = 7, 5, 18
    k = ggt(a + b, n)
    assert k == 6
    t.append(kurz_zahl(f"Lena rechnet {fr(a, n)} + {fr(b, n)} = {fr(a + b, n)}. Durch welche Zahl kann sie in einem Schritt vollständig kürzen?", k, B,
                       tipp="Suche die größte Zahl, die in den Zähler und in den Nenner passt.",
                       info=f"Die größte Zahl, die {a + b} und {n} teilt, ist {k}. {a + b} : {k} = {(a + b) // k} und {n} : {k} = {n // k}. Also {fr(a + b, n)} = {T(Fraction(a + b, n))}."))
    # B9: reihenfolge
    a, b, n = 7, 9, 10
    s = a + b
    g = ggt(s, n)
    f = Fraction(s, n)
    schritte = [f"Zähler addieren: {a} + {b} = {s}", f"Nenner {n} bleibt: {fr(s, n)}",
                f"Kürzen durch {g}: {fr(s // g, n // g)}", f"Umwandeln: {T(f)}"]
    assert g > 1 and f > 1 and len(set(schritte)) == 4 and (s // g) % (n // g) and ggt(s // g, n // g) == 1
    t.append(reihenfolge(f"Bringe die Rechenschritte für {fr(a, n)} + {fr(b, n)} in die richtige Reihenfolge.", schritte, B,
                         info=f"Erst addieren: {fr(a, n)} + {fr(b, n)} = {fr(s, n)}. Dann {fertig(s, n)}."))
    # B10: drei Summanden mit Kürzen
    zs, n = [1, 4, 7], 15
    s = sum(zs)
    f = Fraction(s, n)
    assert ggt(s, n) > 1 and f < 1
    text, _ = gleich_weg(zs, n)
    t.append(luecke("Addiere alle drei Brüche. Kürze dann vollständig.",
                    " + ".join(fr(z, n) for z in zs) + f" = {L(s)}/{n} = {LW(f)}", B, wortbank=False,
                    info=text))
    return t


# ---------------------------------------------------------------- Block C: ungleichnamig addieren

def bl_c():
    t = []
    # C1: Hauptnenner
    n1, n2 = 6, 9
    hn = hauptnenner(n1, n2)
    assert hn == 18
    t.append(kurz_zahl(f"Wie heißt der Hauptnenner von 1/{n1} und 1/{n2}?", hn, C,
                       tipp="Zähle die Vielfachen des größeren Nenners auf. Prüfe bei jeder Zahl, ob der andere Nenner hineinpasst.",
                       info=f"Vielfache von {n2}: {n2}, {2 * n2}, … Die {n1} passt nicht in {n2}, aber in {2 * n2} ({2 * n2} : {n1} = {2 * n2 // n1}). Der Hauptnenner ist {hn}."))
    # C2: Bild 2/3 + 1/4
    hn, zs, f, text = plus_weg((2, 3), (1, 4))
    assert hn == 12 and ist_fertig(sum(zs), hn)
    t.append(luecke(f"Die Streifen sind gleich lang. Der untere Streifen ist in 12 Teile geteilt. Wie viele Zwölftel sind 2/3? Wie viele Zwölftel sind 1/4? Rechne dann. {FORM_KURZ}",
                    f"2/3 + 1/4 = {L(zs[0])}/12 + {L(zs[1])}/12 = {LW(f)}", C, wortbank=False,
                    bild=svg_balken([(3, [(2, BLAU)], (2, 3), ""), (4, [(1, ORANGE)], (1, 4), "+"), (12, [], "?", "")]),
                    bildAlt="Drei gleich lange Streifen. Oben 2/3 blau, in der Mitte 1/4 orange. Unten ein leerer Streifen in 12 gleich großen Teilen zum Abzählen.",
                    tipp="Schau, bis wohin das Blau reicht. Zähle darunter die Zwölftel ab. Mache es mit dem Orange genauso.",
                    info=text))
    # C3: Hauptnenner zuordnen
    paare = [(5, 3), (3, 9), (5, 6), (4, 12), (6, 8)]
    zaehler = [(3, 1), (1, 5), (2, 1), (1, 7), (1, 3)]
    pz = []
    for (n1, n2), (z1, z2) in zip(paare, zaehler):
        pz.append((f"{fr(z1, n1)} und {fr(z2, n2)}", str(hauptnenner(n1, n2))))
    assert [r for _, r in pz] == ["15", "9", "30", "12", "24"]
    extra = ["16"]
    assert all(int(extra[0]) % n1 or int(extra[0]) % n2 for n1, n2 in paare)   # 16 ist für kein Paar ein gemeinsamer Nenner
    t.append(zuordnen("Ordne jedem Bruchpaar den Hauptnenner zu.", pz, C, extra=extra,
                      tipp="Passt ein Nenner in den anderen, ist der größere Nenner der Hauptnenner.",
                      info="; ".join(f"{l}: Hauptnenner {r}" for l, r in pz) + ". In 16 passen nie beide Nenner."))
    # C4: Fachbegriff
    t.append(kurz("Wie heißt der kleinste gemeinsame Nenner von zwei Brüchen? Schreibe das Fachwort.", VARIANTEN_HAUPTNENNER, C,
                  info="Der kleinste gemeinsame Nenner heißt Hauptnenner. Bei 1/4 und 1/10 ist er 20."))
    # C5: mc 1/2 + 1/3
    hn, zs, f, text = plus_weg((1, 4), (1, 5))
    falsch = [fr(2, 9), fr(2, 20), fr(1, 20)]
    mc_falsch_pruefen(f, falsch)
    assert f == Fraction(9, 20) and Fraction(2, 9) < Fraction(1, 4)
    t.append(mc("Was ergibt 1/4 + 1/5?", T(f), falsch, C,
                info=text + " 2/9 ist falsch: Dort wurden die Nenner addiert. 2/9 ist sogar kleiner als 1/4."))
    # C6: ein Nenner passt in den anderen
    items = [((1, 5), (1, 10), 0), ((2, 3), (1, 9), 0), ((7, 10), (1, 5), 1)]
    zeilen, infos = [], []
    for i, (x, y, welcher) in enumerate(items):
        hn, zs, f, text = plus_weg(x, y)
        assert hn == max(x[1], y[1]) and ist_fertig(sum(zs), hn)
        if welcher == 0:
            zeilen.append(f"{abc(i)} {fr(*x)} + {fr(*y)} = {L(zs[0])}/{hn} + {fr(zs[1], hn)} = {LW(f)}")
        else:
            zeilen.append(f"{abc(i)} {fr(*x)} + {fr(*y)} = {fr(zs[0], hn)} + {L(zs[1])}/{hn} = {LW(f)}")
        infos.append(f"{abc(i)} {text}")
    t.append(luecke(f"Ein Nenner passt in den anderen. Erweitere nur einen Bruch. Addiere dann. {FORM_KURZ}", "\n".join(zeilen), C, wortbank=False,
                    info=" ".join(infos)))
    # C7: Hauptnenner 20
    hn, zs, f, text = plus_weg((3, 4), (1, 10))
    assert hn == 20 and ist_fertig(sum(zs), hn)
    t.append(luecke(f"Erweitere beide Brüche auf den Hauptnenner {hn}. Addiere dann. {FORM_KURZ}",
                    f"3/4 + 1/10 = {L(zs[0])}/{hn} + {L(zs[1])}/{hn} = {LW(f)}", C, wortbank=False,
                    info=text))
    # C8: Hauptnenner 15
    hn, zs, f, text = plus_weg((2, 3), (1, 5))
    assert hn == 15 and ist_fertig(sum(zs), hn)
    t.append(luecke(f"Der Hauptnenner ist {hn}. Erweitere und addiere. {FORM_KURZ}",
                    f"2/3 + 1/5 = {L(zs[0])}/{hn} + {L(zs[1])}/{hn} = {LW(f)}", C, wortbank=False,
                    info=text))
    # C9: Ergebnis größer als 1
    hn, zs, f, text = plus_weg((7, 8), (1, 3))
    assert hn == 24 and f > 1 and ggt(sum(zs), hn) == 1
    t.append(luecke(f"Erweitere auf den Hauptnenner {hn} und addiere. Schreibe das Ergebnis dann als gemischte Zahl.",
                    f"7/8 + 1/3 = {L(zs[0])}/{hn} + {L(zs[1])}/{hn} = {L(sum(zs))}/{hn} = {LW(f)}", C, wortbank=False,
                    info=text))
    # C10: Ergebnis kürzen
    hn, zs, f, text = plus_weg((1, 6), (1, 10))
    assert hn == 30 and ggt(sum(zs), hn) > 1 and f < 1
    t.append(luecke(f"Der Hauptnenner ist {hn}. Addiere. {FORM_KURZ}",
                    f"1/6 + 1/10 = {L(zs[0])}/{hn} + {L(zs[1])}/{hn} = {L(sum(zs))}/{hn} = {LW(f)}", C, wortbank=False,
                    tipp="Nach dem Addieren sind Zähler und Nenner beide gerade.",
                    info=text))
    # C11: ohne Zwischenschritte
    items = [((2, 5), (3, 4)), ((5, 6), (1, 9)), ((3, 8), (5, 12))]
    zeilen, infos, hns = [], [], []
    for i, (x, y) in enumerate(items):
        hn, zs, f, text = plus_weg(x, y)
        hns.append(hn)
        zeilen.append(f"{abc(i)} {fr(*x)} + {fr(*y)} = {LW(f)}")
        infos.append(f"{abc(i)} {text}")
    assert hns == [20, 18, 24]
    t.append(luecke(f"Addiere. {FORM_AUTO}", "\n".join(zeilen), C, wortbank=False,
                    tipp=f"Die Hauptnenner sind a) {hns[0]}, b) {hns[1]} und c) {hns[2]}.",
                    info=" ".join(infos)))
    return t


# ---------------------------------------------------------------- Block D: Sachaufgaben und Fehler

def bl_d():
    t = []
    # D1: frei, Nenner addiert
    hn, zs, f, text = plus_weg((1, 2), (1, 5))
    assert f == Fraction(7, 10) and Fraction(2, 7) < Fraction(1, 2)
    t.append(frei("Tim rechnet: 1/2 + 1/5 = 2/7. Erkläre seinen Fehler. Rechne dann richtig.",
                  f"Tim hat die Zähler addiert und auch die Nenner addiert. Die Nenner darf man nicht addieren. "
                  f"Man muss die Brüche zuerst gleichnamig machen. Der Hauptnenner ist {hn}. "
                  f"1/2 = {fr(zs[0], hn)} und 1/5 = {fr(zs[1], hn)}. Dann {fr(zs[0], hn)} + {fr(zs[1], hn)} = {T(f)}. "
                  "Man sieht auch so, dass 2/7 falsch ist: 2/7 ist kleiner als 1/2.",
                  ["Fehler erkannt: Tim hat die Nenner addiert. Das ist nicht erlaubt.",
                   f"Gleichnamig gemacht mit dem Nenner {hn}: {fr(zs[0], hn)} + {fr(zs[1], hn)}.",
                   f"Richtiges Ergebnis: {T(f)}."],
                  3, D, lesen=T_FEHLER))
    # D2: mc Fehler
    hn, zs, f, text = plus_weg((1, 8), (2, 3))
    assert Fraction(1 + 2, 8 + 3) != f and ggt(3, 11) == 1 and hn == 24
    t.append(mc("Ben rechnet: 1/8 + 2/3 = 3/11. Welcher Fehler ist passiert?",
                "Er hat die Nenner addiert.",
                ["Er hat falsch gekürzt.", "Er hat falsch erweitert.", "Er hat alles richtig gemacht."], D,
                info=f"Ben hat 1 + 2 = 3 und 8 + 3 = 11 gerechnet. Die Nenner darf man nicht addieren. Richtig: {text}",
                lesen=T_FEHLER))
    # D3: tf wahr
    assert Fraction(1, 2) + Fraction(1, 7) == Fraction(9, 14) and Fraction(2, 9) < Fraction(1, 2)
    t.append(tf("Zwei Brüche sind größer als 0. Dann ist ihre Summe größer als jeder der beiden.", True, D,
                info="Richtig. Du legst ja etwas dazu. Darum kann 1/2 + 1/7 = 2/9 nicht stimmen: 2/9 ist kleiner als 1/2. "
                     "Richtig ist 1/2 + 1/7 = 9/14.",
                lesen=T_FEHLER))
    # D4: Buch
    hn, zs, f, text = plus_weg((3, 10), (2, 5))
    assert f == Fraction(7, 10)
    t.append(luecke(f"Emma liest ein Buch. Am Montag liest sie 3/10 des Buches. Am Dienstag liest sie 2/5 des Buches. "
                    f"Welchen Anteil hat sie an beiden Tagen zusammen gelesen? {FORM_KURZ}",
                    f"Emma hat {LW(f)} des Buches gelesen.", D, wortbank=False,
                    info=f"Zusammen heißt: addieren. 3/10 + 2/5. {text}", lesen=T_UNGLEICH))
    # D5: Garten
    hn, zs, f, text = plus_weg((1, 4), (1, 12))
    assert f == Fraction(1, 3)
    t.append(luecke(f"Im Garten von Familie Berg ist 1/4 Rasen. 1/12 ist ein Beet. Welcher Anteil des Gartens ist Rasen und Beet zusammen? {FORM_KURZ}",
                    f"Zusammen: {LW(f)} des Gartens", D, wortbank=False,
                    info=f"1/4 + 1/12. {text}", lesen=T_UNGLEICH))
    # D6: Liter
    hn, zs, f, text = plus_weg((5, 8), (1, 2))
    assert f == Fraction(9, 8)
    t.append(luecke(f"Noah trinkt am Vormittag 5/8 l Wasser. Am Nachmittag trinkt er 1/2 l. Wie viel trinkt er zusammen? {FORM_AUTO}",
                    f"Noah trinkt {LW(f)} l.", D, wortbank=False,
                    info=f"5/8 l + 1/2 l. {text} Noah trinkt {T(f)} l.", lesen=T_UNGLEICH))
    # D7: drei Summanden
    hn, zs, f, text = plus_weg((1, 6), (1, 4), (1, 12))
    assert hn == 12 and f == Fraction(1, 2)
    t.append(luecke(f"In Lenas Klasse kommt 1/6 der Kinder mit dem Bus. 1/4 kommt mit dem Rad. 1/12 kommt zu Fuß. "
                    f"Welcher Anteil der Klasse ist das zusammen? {FORM_KURZ}",
                    f"Zusammen: {LW(f)} der Klasse", D, wortbank=False,
                    tipp="Der größte Nenner ist schon der Hauptnenner.",
                    info=f"1/6 + 1/4 + 1/12. {text}", lesen=T_UNGLEICH))
    # D8: fehlende Zahl, ungleichnamig
    zeilen, infos = [], []
    # a) 1/2 + ?/10 = 4/5
    x = (Fraction(4, 5) - Fraction(1, 2)) * 10
    assert x.denominator == 1
    zeilen.append(f"a) 1/2 + {L(int(x))}/10 = 4/5")
    infos.append(f"a) 1/2 = 5/10 und 4/5 = 8/10. Es fehlen 8/10 − 5/10 = {fr(int(x), 10)}")
    # b) 1/3 + ?/12 = 3/4
    x = (Fraction(3, 4) - Fraction(1, 3)) * 12
    assert x == 5
    zeilen.append(f"b) 1/3 + {L(int(x))}/12 = 3/4")
    infos.append(f"b) 1/3 = 4/12 und 3/4 = 9/12. Es fehlen 9/12 − 4/12 = {fr(int(x), 12)}")
    # c) ?/5 + 1/10 = 7/10
    x = (Fraction(7, 10) - Fraction(1, 10)) * 5
    assert x.denominator == 1
    zeilen.append(f"c) {L(int(x))}/5 + 1/10 = 7/10")
    infos.append(f"c) 7/10 − 1/10 = 6/10, und 6/10 = {fr(int(x), 5)}")
    t.append(luecke("Welche Zahl fehlt? Mache zuerst gleichnamig.", "\n".join(zeilen), D, wortbank=False,
                    tipp="Schreibe alle Brüche mit dem größten Nenner der Zeile. Wie viele Teile fehlen dann?",
                    info="; ".join(infos) + ".", lesen=T_UNGLEICH))
    # D9: Überschlag, mc mehrere richtige
    richtig = [((5, 8), (2, 3)), ((3, 5), (4, 7))]
    falsch = [((2, 7), (1, 3)), ((3, 7), (1, 2)), ((3, 8), (4, 9))]
    assert all(summe(*x) > 1 for x in richtig) and all(summe(*x) < 1 for x in falsch)
    txt = lambda x: f"{fr(*x[0])} + {fr(*x[1])}"   # noqa: E731
    t.append(mc("Welche Summen sind größer als 1? Es können mehrere richtig sein.",
                [txt(x) for x in richtig], [txt(x) for x in falsch], D,
                tipp="Vergleiche jeden Bruch mit 1/2.",
                info="5/8 und 2/3 sind beide größer als 1/2: zusammen mehr als 1. 3/5 und 4/7 sind auch beide größer als 1/2. "
                     "2/7, 1/3, 3/8 und 4/9 sind kleiner als 1/2. 3/7 + 1/2 ist auch kleiner als 1, weil 3/7 kleiner als 1/2 ist. "
                     f"Genau: 5/8 + 2/3 = {T(summe(*richtig[0]))} und 3/5 + 4/7 = {T(summe(*richtig[1]))}.",
                lesen=T_FEHLER))
    return t


# ---------------------------------------------------------------- Block E: Klassenarbeits-Mix

def bl_e():
    t = []
    # E1: gleichnamig gemischt
    items = [(5, 6, 13), (4, 6, 15), (4, 8, 9)]
    zeilen, infos = [], []
    for i, (a, b, n) in enumerate(items):
        f = Fraction(a + b, n)
        zeilen.append(f"{abc(i)} {fr(a, n)} + {fr(b, n)} = {LW(f)}")
        infos.append(f"{abc(i)} {fertig(a + b, n)}" + (" (schon fertig)" if ist_fertig(a + b, n) else ""))
    assert [ist_fertig(a + b, n) for a, b, n in items] == [True, False, False] and Fraction(12, 9) > 1
    t.append(luecke(f"Berechne. {FORM_AUTO}", "\n".join(zeilen), E, wortbank=False,
                    info="Zähler addieren, Nenner bleibt: " + "; ".join(infos) + ".", lesen=[T_GLEICH, T_KUERZEN]))
    # E2: ungleichnamig gemischt
    items = [((1, 5), (3, 10)), ((5, 8), (1, 6)), ((4, 5), (1, 2))]
    zeilen, infos = [], []
    for i, (x, y) in enumerate(items):
        hn, zs, f, text = plus_weg(x, y)
        zeilen.append(f"{abc(i)} {fr(*x)} + {fr(*y)} = {LW(f)}")
        infos.append(f"{abc(i)} {text}")
    assert [plus_weg(*x)[2] for x in items] == [Fraction(1, 2), Fraction(19, 24), Fraction(13, 10)]
    t.append(luecke(f"Berechne. {FORM_AUTO}", "\n".join(zeilen), E, wortbank=False,
                    tipp="Mache zuerst gleichnamig. Suche dafür den Hauptnenner.",
                    info=" ".join(infos), lesen=[T_UNGLEICH, T_KUERZEN]))
    # E3: Kuchen
    hn, zs, f, text = plus_weg((2, 5), (1, 3))
    assert hn == 15 and f == Fraction(11, 15)
    t.append(luecke(f"Paul isst 2/5 eines Kuchens. Sara isst 1/3 desselben Kuchens. Welchen Anteil essen beide zusammen? {FORM_KURZ}",
                    f"Beide essen {LW(f)} des Kuchens.", E, wortbank=False,
                    info=f"2/5 + 1/3. {text}", lesen=T_UNGLEICH))
    # E4: mc welche Rechnung ist richtig
    hn, zs, f, text = plus_weg((3, 4), (1, 8))
    falsch_w = [(3 + 1, 4 + 8), (3 + 1, 8), (zs[0] + zs[1], hn + hn)]
    assert falsch_w == [(4, 12), (4, 8), (7, 16)]
    mc_falsch_pruefen(f, [fr(*x) for x in falsch_w])
    t.append(mc("Welche Rechnung ist richtig?", f"3/4 + 1/8 = {T(f)}", [f"3/4 + 1/8 = {fr(*x)}" for x in falsch_w], E,
                info=f"{text} Bei 4/12 wurden die Nenner addiert. Bei 4/8 wurde nur der Nenner von 3/4 erweitert (3/8 statt 6/8). "
                     "Bei 7/16 wurde richtig erweitert, aber dann wurden auch die Nenner addiert.",
                lesen=[T_UNGLEICH, T_FEHLER]))
    # E5: tf wahr
    hn, zs, f, text = plus_weg((2, 3), (1, 12))
    assert f == Fraction(3, 4) and hn == 12
    t.append(tf("2/3 + 1/12 = 3/4", True, E, info=f"Richtig. {text}", lesen=T_UNGLEICH))
    # E6: Hauptnenner und Rechnung
    hn, zs, f, text = plus_weg((5, 6), (4, 9))
    assert hn == 18 and f > 1
    t.append(luecke(f"Finde den Hauptnenner. Rechne dann. {FORM_AUTO}",
                    f"Hauptnenner: {L(hn)}\n5/6 + 4/9 = {L(zs[0])}/{hn} + {L(zs[1])}/{hn} = {LW(f)}", E, wortbank=False,
                    info=text, lesen=T_UNGLEICH))
    # E7: Klavier, drei Summanden
    hn, zs, f, text = plus_weg((1, 2), (3, 4), (1, 4))
    assert f == Fraction(3, 2)
    t.append(luecke(f"Finn übt Klavier. Am Montag übt er 1/2 h, am Dienstag 3/4 h und am Mittwoch 1/4 h. Wie viele Stunden übt er zusammen? {FORM_AUTO}",
                    f"Finn übt {LW(f)} h.", E, wortbank=False,
                    info=f"1/2 + 3/4 + 1/4. {text} Finn übt {T(f)} Stunden.", lesen=[T_UNGLEICH, T_KUERZEN]))
    # E8: frei, Max
    assert Fraction(3, 8) + Fraction(3, 8) == Fraction(3, 4) and Fraction(6, 16) == Fraction(3, 8)
    t.append(frei("Max rechnet: 3/8 + 3/8 = 6/16. Hat Max recht? Begründe.",
                  "Nein. Max hat die Nenner addiert. Bei gleichem Nenner bleibt der Nenner gleich: 3/8 + 3/8 = 6/8 = 3/4. "
                  "Man sieht den Fehler auch so: 6/16 ist gekürzt 3/8. Dann wäre die Summe so groß wie ein Summand. Das kann nicht sein.",
                  ["Antwort: Nein, Max hat die Nenner addiert.", "Richtig gerechnet: 3/8 + 3/8 = 6/8 = 3/4."],
                  2, E, lesen=[T_GLEICH, T_FEHLER]))
    # E9: zuordnen gemischt
    aufg = [((1, 4), (5, 8)), ((5, 6), (1, 3)), ((1, 2), (1, 6)), ((3, 10), (7, 10))]
    pz = [(f"{fr(*x)} + {fr(*y)}", T(summe(x, y))) for x, y in aufg]
    extra = [fr(1 + 1, 2 + 6), fr(3 + 7, 10 + 10)]
    links = [summe(x, y) for x, y in aufg]
    assert [r for _, r in pz] == ["7/8", "1 1/6", "2/3", "1"] and extra == ["2/8", "10/20"]
    assert len(set(links)) == 4 and all(wert(x) not in links for x in extra)
    t.append(zuordnen("Ordne jeder Aufgabe das Ergebnis zu. Die Ergebnisse sind vollständig gekürzt.", pz, E, extra=extra,
                      info=" ".join(f"{l}: {plus_weg(*a)[3]}" for (l, _), a in zip(pz, aufg))
                           + f" {extra[0]} und {extra[1]} passen nicht: Dort wurden die Nenner addiert.",
                      lesen=[T_GLEICH, T_UNGLEICH, T_KUERZEN]))
    return t


def aufgaben():
    return bl_a() + bl_b() + bl_c() + bl_d() + bl_e()


def build():
    auf = aufgaben()
    assert 40 <= len(auf) <= 48, len(auf)
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), auf, hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: T_GLEICH, B: T_KUERZEN, C: T_UNGLEICH, D: [T_UNGLEICH, T_FEHLER],
                  E: [T_GLEICH, T_KUERZEN, T_UNGLEICH, T_FEHLER]})
    for tk in p["aufgaben"]:
        if tk["abschnitt"] == E:
            assert "lesen" in tk, tk["frage"][:50]
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
