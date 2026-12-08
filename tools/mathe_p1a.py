"""Mathe Teil 1a: Grundbegriffe und Anteile ablesen (Mathearbeit 15.12.2026). Fachbegriffe rund um Brüche, Anteile an Kreisen,
Rechtecken, Streifen und Rastern ablesen und markieren, was zum Ganzen fehlt, mehrere Ganze als gemischte Zahl und als unechter Bruch.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.

Eigene Zeichenhilfen (nicht in mathe_lib): svg_sechseck, svg_dreieck, svg_raster_reihe, svg_ungleich, svg_bruch_begriffe;
eigene Aufgabenhilfe: mc_bild (Auswahl A, B, C … zu einem Bild, Buchstaben in fester Reihenfolge).
"""
import math

from mathe_lib import *                                   # noqa: F401,F403
from mathe_lib import _svg, _label, _arrow, _bruch_svg, _sektor   # noqa: F401  Zeichenhilfen

ID = "mathe-1a-grundbegriffe-anteile"
TITEL = "Mathe Teil 1a: Grundbegriffe und Anteile ablesen"
BESCHREIBUNG = ("Fachbegriffe rund um Brüche (Zähler, Nenner, Bruchstrich, erweitern, kürzen, gleichnamig, Hauptnenner …) erklären und verwenden. "
                "Anteile an Kreisen, Rechtecken, Streifen und Rastern ablesen, angeben, was zum Ganzen fehlt, und mehrere Ganze als gemischte Zahl und als unechten Bruch aufschreiben.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder. "
           "Beim Ablesen gilt: Nenner = Zahl aller gleich großen Teile, Zähler = Zahl der gefärbten Teile. "
           "Alle Aufgaben und Namen sind selbst ausgedacht. Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_BRUCH = "Was ist ein Bruch? Zähler, Nenner, Bruchstrich"
T_BEGRIFFE = "Die wichtigsten Fachbegriffe"
T_ABLESEN = "Anteile ablesen"
T_FEHLT = "Was fehlt zum Ganzen?"
T_MEHRERE = "Mehrere Ganze: Anteile größer als 1"
T_FEHLER = "Typische Fehler beim Ablesen"

A = "A – Fachbegriffe"
B = "B – Anteile ablesen und markieren"
C = "C – Was fehlt zum Ganzen?"
D = "D – Mehrere Ganze"
E = "E – Klassenarbeits-Mix"


def fr(z, n):
    return f"{z}/{n}"


def fehlt(z, n):
    """Was zum Ganzen fehlt: (n − z, n). Muss vollständig gekürzt sein, damit die Lücke eindeutig ist."""
    assert 0 < z < n and ist_voll(n - z, n), (z, n)
    assert Fraction(z, n) + Fraction(n - z, n) == 1
    return n - z, n


def mc_bild(frage, richtig, buchstaben, abschnitt, **kw):
    """Auswahl zu einem Bild mit Figuren A, B, C …: Antworten in fester Reihenfolge (nicht gemischt). richtig: Buchstabe oder Liste."""
    rl = [richtig] if isinstance(richtig, str) else list(richtig)
    assert all(x in buchstaben for x in rl)
    falsch = [b for b in buchstaben if b not in rl]
    t = mc(frage, rl[0] if len(rl) == 1 else rl, falsch, abschnitt, mischen=False, **kw)
    t["antworten"] = list(buchstaben)
    t["richtig"] = buchstaben.index(rl[0]) if len(rl) == 1 else [buchstaben.index(x) for x in rl]
    return t


# ------------------------------------------------------------------ eigene Zeichnungen

def _menge(gefaerbt):
    return set(range(gefaerbt)) if isinstance(gefaerbt, int) else set(gefaerbt)


def svg_sechseck(gefaerbt, r=95):
    """Regelmäßiges Sechseck aus 6 gleich großen Dreiecken (Mitte bis Ecken). gefaerbt: Zahl k (die ersten k, oben beginnend) oder Menge 0..5."""
    gef = _menge(gefaerbt)
    cx, cy = r + 20, r * math.sqrt(3) / 2 + 20
    ecken = [(cx + r * math.cos(math.radians(-120 + 60 * i)), cy + r * math.sin(math.radians(-120 + 60 * i))) for i in range(6)]
    g = []
    for i in range(6):
        (x1, y1), (x2, y2) = ecken[i], ecken[(i + 1) % 6]
        fill = BLAU if i in gef else "#ffffff"
        g.append(f'<polygon points="{cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="{fill}" stroke="#222" stroke-width="2.5"/>')
    return _svg(round(2 * r + 40), round(r * math.sqrt(3) + 40), "".join(g))


def svg_dreieck(reihen, gefaerbt, s=80):
    """Großes gleichseitiges Dreieck aus reihen² gleich großen Dreiecken. Nummern Reihe für Reihe von oben, in jeder Reihe von links."""
    gef = _menge(gefaerbt)
    h = s * math.sqrt(3) / 2
    W, H = reihen * s + 40, reihen * h + 40
    tx, ty = W / 2, 20
    g, idx = [], 0
    for r_ in range(reihen):
        y0, y1 = ty + r_ * h, ty + (r_ + 1) * h
        for j in range(2 * r_ + 1):
            k = j // 2
            x = tx + (k - r_ / 2) * s
            if j % 2 == 0:   # Spitze oben
                pts = [(x, y0), (x - s / 2, y1), (x + s / 2, y1)]
            else:            # Spitze unten
                pts = [(x, y0), (x + s, y0), (x + s / 2, y1)]
            fill = BLAU if idx in gef else "#ffffff"
            g.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}" stroke="#222" stroke-width="2"/>')
            idx += 1
    assert idx == reihen ** 2 and all(0 <= x < idx for x in gef)
    return _svg(round(W), round(H), "".join(g))


def svg_raster_reihe(figuren, buchstaben, zelle=34):
    """Mehrere Kästchen-Rechtecke nebeneinander, darunter Buchstaben. figuren: [(zeilen, spalten, gefaerbt)]."""
    maxh = max(z for z, _, _ in figuren) * zelle
    x, g = 20, []
    for (zeilen, spalten, gef), b in zip(figuren, buchstaben):
        gef = _menge(gef)
        assert all(0 <= i < zeilen * spalten for i in gef)
        for r_ in range(zeilen):
            for c in range(spalten):
                fill = BLAU if r_ * spalten + c in gef else "#ffffff"
                g.append(f'<rect x="{x + c * zelle}" y="{20 + r_ * zelle}" width="{zelle}" height="{zelle}" fill="{fill}" stroke="#222" stroke-width="2"/>')
        g.append(_label(x + spalten * zelle / 2, 20 + maxh + 36, b, size=24, weight="bold"))
        x += spalten * zelle + 50
    return _svg(x - 30, maxh + 70, "".join(g))


def svg_ungleich(breiten, gefaerbt, breite=480, hoehe=90):
    """Rechteck, in verschieden große Teile geteilt (Breiten im Verhältnis `breiten`); Teile mit Nummer in gefaerbt sind blau."""
    gef = _menge(gefaerbt)
    summe, x, g = sum(breiten), 20.0, []
    for i, b in enumerate(breiten):
        w = breite * b / summe
        fill = BLAU if i in gef else "#ffffff"
        g.append(f'<rect x="{x:.1f}" y="20" width="{w:.1f}" height="{hoehe}" fill="{fill}" stroke="#222" stroke-width="2.5"/>')
        x += w
    return _svg(breite + 40, hoehe + 40, "".join(g))


def svg_bruch_begriffe(z=3, n=8):
    """Lernblatt-Bild: Pizza in n gleich große Stücke, z davon blau; daneben der Bruch mit den Namen Zähler, Bruchstrich, Nenner."""
    r, cx, cy = 85, 110, 110
    g = [_sektor(cx, cy, r, 360 * j / n, 360 * (j + 1) / n, BLAU if j < z else "#ffffff") for j in range(n)]
    xb, yb = 320, 112
    g.append(_bruch_svg(xb, yb, z, n, size=46))
    for y_text, y_ziel, wort in ((86, 84, "Zähler"), (118, yb, "Bruchstrich"), (154, 142, "Nenner")):
        g.append(_arrow(436, y_text - 8, 352, y_ziel, color=ORANGE, w=2.5))
        g.append(_label(444, y_text, wort, anchor="start", size=24, weight="bold", fill=ORANGE))
    return _svg(600, 225, "".join(g))


# ------------------------------------------------------------------ Lernblatt

def lernblatt():
    assert hauptnenner(4, 6) == 12 and erweitert(3, 4, 2) == (6, 8) and gekuerzt(6, 8, 2) == (3, 4)
    raster_lb = {0, 3, 5, 6, 10}
    assert len(raster_lb) == 5 and 3 * 4 - 5 == 7
    assert 12 // 4 * 3 == 9 and Fraction(9, 12) == Fraction(3, 4)
    assert fehlt(3, 8) == (5, 8) and fehlt(2, 5) == (3, 5) and fehlt(7, 10) == (3, 10) and fehlt(5, 12) == (7, 12)
    assert 2 * 4 + 3 == 11 and 2 + Fraction(3, 4) == Fraction(11, 4) and Fraction(11, 12) < 1
    return [
        lb(T_BRUCH,
           "Ein **Bruch** beschreibt einen Teil von einem Ganzen. Das Ganze kann eine Pizza sein, ein Rechteck oder ein Streifen. "
           "Zuerst teilt man das Ganze in **gleich große Teile**. Dann zählt man, wie viele Teile gemeint sind.\n\n"
           "Ein Bruch hat drei Teile:\n"
           "- **Zähler**: die Zahl über dem Bruchstrich. Er zählt, wie viele Teile gemeint sind.\n"
           "- **Bruchstrich**: der Strich in der Mitte. Er trennt Zähler und Nenner.\n"
           "- **Nenner**: die Zahl unter dem Bruchstrich. Er nennt, in wie viele gleich große Teile das Ganze geteilt ist.\n\n"
           "Beispiel: Die Pizza im Bild hat 8 gleich große Stücke. 3 Stücke sind blau. Das ist 3/8 der Pizza, man sagt „drei Achtel“. "
           "3 ist der Zähler, 8 ist der Nenner.\n\n"
           "Der Nenner gibt den Teilen ihren Namen: Halbe, Drittel, Viertel, Fünftel … Achtel, Zehntel, Zwölftel. Der Nenner ist nie 0.\n\n"
           "Den Bruchstrich kann man auch als „geteilt durch“ lesen: 3/4 = 3 : 4. Teilen sich 4 Kinder 3 Pizzen gerecht, bekommt jedes Kind 3/4 Pizza.\n\n"
           "In der App steht ein Bruch so: 3/8. Im Heft schreibst du den Zähler über den Strich und den Nenner darunter.",
           merke="Der Nenner sagt, in wie viele gleich große Teile das Ganze geteilt ist. Der Zähler sagt, wie viele Teile davon gemeint sind.",
           bild=svg_bruch_begriffe(3, 8),
           bildAlt="Links eine Pizza aus 8 gleich großen Stücken, 3 Stücke sind blau. Rechts der Bruch 3/8 mit Pfeilen: oben der Zähler 3, in der Mitte der Bruchstrich, unten der Nenner 8."),
        lb(T_BEGRIFFE,
           "Diese Wörter brauchst du in der ganzen Arbeit. Du sollst sie erklären und richtig verwenden können.\n\n"
           "- **echter Bruch**: Der Zähler ist kleiner als der Nenner. Der Bruch ist kleiner als 1, zum Beispiel 3/4.\n"
           "- **unechter Bruch**: Der Zähler ist größer als der Nenner. Der Bruch ist größer als 1, zum Beispiel 7/4.\n"
           "- **gemischte Zahl**: eine natürliche Zahl und ein echter Bruch zusammen, zum Beispiel 2 3/4.\n"
           "- **erweitern**: Zähler und Nenner mit derselben Zahl malnehmen. Diese Zahl heißt **Erweiterungszahl**. Beispiel: 3/4 = 6/8, die Erweiterungszahl ist 2.\n"
           "- **kürzen**: Zähler und Nenner durch dieselbe Zahl teilen. Diese Zahl heißt **Kürzungszahl**. Beispiel: 6/8 = 3/4, die Kürzungszahl ist 2.\n"
           "- **vollständig gekürzt**: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1, zum Beispiel 3/4.\n"
           "- **gleichnamig**: Die Brüche haben denselben Nenner (2/9 und 5/9). **ungleichnamig**: Die Nenner sind verschieden (2/3 und 3/5).\n"
           "- **Hauptnenner**: der kleinste gemeinsame Nenner. Für 1/4 und 1/6 ist es 12.\n\n"
           "Beim Erweitern und Kürzen bleibt der Wert gleich. Nur die Teile werden feiner oder gröber, wie im Bild.\n\n"
           "Brüche wie 4/4 oder 8/4 sind besondere Brüche: 4/4 stellt die natürliche Zahl 1 dar, 8/4 die natürliche Zahl 2.",
           merke="Erweitern heißt mal, kürzen heißt geteilt, immer bei Zähler und Nenner. Der Wert bleibt gleich.",
           bild=svg_streifen([(3, 4), (6, 8)]),
           bildAlt="Zwei gleich lange Streifen. Oben 3/4, unten 6/8. Bei beiden ist gleich viel blau."),
        lb(T_ABLESEN,
           "So liest du einen Anteil an einer Figur ab:\n\n"
           "- Prüfe zuerst: Sind alle Teile gleich groß? Nur dann darfst du zählen.\n"
           "- Zähle alle Teile. Das ist der **Nenner**.\n"
           "- Zähle die gefärbten Teile. Das ist der **Zähler**.\n\n"
           "Beispiel: Das Rechteck im Bild hat 3 Reihen mit je 4 Kästchen. Das sind 3 · 4 = 12 Kästchen. 5 Kästchen sind blau. "
           "Der blaue **Anteil** ist 5/12. Die anderen 7 Kästchen sind weiß. Der weiße Anteil ist 7/12.\n\n"
           "Es ist egal, wo die gefärbten Teile liegen. Sie müssen nicht nebeneinander liegen. Es zählt nur, wie viele es sind.\n\n"
           "Du kannst einen Anteil auch selbst markieren. Du sollst 3/4 von 12 Kästchen färben. Teile zuerst: 12 : 4 = 3. "
           "Ein Viertel sind 3 Kästchen. Drei Viertel sind 3 · 3 = 9 Kästchen.",
           merke="Nenner = Zahl aller gleich großen Teile, Zähler = Zahl der gefärbten Teile.",
           bild=svg_raster(3, 4, raster_lb),
           bildAlt="Ein Rechteck aus 3 Reihen mit je 4 Kästchen. 5 Kästchen sind blau, sie liegen verteilt. 7 Kästchen sind weiß."),
        lb(T_FEHLT,
           "Ein Ganzes besteht aus allen seinen Teilen. Bei Achteln sind das 8/8, bei Fünfteln 5/5. Darum gilt: 8/8 = 1 und 5/5 = 1.\n\n"
           "Im Bild ist 3/8 des Streifens blau. Bis zum ganzen Streifen fehlen die 5 weißen Teile. Es fehlen also 5/8.\n\n"
           "Die Regel: Der **Nenner bleibt gleich**. Der neue Zähler ist **Nenner minus Zähler**.\n"
           "Bei 3/8 rechnest du 8 − 3 = 5. Es fehlen 5/8.\n"
           "Probe: 3/8 und 5/8 sind zusammen 8/8, also ein Ganzes.\n\n"
           "Weitere Beispiele:\n\n"
           "- Bei 2/5 fehlen 3/5, denn 5 − 2 = 3.\n"
           "- Bei 7/10 fehlen 3/10, denn 10 − 7 = 3.\n"
           "- Bei 5/12 fehlen 7/12, denn 12 − 5 = 7.\n\n"
           "Im Bild siehst du es sofort: Der weiße Teil ist genau das, was zum Ganzen fehlt.",
           merke="Was zum Ganzen fehlt: Nenner minus Zähler rechnen, der Nenner bleibt gleich.",
           bild=svg_streifen([(3, 8)]),
           bildAlt="Ein Streifen aus 8 gleich großen Teilen. 3 Teile sind blau, 5 Teile sind weiß. Links steht 3/8."),
        lb(T_MEHRERE,
           "Manchmal reicht ein Ganzes nicht. Im Bild liegen 3 gleich große Pizzen. Jede ist in 4 Stücke geteilt. "
           "Zwei Pizzen sind ganz blau, von der dritten sind 3 Stücke blau.\n\n"
           "Das kannst du auf zwei Arten aufschreiben:\n\n"
           "- als **gemischte Zahl**: 2 ganze Pizzen und 3/4 Pizza, also 2 3/4 Pizzen.\n"
           "- als **unechter Bruch**: Zähle alle Viertel. 2 ganze Pizzen sind 2 · 4 = 8 Viertel. Dazu kommen 3 Viertel. Das sind 11 Viertel, also 11/4.\n\n"
           "2 3/4 liest man „zwei drei Viertel“ und meint 2 + 3/4. Beide Schreibweisen bedeuten dasselbe: 2 3/4 = 11/4.\n\n"
           "Achte auf den Nenner. Er sagt, in wie viele Stücke **eine** Pizza geteilt ist. "
           "Er ist nicht die Zahl aller Stücke auf dem Tisch. 11/12 wäre falsch, denn 11/12 ist weniger als eine Pizza.\n\n"
           "Beim Tippen: Die gemischte Zahl 2 3/4 hat drei Felder (2, 3 und 4). 23/4 wäre eine ganz andere Zahl.",
           merke="Bei mehreren Ganzen zählt der Nenner die Teile eines Ganzen. Für den unechten Bruch zählst du alle gefärbten Teile.",
           bild=svg_kreise([(4, 4), (4, 4), (4, 3)]),
           bildAlt="Drei gleich große Pizzen, jede in 4 Stücke geteilt. Die ersten beiden sind ganz blau, von der dritten sind 3 Stücke blau."),
        lb(T_FEHLER,
           "Diese Fehler passieren oft. Wenn du sie kennst, passieren sie dir nicht.\n\n"
           "- Die Teile sind nicht gleich groß. Dann darfst du nicht einfach zählen. Im Bild ist der blaue Teil nicht 1/3, sondern die Hälfte.\n"
           "- Der Nenner zählt nur die weißen Teile. Falsch! Der Nenner zählt alle Teile. Bei 3 blauen und 5 weißen Teilen ist der blaue Anteil 3/8, nicht 3/5.\n"
           "- Zähler und Nenner sind vertauscht. 3 von 8 Teilen sind 3/8, nicht 8/3.\n"
           "- Beim Fehlenden wird der Nenner verändert. Bei 3/8 fehlen 5/8, nicht 3/5.\n"
           "- Bei mehreren Pizzen ist der Nenner zu groß. Der Nenner zählt nur die Stücke einer Pizza.\n"
           "- Die gemischte Zahl wird falsch getippt. 2 3/4 sind drei Felder, nicht 23/4.",
           merke="Erst prüfen, ob alle Teile gleich groß sind. Dann zählen: alle Teile unten, gefärbte Teile oben.",
           bild=svg_ungleich([1, 1, 2], {2}),
           bildAlt="Ein Rechteck, in 3 Teile geteilt. Die beiden linken Teile sind schmal, der rechte Teil ist so breit wie beide zusammen. Der rechte Teil ist blau."),
    ]


# ------------------------------------------------------------------ Aufgaben

def block_a():
    t = []
    # A1: Fachwörter am Bruch (Wortbank)
    t.append(luecke("Ergänze die Fachwörter. Setze die Wörter ein.",
                    "Im Bruch 5/9 steht die 5 über dem Strich. Sie ist der {{Zähler}}.\n"
                    "Die 9 steht unter dem Strich. Sie ist der {{Nenner}}.\n"
                    "Der Strich in der Mitte heißt {{Bruchstrich}}.", A, extra=["Hauptnenner", "Ganzes"], lesen=T_BRUCH,
                    info="Oben steht der Zähler 5: Er zählt, wie viele Teile gemeint sind. Unten steht der Nenner 9: "
                         "Das Ganze ist in 9 gleich große Teile geteilt. Dazwischen steht der Bruchstrich."))
    # A2: Begriff -> Erklärung
    t.append(zuordnen("Was bedeutet das Wort? Ordne zu.",
                      [("Zähler", "zählt, wie viele Teile gemeint sind"),
                       ("Nenner", "nennt, in wie viele gleich große Teile das Ganze geteilt ist"),
                       ("Bruchstrich", "trennt Zähler und Nenner und bedeutet „geteilt durch“"),
                       ("Anteil", "der Bruch, der sagt, welcher Teil vom Ganzen gemeint ist")], A,
                      extra=["zählt nur die weißen Teile"], lesen=T_BRUCH,
                      info="Bei 3/4 von einer Pizza ist 3/4 der Anteil. Der Nenner 4 nennt die Stücke (Viertel), der Zähler 3 zählt, wie viele Stücke gemeint sind. "
                           "Der Bruchstrich trennt die beiden und bedeutet „geteilt durch“: 3/4 = 3 : 4. Kein Fachwort zählt nur die weißen Teile."))
    # A3: Fachwörter erweitern, kürzen, gleichnamig ...
    t.append(zuordnen("Welche Erklärung passt zu welchem Fachwort? Ordne zu.",
                      [("erweitern", "Zähler und Nenner mit derselben Zahl malnehmen"),
                       ("kürzen", "Zähler und Nenner durch dieselbe Zahl teilen"),
                       ("gleichnamig", "Die Brüche haben denselben Nenner."),
                       ("ungleichnamig", "Die Brüche haben verschiedene Nenner."),
                       ("Hauptnenner", "der kleinste gemeinsame Nenner")], A,
                      extra=["nur den Nenner mit einer Zahl malnehmen"], lesen=T_BEGRIFFE,
                      tipp="Denke an „gleicher Name“: Der Nenner gibt dem Bruch seinen Namen (Viertel, Achtel …).",
                      info="Erweitern: mal, kürzen: geteilt, beides immer bei Zähler und Nenner. Gleichnamig: gleicher Nenner (2/9 und 5/9), "
                           "ungleichnamig: verschiedene Nenner (1/2 und 1/3). Der Hauptnenner ist der kleinste gemeinsame Nenner. "
                           "Nur den Nenner zu ändern ist immer falsch, weil sich dann der Wert ändert."))
    # A4: Fachwort verwenden: Lea kürzt
    z2, n2 = gekuerzt(4, 10, 2)
    assert (z2, n2) == (2, 5)
    t.append(mc(f"Lea rechnet: 4/10 = {fr(z2, n2)}. Was hat sie gemacht?",
                "Sie hat gekürzt. Die Kürzungszahl ist 2.",
                ["Sie hat erweitert. Die Erweiterungszahl ist 2.", "Sie hat gekürzt. Die Kürzungszahl ist 5.", "Sie hat den Hauptnenner gesucht."], A,
                lesen=T_BEGRIFFE,
                info=f"Aus 4/10 wird {fr(z2, n2)}: Zähler und Nenner werden durch 2 geteilt (4 : 2 = {z2}, 10 : 2 = {n2}). "
                     "Teilen heißt kürzen, die 2 ist die Kürzungszahl. Der Wert bleibt gleich."))
    # A5: Erweiterungszahl und Kürzungszahl
    assert erweitert(5, 6, 4) == (20, 24) and gekuerzt(18, 24, 6) == (3, 4)
    t.append(luecke("Gib die Erweiterungszahl und die Kürzungszahl an.",
                    f"a) 5/6 = 20/24. Die Erweiterungszahl ist {L(4)}.\nb) 18/24 = 3/4. Die Kürzungszahl ist {L(6)}.", A, wortbank=False,
                    lesen=T_BEGRIFFE, tipp="Vergleiche die beiden Nenner. Wie oft passt der kleine Nenner in den großen?",
                    info="a) 20 : 5 = 4 und 24 : 6 = 4. Zähler und Nenner wurden mal 4 genommen, die Erweiterungszahl ist 4. "
                         "b) 18 : 3 = 6 und 24 : 4 = 6. Zähler und Nenner wurden durch 6 geteilt, die Kürzungszahl ist 6."))
    # A6: gleichnamig (mehrere richtig)
    richtig, falsch = ["2/7", "6/7"], ["4/9", "7/4", "8/14"]
    assert all(wert(x).denominator == 7 for x in richtig) and all(int(x.split("/")[1]) != 7 for x in falsch)
    assert wert("8/14") == Fraction(4, 7)
    t.append(mc("Welche Brüche sind gleichnamig mit 4/7? Es können mehrere Antworten richtig sein.", richtig, falsch, A, lesen=T_BEGRIFFE,
                info="Gleichnamig heißt: gleicher Nenner. 2/7 und 6/7 haben wie 4/7 den Nenner 7. 4/9 hat nur denselben Zähler. "
                     "7/4 ist vertauscht. 8/14 hat zwar denselben Wert wie 4/7, aber einen anderen Nenner."))
    # A7: echter Bruch (falsch)
    t.append(tf("Bei einem echten Bruch ist der Zähler größer als der Nenner.", False, A, lesen=T_BEGRIFFE,
                info="Falsch. Bei einem echten Bruch ist der Zähler kleiner als der Nenner, zum Beispiel 3/4. Der Bruch ist dann kleiner als 1. "
                     "Ist der Zähler größer als der Nenner (7/4), heißt der Bruch unechter Bruch."))
    # A8: Hauptnenner
    assert hauptnenner(2, 3) == 6 and 12 % 2 == 0 and 12 % 3 == 0 and 3 % 2 != 0
    t.append(mc("Welche Zahl ist der Hauptnenner von 1/2 und 1/3?", "6", ["5", "12", "3"], A, lesen=T_BEGRIFFE,
                tipp="Der Hauptnenner muss durch beide Nenner teilbar sein. Und er soll möglichst klein sein.",
                info="Der Hauptnenner ist der kleinste gemeinsame Nenner. Gemeinsame Nenner von 2 und 3 sind 6, 12, 18 … Der kleinste ist 6. "
                     "12 geht auch, ist aber nicht der kleinste. 5 ist falsch: Nenner addiert man nicht. 3 ist nicht durch 2 teilbar."))
    # A9: Bruchstrich = geteilt durch
    assert Fraction(5, 6) == Fraction(5) / 6 and Fraction(4, 5) == Fraction(4) / 5
    t.append(luecke("Pizzen werden gerecht verteilt. Wie viel Pizza bekommt jedes Kind? Schreibe als Bruch.",
                    f"a) 5 Pizzen für 6 Kinder: {L(5, 6)} Pizza\nb) 4 Pizzen für 5 Kinder: {L(4, 5)} Pizza", A, wortbank=False, lesen=T_BRUCH,
                    tipp="Denke daran, was der Bruchstrich bedeutet.",
                    info="Den Bruchstrich kann man als „geteilt durch“ lesen. a) 5 : 6 = 5/6. Jede Pizza wird in 6 Stücke geteilt, "
                         "jedes Kind bekommt von jeder Pizza 1 Stück, also 5 Sechstel. b) 4 : 5 = 4/5."))
    return t


def block_b():
    t = []
    alt_pizza = "Wie viele Stücke blau sind, siehst du im Bild."
    # B1: Pizza blau und weiß
    assert ist_voll(5, 7) and fehlt(5, 7) == (2, 7)
    t.append(luecke("Die Pizza ist in gleich große Stücke geteilt. Gib die Anteile als Bruch an.",
                    f"a) blau: {L(5, 7)}\nb) weiß: {L(2, 7)}", B, wortbank=False,
                    bild=svg_kreise([(7, 5)]), bildAlt="Eine runde Pizza, in gleich große Stücke geteilt. Einige Stücke sind blau, die anderen weiß. " + alt_pizza,
                    info="Die Pizza hat 7 gleich große Stücke, der Nenner ist 7. 5 Stücke sind blau: 5/7. 2 Stücke sind weiß: 2/7. "
                         "Zusammen sind es 7/7, also die ganze Pizza."))
    # B2: Raster, verteilt
    gef = {1, 2, 4, 7, 8, 11, 13}
    assert len(gef) == 7 and ist_voll(7, 15)
    t.append(luecke("Welcher Anteil des Rechtecks ist blau? Schreibe als Bruch.", f"blau: {L(7, 15)}", B, wortbank=False,
                    bild=svg_raster(3, 5, gef), bildAlt="Ein Rechteck aus Kästchen. Einige Kästchen sind blau, sie liegen verteilt. Wie viele es sind, siehst du im Bild.",
                    tipp="Zähle alle Kästchen geschickt: Reihen mal Kästchen pro Reihe.",
                    info="Das Rechteck hat 3 Reihen mit je 5 Kästchen, also 3 · 5 = 15 Kästchen. 7 davon sind blau. Der blaue Anteil ist 7/15. "
                         "Es ist egal, dass die blauen Kästchen verteilt liegen."))
    # B3: Sechseck
    assert ist_voll(5, 6) and fehlt(5, 6) == (1, 6)
    t.append(luecke("Das Sechseck besteht aus gleich großen Dreiecken. Welcher Anteil ist blau, welcher weiß?",
                    f"a) blau: {L(5, 6)}\nb) weiß: {L(1, 6)}", B, wortbank=False,
                    bild=svg_sechseck(5), bildAlt="Ein Sechseck aus gleich großen Dreiecken. Einige Dreiecke sind blau. Wie viele es sind, siehst du im Bild.",
                    info="Das Sechseck besteht aus 6 gleich großen Dreiecken. 5 sind blau: 5/6. 1 Dreieck ist weiß: 1/6."))
    # B4: Welches Bild zeigt 3/8?
    figs = [(8, 5), (11, 3), (8, 3), (4, 3)]
    assert [Fraction(k, n) == Fraction(3, 8) for n, k in figs] == [False, False, True, False]
    t.append(mc_bild("Welches Bild zeigt 3/8? Der blaue Teil soll 3/8 der Pizza sein.", "C", ["A", "B", "C", "D"], B,
                     bild=svg_kreise(figs, beschriftung=["A", "B", "C", "D"]),
                     bildAlt="Vier Pizzen A, B, C und D. Sie sind in verschieden viele gleich große Stücke geteilt. Einige Stücke sind blau.",
                     info="3/8 heißt: 8 gleich große Stücke, 3 davon blau. Das ist Bild C. Bei A sind 5 von 8 Stücken blau (5/8), nur der weiße Teil ist 3/8. "
                          "Bei B sind 3 von 11 Stücken blau (3/11). Bei D sind 3 von 4 Stücken blau (3/4)."))
    # B5: Welche Rechtecke zeigen 2/3? (mehrere richtig)
    figs = [(1, 3, 2), (2, 3, {0, 1, 3, 4}), (1, 5, 2), (1, 3, 1)]
    werte = [Fraction(len(_menge(g)), z * s) for z, s, g in figs]
    assert werte == [Fraction(2, 3), Fraction(2, 3), Fraction(2, 5), Fraction(1, 3)]
    t.append(mc_bild("In welchen Bildern ist 2/3 des Rechtecks blau? Es können mehrere Antworten richtig sein.", ["A", "B"], ["A", "B", "C", "D"], B,
                     bild=svg_raster_reihe(figs, ["A", "B", "C", "D"]),
                     bildAlt="Vier Rechtecke A, B, C und D aus gleich großen Kästchen. In jedem sind einige Kästchen blau.",
                     tipp="Zähle bei jedem Bild alle Kästchen und die blauen Kästchen.",
                     info="A: 2 von 3 Kästchen sind blau, also 2/3. B: 4 von 6 Kästchen sind blau. Jede Spalte ist ein Drittel, 2 von 3 Spalten sind blau. "
                          "Also ist auch hier 2/3 blau (4/6 = 2/3). C zeigt 2/5. D zeigt 1/3, dort ist nur der weiße Teil 2/3."))
    # B6: Anteil markieren: wie viele Kästchen?
    items = [(3, 8), (5, 6), (1, 4)]
    erg = [24 // n * z for z, n in items]
    assert all(24 % n == 0 for _, n in items) and erg == [9, 20, 6]
    assert all(Fraction(e, 24) == Fraction(z, n) for e, (z, n) in zip(erg, items))
    t.append(luecke("Das Rechteck hat 24 Kästchen. Wie viele Kästchen musst du färben?",
                    "\n".join(f"{'abc'[i]}) {fr(z, n)} des Rechtecks: {L(e)} Kästchen" for i, ((z, n), e) in enumerate(zip(items, erg))), B,
                    wortbank=False, bild=svg_raster(4, 6, 0), bildAlt="Ein leeres Rechteck aus 4 Reihen mit je 6 Kästchen.",
                    tipp="Teile zuerst die 24 Kästchen durch den Nenner. So weißt du, wie viele Kästchen ein Teil sind.",
                    info="Erst durch den Nenner teilen, dann mal den Zähler nehmen. "
                         + " ".join(f"{'abc'[i]}) 24 : {n} = {24 // n}, {24 // n} · {z} = {e}." for i, ((z, n), e) in enumerate(zip(items, erg)))))
    # B7: ungleiche Teile (falsch)
    assert Fraction(1, 2 + 1 + 1) == Fraction(1, 4)
    t.append(tf("Das Rechteck hat 3 Teile, 1 Teil ist blau. Also ist 1/3 des Rechtecks blau.", False, B, lesen=[T_ABLESEN, T_FEHLER],
                bild=svg_ungleich([2, 1, 1], {1}), bildAlt="Ein Rechteck, in 3 Teile geteilt. Ein Teil ist blau. Wie groß die Teile sind, siehst du im Bild.",
                info="Falsch. Die 3 Teile sind nicht gleich groß. Der linke Teil ist so breit wie die beiden anderen zusammen. "
                     "Teilt man ihn in der Mitte, hat das Rechteck 4 gleich große Teile. Der blaue Teil ist also 1/4 des Rechtecks."))
    # B8: weißer Anteil (wahr)
    gef = {0, 3, 6, 9, 13}
    assert len(gef) == 5 and 16 - len(gef) == 11 and ist_voll(11, 16)
    t.append(tf("Der weiße Anteil des Rechtecks ist 11/16.", True, B,
                bild=svg_raster(4, 4, gef), bildAlt="Ein Rechteck aus Kästchen. Einige Kästchen sind blau, die anderen weiß. Wie viele es sind, siehst du im Bild.",
                info="Richtig. Das Rechteck hat 4 · 4 = 16 Kästchen. 5 sind blau, 11 sind weiß. Der weiße Anteil ist 11/16, der blaue 5/16."))
    # B9: zwei Pizzen
    assert ist_voll(7, 10) and ist_voll(5, 12)
    t.append(luecke("Welcher Anteil jeder Pizza ist blau? Schreibe als Bruch.", f"a) Pizza A: {L(7, 10)}\nb) Pizza B: {L(5, 12)}", B, wortbank=False,
                    bild=svg_kreise([(10, 7), (12, 5)], beschriftung=["A", "B"]),
                    bildAlt="Zwei Pizzen A und B, jede in gleich große Stücke geteilt. Einige Stücke sind blau. " + alt_pizza,
                    info="Pizza A hat 10 Stücke, 7 sind blau: 7/10. Pizza B hat 12 Stücke, 5 sind blau: 5/12."))
    # B10: Streifen zuordnen
    paare = [("Streifen A", "3/5"), ("Streifen B", "2/7"), ("Streifen C", "5/6"), ("Streifen D", "1/4")]
    extra = ["2/5", "5/3"]
    assert all(wert(b) not in {wert(x) for x in extra} for _, b in paare) and len({wert(b) for _, b in paare}) == 4
    t.append(zuordnen("Welcher Bruch gehört zu welchem Streifen? Ordne zu. Achte auf den blauen Teil.", paare, B, extra=extra,
                      bild=svg_streifen([(3, 5, "A"), (2, 7, "B"), (5, 6, "C"), (1, 4, "D")]),
                      bildAlt="Vier gleich lange Streifen A, B, C und D. Jeder ist in gleich große Teile geteilt, einige Teile sind blau.",
                      info="A: 5 Teile, 3 blau, also 3/5. B: 7 Teile, 2 blau, also 2/7. C: 6 Teile, 5 blau, also 5/6. D: 4 Teile, 1 blau, also 1/4. "
                           "2/5 ist bei A der weiße Teil, 5/3 hat Zähler und Nenner vertauscht."))
    return t


def block_c():
    t = []
    # Jedes Ergänzungspaar (z/n und (n − z)/n) kommt im Paket nur einmal vor; das Lernblatt nutzt 3/8, 2/5, 7/10, 5/12.
    # C1: Streifen, was fehlt? (mc)
    zf, nf = fehlt(7, 8)
    falsch = ["7/8", "1/7", "8/7"]
    mc_falsch_pruefen(Fraction(zf, nf), falsch)
    t.append(mc("Welcher Anteil fehlt noch, bis der ganze Streifen blau ist?", fr(zf, nf), falsch, C,
                bild=svg_streifen([(7, 8, None)]), bildAlt="Ein Streifen aus gleich großen Teilen. Einige Teile sind blau, der Rest ist weiß. Wie viele es sind, siehst du im Bild.",
                info=f"Der Streifen hat 8 gleich große Teile. 7 sind blau, {zf} ist weiß. Der Nenner bleibt 8, der Zähler ist 8 − 7 = {zf}. "
                     f"Es fehlt {fr(zf, nf)}. 7/8 ist der blaue Teil, bei 1/7 und 8/7 stimmt der Nenner nicht."))
    # C2: drei Brüche
    items = [(1, 7), (9, 10), (11, 12)]
    zeilen = [f"{'abc'[i]}) Bei {fr(z, n)} fehlt zum Ganzen: {L(*fehlt(z, n))}" for i, (z, n) in enumerate(items)]
    t.append(luecke("Wie viel fehlt zum Ganzen? Schreibe als Bruch. Der Nenner bleibt gleich.", "\n".join(zeilen), C, wortbank=False,
                    info="Rechne Nenner minus Zähler. " + " ".join(f"{n} − {z} = {n - z}, also {fr(n - z, n)}." for z, n in items)))
    # C3: Torte (mc)
    zf, nf = fehlt(3, 11)
    falsch = ["3/8", "8/3", "3/11"]
    mc_falsch_pruefen(Fraction(zf, nf), falsch)
    t.append(mc("Von einer Torte sind 3/11 gegessen. Welcher Anteil der Torte ist noch da?", fr(zf, nf), falsch, C,
                info=f"Die ganze Torte sind 11/11. Gegessen sind 3/11. Noch da sind 11 − 3 = {zf} Stücke, also {fr(zf, nf)}. Der Nenner bleibt 11. "
                     "Bei 3/8 wurde 11 − 3 als Nenner genommen. 8/3 ist vertauscht. 3/11 ist der gegessene Teil."))
    # C4: wahr
    assert fehlt(2, 3) == (1, 3)
    t.append(tf("Von 2/3 bis zu einem Ganzen fehlt 1/3.", True, C,
                info="Richtig. 3 − 2 = 1, also fehlt 1/3. Probe: 2/3 und 1/3 sind zusammen 3/3, also ein Ganzes."))
    # C5: Tims Fehler (falsch)
    assert fehlt(3, 7) == (4, 7) and Fraction(3, 7) + Fraction(3, 4) != 1
    t.append(tf("Tim rechnet 7 − 3 = 4. Dann sagt er: Bei 3/7 fehlen 3/4 zum Ganzen.", False, C, lesen=[T_FEHLT, T_FEHLER],
                info="Falsch. Die 4 ist der neue Zähler, nicht der neue Nenner. Der Nenner bleibt 7. Bei 3/7 fehlen 4/7 zum Ganzen."))
    # C6: Dreieck aus 9 Dreiecken
    gef = {0, 2, 5, 7}
    zf, nf = fehlt(len(gef), 9)
    assert (zf, nf) == (5, 9)
    t.append(luecke("Das große Dreieck besteht aus gleich großen kleinen Dreiecken. Wie viel fehlt, bis das ganze Dreieck blau ist?",
                    f"a) Es fehlen {L(zf)} kleine Dreiecke.\nb) Das sind {L(zf, nf)} des großen Dreiecks.", C, wortbank=False,
                    bild=svg_dreieck(3, gef), bildAlt="Ein großes Dreieck aus gleich großen kleinen Dreiecken. Einige kleine Dreiecke sind blau. Wie viele es sind, siehst du im Bild.",
                    tipp="Zähle die kleinen Dreiecke Reihe für Reihe.",
                    info=f"Das große Dreieck hat 1 + 3 + 5 = 9 kleine Dreiecke. {len(gef)} davon sind blau. "
                         f"Es fehlen 9 − {len(gef)} = {zf} Dreiecke, das sind {fr(zf, nf)}."))
    # C7: Regel formulieren (frei)
    assert fehlt(4, 11) == (7, 11)
    t.append(frei("Formuliere eine Regel: Wie findest du heraus, welcher Anteil zum Ganzen fehlt? Benutze die Wörter Zähler und Nenner. Gib ein Beispiel.",
                  "Der Nenner bleibt gleich. Den neuen Zähler bekomme ich, wenn ich Nenner minus Zähler rechne. "
                  "Beispiel: Bei 4/11 fehlen 7/11, denn 11 − 4 = 7.",
                  ["Der Nenner bleibt gleich.", "Neuer Zähler = Nenner minus Zähler.", "Ein passendes Beispiel, zum Beispiel: Bei 4/11 fehlen 7/11."], 3, C))
    # C8: Sachaufgaben
    a, b = fehlt(4, 5), fehlt(8, 9)
    t.append(luecke("Welcher Anteil fehlt noch? Schreibe als Bruch.",
                    f"a) Ben hat 4/5 seines Puzzles gelegt. Es fehlt noch {L(*a)}.\nb) Lena hat 8/9 ihres Buches gelesen. Es fehlt noch {L(*b)}.", C,
                    wortbank=False,
                    info=f"a) Das ganze Puzzle sind 5/5. 5 − 4 = {a[0]}, es fehlt {fr(*a)}. b) Das ganze Buch sind 9/9. 9 − 8 = {b[0]}, es fehlt {fr(*b)}."))
    # C9: zuordnen
    paare = [("1/4", "3/4"), ("5/11", "6/11"), ("7/15", "8/15"), ("9/20", "11/20")]
    extra = ["5/6", "7/8"]
    for l, r in paare:
        assert wert(l) + wert(r) == 1
    assert all(wert(l) + wert(x) != 1 for l, _ in paare for x in extra)
    t.append(zuordnen("Was fehlt zum Ganzen? Ordne jedem Bruch den fehlenden Anteil zu.", paare, C, extra=extra,
                      info="Der Nenner bleibt gleich, der Zähler ist Nenner minus Zähler: 4 − 1 = 3, 11 − 5 = 6, 15 − 7 = 8, 20 − 9 = 11. "
                           "Bei 5/6 und 7/8 wurde Nenner minus Zähler als Nenner genommen, das ist falsch."))
    return t


def block_d():
    t = []
    # D1: Ganze in Teilen
    items = [(1, 7), (1, 10), (2, 5), (3, 4)]
    assert all(Fraction(g * n, n) == g for g, n in items)
    t.append(luecke("Ganze kann man auch als Bruch aufschreiben. Ergänze den Zähler.",
                    "\n".join(f"{'abcd'[i]}) {g} = {L(g * n)}/{n}" for i, (g, n) in enumerate(items)), D, wortbank=False,
                    info="Ein Ganzes hat so viele Teile, wie der Nenner sagt: 1 = 7/7 und 1 = 10/10. "
                         "Zwei Ganze in Fünfteln sind 2 · 5 = 10 Fünftel: 2 = 10/5. Drei Ganze in Vierteln sind 3 · 4 = 12 Viertel: 3 = 12/4."))
    # D2: drei Pizzen in Achteln
    g, z, n = 2, 5, 8
    u = g * n + z
    assert g + Fraction(z, n) == Fraction(u, n) and ist_voll(u, n)
    t.append(luecke("Die blauen Stücke sind noch da. Wie viele Pizzen sind das?",
                    f"a) als gemischte Zahl: {L(g, z, n)} Pizzen\nb) als unechter Bruch: {L(u, n)} Pizzen", D, wortbank=False,
                    bild=svg_kreise([(n, n), (n, n), (n, z)]),
                    bildAlt="Drei gleich große Pizzen, jede in gleich große Stücke geteilt. Blaue Stücke sind noch da. Wie viele es sind, siehst du im Bild.",
                    info=f"Jede Pizza hat {n} Stücke, der Nenner ist {n}. {g} Pizzen sind ganz da, von der dritten {z} Stücke: {g} {fr(z, n)}. "
                         f"Als unechter Bruch: {g} · {n} = {g * n} Achtel, dazu {z} Achtel, das sind {fr(u, n)}."))
    # D3: Streifen in Dritteln
    g, z, n = 3, 2, 3
    u = g * n + z
    assert g + Fraction(z, n) == Fraction(u, n) and ist_voll(u, n)
    t.append(luecke("Jeder Streifen ist ein Ganzes. Wie viele Ganze sind blau?",
                    f"a) als gemischte Zahl: {L(g, z, n)}\nb) als unechter Bruch: {L(u, n)}", D, wortbank=False,
                    bild=svg_streifen([(n, n, None)] * g + [(z, n, None)]),
                    bildAlt="Vier gleich lange Streifen. Jeder Streifen ist ein Ganzes und in gleich große Teile geteilt. Einige Teile sind blau.",
                    tipp="Für den unechten Bruch zählst du alle blauen Teile.",
                    info=f"Jeder Streifen hat {n} Teile (Drittel). {g} Streifen sind ganz blau, vom letzten {z} Teile: {g} {fr(z, n)}. "
                         f"Alle blauen Teile: {g} · {n} + {z} = {u}, also {fr(u, n)}."))
    # D4: mehrere Schreibweisen (mc, mehrere richtig)
    w = 3 + Fraction(1, 4)
    falsch = ["13/16", "31/4", "1/4"]
    assert wert("3 1/4") == w == wert("13/4")
    mc_falsch_pruefen(w, falsch)
    t.append(mc("Welche Schreibweisen passen zu den blauen Stücken? Es können mehrere Antworten richtig sein.", ["3 1/4", "13/4"], falsch, D,
                bild=svg_kreise([(4, 4), (4, 4), (4, 4), (4, 1)]),
                bildAlt="Vier gleich große Pizzen, jede in gleich große Stücke geteilt. Einige Stücke sind blau. Wie viele es sind, siehst du im Bild.",
                lesen=[T_MEHRERE, T_FEHLER],
                info="3 Pizzen sind ganz blau, von der vierten 1 Stück: 3 1/4. In Vierteln: 3 · 4 = 12, dazu 1, also 13/4. "
                     "13/16 ist falsch: Der Nenner zählt nur die Stücke einer Pizza. 31/4 ist falsch getippt: 3 1/4 heißt 3 + 1/4. "
                     "1/4 ist nur die angebrochene Pizza."))
    # D5: unechte Brüche (mc, mehrere richtig)
    richtig, falsch = ["5/3", "11/6", "9/5"], ["4/7", "5/9", "6/11"]
    assert all(wert(x) > 1 for x in richtig) and all(wert(x) < 1 for x in falsch)
    t.append(mc("Welche Brüche sind größer als 1? Es können mehrere Antworten richtig sein.", richtig, falsch, D, lesen=[T_MEHRERE, T_BEGRIFFE],
                info="Ein Bruch ist größer als 1, wenn der Zähler größer als der Nenner ist. Das sind die unechten Brüche: 5/3, 11/6 und 9/5. "
                     "Bei 4/7, 5/9 und 6/11 ist der Zähler kleiner, das sind echte Brüche."))
    # D6: wahr
    assert 1 + Fraction(5, 6) == Fraction(11, 6)
    t.append(tf("1 5/6 und 11/6 sind gleich groß.", True, D,
                info="Richtig. 1 Ganzes sind 6 Sechstel. Dazu kommen 5 Sechstel. 6 + 5 = 11, also 1 5/6 = 11/6."))
    # D7: Kuchen
    g, z, n = 2, 5, 12
    u = g * n + z
    assert g + Fraction(z, n) == Fraction(u, n) and ist_voll(u, n) and ist_voll(z, n)
    t.append(luecke("Jeder Kuchen hat 12 gleich große Stücke. Übrig sind 2 ganze Kuchen und 5 Stücke. Wie viel Kuchen ist übrig?",
                    f"a) als gemischte Zahl: {L(g, z, n)} Kuchen\nb) als unechter Bruch: {L(u, n)} Kuchen", D, wortbank=False,
                    tipp="Für den unechten Bruch zählst du alle übrigen Stücke.",
                    info=f"2 ganze Kuchen und 5 Zwölftel: {g} {fr(z, n)}. Als unechter Bruch: {g} · {n} = {g * n} Stücke, dazu {z} Stücke, "
                         f"das sind {u} Stücke, also {fr(u, n)}."))
    # D8: Bens Fehler (falsch)
    assert Fraction(5, 4) == 1 + Fraction(1, 4) and Fraction(5, 8) < 1 < Fraction(5, 4)
    t.append(tf("Ben hat 2 Pizzen, jede in 4 gleiche Stücke geteilt. Es sind noch 5 Stücke da. Ben sagt: Es ist noch 5/8 Pizza da.", False, D,
                lesen=[T_MEHRERE, T_FEHLER],
                info="Falsch. Eine Pizza hat 4 Stücke, der Nenner ist 4. 5 Stücke sind 5/4 Pizza, also 1 1/4 Pizza. "
                     "5/8 wäre weniger als eine Pizza. Es ist aber mehr als eine ganze Pizza da."))
    # D9: Schritte zum unechten Bruch
    assert 2 * 6 + 5 == 17 and 2 + Fraction(5, 6) == Fraction(17, 6)
    t.append(reihenfolge("Es sind 2 ganze Pizzen und 5 Stücke da. Jede Pizza hat 6 Stücke. Bringe die Schritte zum unechten Bruch in die richtige Reihenfolge.",
                         ["Eine Pizza hat 6 Stücke. Der Nenner ist 6.", "2 ganze Pizzen sind 2 · 6 = 12 Stücke.",
                          "Dazu kommen 5 Stücke: 12 + 5 = 17 Stücke.", "Ergebnis: 17/6 Pizzen"], D,
                         info="Zuerst brauchst du den Nenner: die Stücke einer Pizza (6). Dann rechnest du die ganzen Pizzen in Stücke um (2 · 6 = 12). "
                              "Danach zählst du die einzelnen Stücke dazu (12 + 5 = 17). Zum Schluss schreibst du 17/6 auf. Das ist dasselbe wie 2 5/6."))
    return t


def block_e():
    t = []
    # E1: Pizza gegessen / noch da
    zf, nf = fehlt(2, 9)
    assert (zf, nf) == (7, 9)
    t.append(luecke("Die blauen Stücke der Pizza sind schon gegessen. Gib die Anteile als Bruch an.",
                    f"a) gegessen: {L(2, 9)}\nb) noch da: {L(zf, nf)}", E, wortbank=False, lesen=[T_ABLESEN, T_FEHLT],
                    bild=svg_kreise([(9, 2)]), bildAlt="Eine Pizza, in gleich große Stücke geteilt. Einige Stücke sind blau. Wie viele es sind, siehst du im Bild.",
                    info=f"Die Pizza hat 9 gleich große Stücke. 2 sind blau, also gegessen: 2/9. Noch da sind 9 − 2 = {zf} Stücke: {fr(zf, nf)}."))
    # E2: Zähler und Nenner erklären (frei)
    t.append(frei("Erkläre am Bruch 4/7: Was sagt der Nenner, was sagt der Zähler?",
                  "Der Nenner 7 sagt: Das Ganze ist in 7 gleich große Teile geteilt. Der Zähler 4 sagt: 4 von diesen Teilen sind gemeint.",
                  ["Nenner 7: Das Ganze ist in 7 gleich große Teile geteilt.", "Zähler 4: 4 dieser Teile sind gemeint (gefärbt)."], 2, E, lesen=T_BRUCH))
    # E3: Begriffe mit Beispielen
    paare = [("echter Bruch", "5/8"), ("unechter Bruch", "8/5"), ("gemischte Zahl", "2 1/3"), ("gleichnamige Brüche", "2/5 und 4/5")]
    assert wert("5/8") < 1 < wert("8/5") and len({wert(b) for _, b in paare[:3]}) == 3
    t.append(zuordnen("Welches Beispiel passt zu welchem Fachwort? Ordne zu.", paare, E, extra=["2/5 und 2/3"], lesen=T_BEGRIFFE,
                      info="5/8: Zähler kleiner als Nenner, also ein echter Bruch. 8/5: Zähler größer als Nenner, also ein unechter Bruch. "
                           "2 1/3 ist eine natürliche Zahl mit einem echten Bruch, also eine gemischte Zahl. 2/5 und 4/5 haben denselben Nenner, sie sind gleichnamig. "
                           "2/5 und 2/3 haben verschiedene Nenner, sie sind ungleichnamig."))
    # E4: Anteil markieren, wie viele noch?
    soll = 12 // 4 * 3
    assert soll == 9 and Fraction(soll, 12) == Fraction(3, 4)
    t.append(kurz_zahl("5 Kästchen sind schon blau. Wie viele Kästchen musst du noch färben, damit 3/4 des Rechtecks blau sind?", soll - 5, E,
                       einheit="Kästchen", lesen=T_ABLESEN,
                       bild=svg_raster(3, 4, 5), bildAlt="Ein Rechteck aus 3 Reihen mit je 4 Kästchen. 5 Kästchen sind blau.",
                       tipp="Rechne zuerst aus, wie viele Kästchen 3/4 des Rechtecks sind.",
                       info=f"Das Rechteck hat 12 Kästchen. 3/4 davon: 12 : 4 = 3, 3 · 3 = {soll} Kästchen. 5 sind schon blau, also fehlen {soll} − 5 = {soll - 5} Kästchen."))
    # E5: vier Pizzen in Sechsteln
    g, z, n = 3, 5, 6
    u = g * n + z
    assert g + Fraction(z, n) == Fraction(u, n) and ist_voll(u, n)
    t.append(luecke("Wie viele Pizzen sind blau? Schreibe auf zwei Arten.",
                    f"a) als gemischte Zahl: {L(g, z, n)} Pizzen\nb) als unechter Bruch: {L(u, n)} Pizzen", E, wortbank=False, lesen=T_MEHRERE,
                    bild=svg_kreise([(n, n), (n, n), (n, n), (n, z)], r=62),
                    bildAlt="Vier gleich große Pizzen, jede in gleich große Stücke geteilt. Einige Stücke sind blau. Wie viele es sind, siehst du im Bild.",
                    info=f"Jede Pizza hat {n} Stücke. {g} Pizzen sind ganz blau, von der vierten {z} Stücke: {g} {fr(z, n)}. "
                         f"Alle blauen Stücke: {g} · {n} + {z} = {u}, also {fr(u, n)}."))
    # E6: Aussage über 7/3
    assert wert("7/3") > 1
    t.append(mc("Welche Aussage über 7/3 stimmt?", "7/3 ist ein unechter Bruch, weil 7 größer als 3 ist.",
                ["7/3 ist ein echter Bruch, weil 7 größer als 3 ist.", "Bei 7/3 ist 7 der Nenner und 3 der Zähler.", "7/3 ist kleiner als ein Ganzes."], E,
                lesen=T_BEGRIFFE,
                info="Bei 7/3 ist 7 der Zähler (oben) und 3 der Nenner (unten). Der Zähler ist größer als der Nenner. "
                     "Darum ist 7/3 ein unechter Bruch und größer als ein Ganzes: 7/3 = 2 1/3."))
    # E7: wahr
    assert fehlt(2, 11) == (9, 11) and wert("2 1/3") == Fraction(7, 3)
    t.append(tf("Von 2/11 bis zu einem Ganzen fehlen 9/11.", True, E, lesen=T_FEHLT,
                info="Richtig. Der Nenner bleibt 11, der Zähler ist 11 − 2 = 9. Probe: 2/11 und 9/11 sind zusammen 11/11, also ein Ganzes."))
    # E8: Dreieck aus 16 Dreiecken
    gef = {0, 1, 3, 6, 8, 11, 15}
    zf, nf = fehlt(len(gef), 16)
    assert len(gef) == 7 and ist_voll(7, 16) and (zf, nf) == (9, 16)
    t.append(luecke("Das große Dreieck besteht aus gleich großen kleinen Dreiecken. Gib die Anteile als Bruch an.",
                    f"a) blau: {L(7, 16)}\nb) Es fehlt zum ganzen Dreieck: {L(zf, nf)}", E, wortbank=False, lesen=[T_ABLESEN, T_FEHLT],
                    bild=svg_dreieck(4, gef, s=72), bildAlt="Ein großes Dreieck aus gleich großen kleinen Dreiecken. Einige kleine Dreiecke sind blau. Wie viele es sind, siehst du im Bild.",
                    tipp="Zähle Reihe für Reihe. In jeder Reihe sind es 2 Dreiecke mehr als in der Reihe darüber.",
                    info=f"Das große Dreieck hat 1 + 3 + 5 + 7 = 16 kleine Dreiecke. 7 sind blau: 7/16. Es fehlen 16 − 7 = {zf} Dreiecke: {fr(zf, nf)}."))
    # E9: Fachwort tippen
    t.append(kurz("Wie heißt der kleinste gemeinsame Nenner von zwei Brüchen? Schreibe das Fachwort.",
                  [v + w for v in ("", "der ", "ein ")
                   for w in ("Hauptnenner", "Haupt-Nenner", "Haupt Nenner", "Hauptnänner", "Hauptnener", "Haubtnenner", "Hautnenner")], E, lesen=T_BEGRIFFE,
                  info="Der kleinste gemeinsame Nenner heißt Hauptnenner. Beispiel: Für 1/4 und 1/6 ist der Hauptnenner 12."))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), aufgaben(), hinweis=HINWEIS, min_aufgaben=40)
    assert 40 <= len(p["aufgaben"]) <= 48, len(p["aufgaben"])
    nachlesen(p, {A: [T_BRUCH, T_BEGRIFFE], B: T_ABLESEN, C: T_FEHLT, D: T_MEHRERE, E: [T_ABLESEN, T_FEHLT, T_MEHRERE]})
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
