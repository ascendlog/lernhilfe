"""Mathe Teil 1b: Teil eines Ganzen berechnen (Mathearbeit 15.12.2026). x/y von z (Geld, Länge, Gewicht, Zeit, Anzahl), Pfeilbild,
erst in eine kleinere Einheit umrechnen, Teil und Rest in Textaufgaben, Anteile einer Stunde. Alle Ergebnisse ganze Zahlen.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.

Eigene Hilfen (nicht in mathe_lib): teil, weg, minuten, svg_balken (Balken mit Klammern), svg_uhr (Zifferblatt mit blauem Zeitraum).
"""
import math

from mathe_lib import *                                   # noqa: F401,F403
from mathe_lib import _svg, _label, _sektor               # noqa: F401  Zeichenhilfen

ID = "mathe-1b-teil-eines-ganzen"
TITEL = "Mathe Teil 1b: Teil eines Ganzen berechnen"
BESCHREIBUNG = ("Den Teil eines Ganzen berechnen (3/4 von 20 €), das Pfeilbild ausfüllen, erst in eine kleinere Einheit umrechnen, "
                "den Rest in Textaufgaben berechnen und den Anteil einer Stunde zwischen zwei Uhrzeiten angeben.")
HINWEIS = ("Ergebnisse tippst du als ganze Zahl ins Feld. Die Einheit steht schon dahinter. "
           "Anteile einer Stunde tippst du als Bruch in zwei Felder (erst Zähler, dann Nenner) und kürzt vollständig. "
           "Alle Aufgaben und Namen sind selbst ausgedacht. Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_TEIL = "Teil eines Ganzen berechnen"
T_PFEIL = "Das Pfeilbild"
T_EINHEIT = "Erst in eine kleinere Einheit umrechnen"
T_REST = "Textaufgaben: Teil und Rest"
T_STUNDE = "Anteile einer Stunde"
T_FEHLER = "Typische Fehler beim Teil berechnen"

A = "A – Teil eines Ganzen berechnen"
B = "B – Das Pfeilbild"
C = "C – Einheiten und Stunden"
D = "D – Textaufgaben: Teil und Rest"
E = "E – Klassenarbeits-Mix"


def fr(z, n):
    return f"{z}/{n}"


def teil(ganzes, z, n):
    """(Ganzes : Nenner, Teil). Geht nur glatt auf, sonst assert."""
    assert isinstance(ganzes, int) and ganzes % n == 0, (ganzes, z, n)
    e = ganzes // n
    assert Fraction(z, n) * ganzes == e * z
    return e, e * z


def weg(ganzes, z, n, einheit):
    """Rechenweg als Text: '48 m : 4 = 12 m, 12 m · 3 = 36 m'."""
    e, t = teil(ganzes, z, n)
    return f"{ganzes} {einheit} : {n} = {e} {einheit}, {e} {einheit} · {z} = {t} {einheit}"


def minuten(von, bis):
    """Minuten zwischen zwei Uhrzeiten 'h:mm' am selben Tag, weniger als eine Stunde."""
    h1, m1 = map(int, von.split(":"))
    h2, m2 = map(int, bis.split(":"))
    d = (h2 * 60 + m2) - (h1 * 60 + m1)
    assert 0 < d < 60, (von, bis)
    return d


def stunde(von, bis):
    """(Minuten, Anteil einer Stunde als Fraction, vollständig gekürzt)."""
    m = minuten(von, bis)
    return m, Fraction(m, 60)


# ------------------------------------------------------------------ eigene Zeichnungen

def svg_balken(n, z, oben=None, je_teil=None, unten=(), breite=600):
    """Balken aus n gleich großen Teilen, die ersten z blau. oben: Text über dem ganzen Balken (das Ganze) mit Klammer.
    je_teil: Text in jedem Teil. unten: [(von, bis, Text)] orange Klammern unter den Teilen von..bis."""
    x0, h = 30, 56
    y0 = 70 if oben else 20
    w = breite / n
    g = []
    if oben:
        yk = y0 - 14
        g.append(f'<path d="M{x0},{yk + 10} L{x0},{yk} L{x0 + breite},{yk} L{x0 + breite},{yk + 10}" fill="none" stroke="#222" stroke-width="2"/>')
        g.append(_label(x0 + breite / 2, yk - 12, oben, size=24, weight="bold"))
    for k in range(n):
        fill = BLAU if k < z else "#ffffff"
        g.append(f'<rect x="{x0 + k * w:.1f}" y="{y0}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>')
        if je_teil:
            g.append(_label(round(x0 + (k + 0.5) * w, 1), y0 + h / 2 + 7, je_teil, size=20, weight="bold", fill="#ffffff" if k < z else "#222"))
    yu = y0 + h + 14
    for a, b, text in unten:
        xa, xb = x0 + a * w + 3, x0 + b * w - 3
        g.append(f'<path d="M{xa:.1f},{yu - 10} L{xa:.1f},{yu} L{xb:.1f},{yu} L{xb:.1f},{yu - 10}" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>')
        g.append(_label(round((xa + xb) / 2, 1), yu + 28, text, size=20, weight="bold", fill=ORANGE))
    H = y0 + h + (60 if unten else 20)
    return _svg(breite + 60, H, "".join(g))


def svg_uhr(von, bis, r=110):
    """Zifferblatt mit den Zahlen 1 bis 12; der Zeitraum von Minute `von` bis Minute `bis` ist blau (bis darf über 60 gehen)."""
    assert 0 <= von < bis < von + 60, (von, bis)
    c = r + 24
    def pt(grad, rr):
        a = math.radians(grad - 90)
        return c + rr * math.cos(a), c + rr * math.sin(a)
    a0, a1 = 6 * von, 6 * bis
    (x0, y0), (x1, y1) = pt(a0, r), pt(a1, r)
    g = [f'<circle cx="{c}" cy="{c}" r="{r}" fill="#ffffff"/>',
         f'<path d="M{c},{c} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.1f},{y1:.1f} Z" fill="{BLAU_HELL}"/>']
    for grad in (a0, a1):   # Grenzen des blauen Bereichs: innen bis vor die Zahlen, außen nur am Rand (die Zahlen bleiben frei)
        for ra, rb in ((0, r - 52), (r - 16, r)):
            (xa, ya), (xb, yb) = pt(grad, ra), pt(grad, rb)
            g.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{BLAU}" stroke-width="3"/>')
    for m in range(60):
        a = math.radians(6 * m - 90)
        r1 = r - (14 if m % 5 == 0 else 7)
        g.append(f'<line x1="{c + r1 * math.cos(a):.1f}" y1="{c + r1 * math.sin(a):.1f}" x2="{c + r * math.cos(a):.1f}" y2="{c + r * math.sin(a):.1f}" '
                 f'stroke="#222" stroke-width="{3 if m % 5 == 0 else 1.5}"/>')
    for s in range(1, 13):
        a = math.radians(30 * s - 90)
        g.append(_label(round(c + (r - 34) * math.cos(a), 1), round(c + (r - 34) * math.sin(a) + 8, 1), str(s), size=22, weight="bold"))
    g.append(f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="#222" stroke-width="3"/>')
    g.append(f'<circle cx="{c}" cy="{c}" r="5" fill="#222"/>')
    return _svg(2 * c, 2 * c, "".join(g))


# ------------------------------------------------------------------ Lernblatt

def lernblatt():
    assert teil(20, 3, 4) == (5, 15) and teil(35, 2, 5) == (7, 14) and teil(42, 1, 6) == (7, 7)
    assert teil(45, 2, 3) == (15, 30)
    assert teil(60, 3, 4) == (15, 45) and teil(2000, 3, 8) == (250, 750)
    assert teil(28, 3, 7) == (4, 12) and 28 - 12 == 16 and teil(28, 4, 7) == (4, 16) and 7 - 3 == 4
    m, f = stunde("7:15", "7:55")
    assert m == 40 and f == Fraction(2, 3) and ggt(40, 60) == 20
    for zz, nn, mm in [(1, 2, 30), (1, 4, 15), (3, 4, 45), (1, 3, 20), (2, 3, 40), (1, 6, 10), (1, 12, 5)]:
        assert teil(60, zz, nn)[1] == mm
    assert minuten("9:45", "10:05") == 20 == 15 + 5 and Fraction(20, 60) == Fraction(1, 3)
    assert teil(1000, 3, 5)[1] == 600 and minuten("8:10", "8:30") == 20 and teil(100, 1, 4)[1] == 25
    return [
        lb(T_TEIL,
           "Bei „3/4 von 20 €“ gibt es drei wichtige Wörter:\n\n"
           "- Das **Ganze** ist 20 €.\n"
           "- Der **Anteil** ist 3/4.\n"
           "- Der **Teil** ist das Ergebnis, hier 15 €.\n\n"
           "So rechnest du: Erst teilst du das Ganze durch den **Nenner**. Dann nimmst du das Ergebnis mal den **Zähler**.\n"
           "20 € : 4 = 5 €. Ein Viertel von 20 € sind 5 €.\n"
           "5 € · 3 = 15 €. Drei Viertel von 20 € sind 15 €.\n\n"
           "Noch ein Beispiel: 2/5 von 35 Kindern. 35 : 5 = 7 und 7 · 2 = 14. Also sind 2/5 von 35 Kindern 14 Kinder.\n\n"
           "Ist der Zähler 1, bist du nach dem ersten Schritt fertig: 1/6 von 42 m sind 42 m : 6 = 7 m.\n\n"
           "Das Wort „von“ zeigt dir: Hier wird ein Teil berechnet. Schreibe die Einheit immer mit (€, m, kg, min, Kinder).",
           merke="Teil = Ganzes : Nenner · Zähler. Erst durch den Nenner teilen, dann mal den Zähler nehmen.",
           bild=svg_balken(4, 3, oben="20 €", je_teil="5 €", unten=[(0, 3, "3/4 von 20 € = 15 €")]),
           bildAlt="Ein Balken steht für 20 €. Er ist in 4 gleiche Teile zu je 5 € geteilt. 3 Teile sind blau, darunter steht: 3/4 von 20 € = 15 €."),
        lb(T_PFEIL,
           "Das **Pfeilbild** zeigt den Rechenweg. Oben links steht das Ganze, oben rechts der Teil. "
           "Auf dem oberen Pfeil steht der Anteil, zum Beispiel „davon 2/3“.\n\n"
           "Unten gehst du einen Umweg über die Mitte:\n\n"
           "- erster Pfeil: **: Nenner** (durch den Nenner teilen)\n"
           "- zweiter Pfeil: **· Zähler** (mal den Zähler nehmen)\n\n"
           "Beispiel im Bild: 2/3 von 45 km. 45 km : 3 = 15 km. In die Mitte schreibst du 15 km. "
           "Dann rechnest du 15 km · 2 = 30 km. Oben rechts steht der Teil: 30 km.\n\n"
           "So füllst du ein Pfeilbild aus:\n\n"
           "- Schreibe an die unteren Pfeile „: Nenner“ und „· Zähler“.\n"
           "- Rechne Ganzes : Nenner. Das Ergebnis kommt in die Mitte.\n"
           "- Rechne Mitte · Zähler. Das Ergebnis ist der Teil.\n\n"
           "Prüfe am Ende: Bei einem echten Bruch ist der Teil kleiner als das Ganze.",
           merke="Im Pfeilbild gehst du unten über die Mitte: erst : Nenner, dann · Zähler.",
           bild=svg_pfeilbild("45 km", (2, 3), "30 km", "15 km"),
           bildAlt="Pfeilbild: oben links 45 km, oben rechts 30 km, oberer Pfeil „davon 2/3“. Unten in der Mitte 15 km, linker Pfeil „: 3“, rechter Pfeil „· 2“."),
        lb(T_EINHEIT,
           "Manchmal geht das Teilen nicht glatt auf. Beispiel: 3/4 von 1 h. 1 : 4 geht nicht ohne Komma. "
           "Dann rechnest du das Ganze zuerst in die **nächstkleinere Einheit** um: 1 h = 60 min. "
           "Jetzt geht es: 60 min : 4 = 15 min und 15 min · 3 = 45 min. Also sind 3/4 h = 45 min.\n\n"
           "Diese Umrechnungen brauchst du:\n\n"
           "- 1 km = 1000 m, 1 m = 100 cm, 1 cm = 10 mm\n"
           "- 1 kg = 1000 g, 1 t = 1000 kg\n"
           "- 1 h = 60 min, 1 min = 60 s, 1 Tag = 24 h, 1 Jahr = 12 Monate\n"
           "- 1 l = 1000 ml, 1 € = 100 ct, 1 m² = 100 dm²\n\n"
           "Beispiel im Bild: 3/8 von 2 kg. Erst umrechnen: 2 kg = 2000 g. Dann 2000 g : 8 = 250 g und 250 g · 3 = 750 g.\n\n"
           "Mit der kleineren Einheit geht alles glatt auf. So bekommst du keine Kommazahlen.",
           merke="Geht es nicht glatt auf, rechne das Ganze zuerst in die nächstkleinere Einheit um.",
           bild=svg_rechnung([[(3, 8), "von 2 kg", "=", (3, 8), "von 2000 g"], ["2000 g : 8 = 250 g"], ["250 g · 3 = 750 g"]]),
           bildAlt="Rechnung: 3/8 von 2 kg = 3/8 von 2000 g. 2000 g : 8 = 250 g. 250 g · 3 = 750 g."),
        lb(T_REST,
           "In vielen Textaufgaben wird nach dem **Rest** gefragt. Beispiel: In einer Klasse sind 28 Kinder. "
           "3/7 davon sind Jungen, der Rest sind Mädchen. Wie viele Mädchen sind es?\n\n"
           "Weg 1: Erst den Teil, dann den Rest.\n"
           "Jungen: 28 : 7 = 4 und 4 · 3 = 12. Mädchen: 28 − 12 = 16.\n\n"
           "Weg 2: Erst den Anteil des Rests.\n"
           "Was fehlt zum Ganzen? 7 − 3 = 4, die Mädchen sind 4/7 der Klasse. Mädchen: 28 : 7 = 4 und 4 · 4 = 16.\n\n"
           "Beide Wege führen zum selben Ergebnis: 16 Mädchen. Probe: 12 + 16 = 28.\n\n"
           "So gehst du bei Textaufgaben vor:\n\n"
           "- Was ist das Ganze? Was ist der Anteil?\n"
           "- Wonach wird gefragt: nach dem Teil oder nach dem Rest?\n"
           "- Rechne und schreibe einen Antwortsatz mit Einheit.",
           merke="Rest = Ganzes minus Teil. Oder: Anteil des Rests (Nenner minus Zähler) vom Ganzen berechnen.",
           bild=svg_balken(7, 3, oben="28 Kinder", je_teil="4", unten=[(0, 3, "Jungen: 3/7"), (3, 7, "Mädchen: 4/7")]),
           bildAlt="Ein Balken steht für 28 Kinder. Er ist in 7 gleiche Teile zu je 4 Kindern geteilt. 3 Teile sind blau (Jungen, 3/7), 4 Teile sind weiß (Mädchen, 4/7)."),
        lb(T_STUNDE,
           "Eine Stunde hat 60 Minuten. Welcher Anteil einer Stunde ist von 7:15 Uhr bis 7:55 Uhr vergangen?\n\n"
           "- Zähle die Minuten: Von 7:15 bis 7:55 sind es 40 Minuten.\n"
           "- Schreibe die Minuten über 60: 40/60.\n"
           "- Kürze vollständig: 40/60 = 2/3 (Kürzungszahl 20).\n\n"
           "Die Zeit ist also 2/3 Stunde. Im Bild ist dieser Teil der Uhr blau.\n\n"
           "Diese Anteile solltest du auswendig kennen:\n\n"
           "- 1/2 h = 30 min\n"
           "- 1/4 h = 15 min und 3/4 h = 45 min\n"
           "- 1/3 h = 20 min und 2/3 h = 40 min\n"
           "- 1/6 h = 10 min und 1/12 h = 5 min\n\n"
           "Geht die Zeit über eine volle Stunde, zählst du in zwei Schritten. Von 9:45 bis 10:05: "
           "bis 10:00 sind es 15 min, dann noch 5 min. Zusammen sind es 20 min, das ist 1/3 h.",
           merke="Anteil einer Stunde: Minuten zählen, über 60 schreiben, vollständig kürzen.",
           bild=svg_uhr(15, 55),
           bildAlt="Eine Uhr mit den Zahlen 1 bis 12. Blau ist der Bereich von der 3 bis zur 11, das sind 40 Minuten."),
        lb(T_FEHLER,
           "Diese Fehler passieren oft. Wenn du sie kennst, passieren sie dir nicht.\n\n"
           "- Durch den Zähler geteilt: Bei 3/4 von 20 € teilst du durch 4, nicht durch 3. Richtig: 20 € : 4 · 3 = 15 €.\n"
           "- Malnehmen vergessen: 20 € : 4 = 5 € ist erst ein Viertel. Für drei Viertel rechnest du noch · 3.\n"
           "- Mit 100 statt mit 60 gerechnet: Eine Stunde hat 60 Minuten. 1/4 h sind 15 min, nicht 25 min.\n"
           "- Nicht umgerechnet: Bei 3/5 von 1 km rechnest du erst 1 km = 1000 m. Dann 1000 m : 5 · 3 = 600 m.\n"
           "- Teil statt Rest angegeben: Lies am Ende die Frage noch einmal. Wird nach dem Rest gefragt?\n"
           "- Nicht gekürzt: Von 8:10 bis 8:30 sind es 20/60 h. Vollständig gekürzt ist das 1/3 h.",
           merke="Erst durch den Nenner teilen, dann mal den Zähler nehmen. Eine Stunde hat 60 Minuten, nicht 100."),
    ]


# ------------------------------------------------------------------ Aufgaben

def zeilen_teil(items):
    """[(z, n, ganzes, einheit[, einheit nach „von“])] -> Lückentext 'a) 2/3 von 27 kg = {{18}} kg' und Info-Text mit Rechenwegen."""
    txt, inf = [], []
    for i, it in enumerate(items):
        z, n, g, e = it[:4]
        von = it[4] if len(it) > 4 else e
        _, t = teil(g, z, n)
        txt.append(f"{'abcd'[i]}) {fr(z, n)} von {g} {von} = {L(t)} {e}")
        inf.append(f"{'abcd'[i]}) {weg(g, z, n, e)}.")
    return "\n".join(txt), " ".join(inf)


def block_a():
    t = []
    # A1: Stammbrüche
    items = [(1, 5, 35, "€"), (1, 8, 48, "m"), (1, 9, 72, "kg")]
    txt, _ = zeilen_teil(items)
    t.append(luecke("Berechne den Teil. Teile das Ganze durch den Nenner.", txt, A, wortbank=False,
                    info="Ist der Zähler 1, teilst du nur durch den Nenner. "
                         + " ".join(f"{'abc'[i]}) {g} {e} : {n} = {teil(g, z, n)[1]} {e}." for i, (z, n, g, e) in enumerate(items))))
    # A2: erst ein Viertel, dann drei Viertel
    e, tt = teil(28, 3, 4)
    t.append(luecke("Berechne erst ein Viertel, dann drei Viertel.", f"a) 1/4 von 28 € = {L(e)} €\nb) 3/4 von 28 € = {L(tt)} €", A, wortbank=False,
                    info=f"a) 28 € : 4 = {e} €. b) Drei Viertel sind dreimal so viel: {e} € · 3 = {tt} €."))
    # A3: vier Teile mit Einheiten
    txt, inf = zeilen_teil([(2, 3, 27, "kg"), (5, 6, 42, "m"), (3, 10, 90, "Kinder", "Kindern"), (4, 7, 63, "€")])
    t.append(luecke("Berechne den Teil.", txt, A, wortbank=False, tipp="Erst durch den Nenner teilen, dann mal den Zähler nehmen.",
                    info="Teil = Ganzes : Nenner · Zähler. " + inf))
    # A4: kurz
    e, tt = teil(64, 5, 8)
    t.append(kurz_zahl("Wie viel sind 5/8 von 64 €?", tt, A, einheit="€", info=f"{weg(64, 5, 8, '€')}. 5/8 von 64 € sind {tt} €."))
    # A5: welche Rechnung?
    e, tt = teil(30, 2, 5)
    assert tt == 12 and 30 // 2 * 5 == 75 and 30 // 5 + 2 == 8 and 30 // 5 == 6
    t.append(mc("Wie rechnest du 2/5 von 30 m?", f"30 m : 5 · 2 = {tt} m", ["30 m : 2 · 5 = 75 m", "30 m : 5 = 6 m", "30 m : 5 + 2 = 8 m"], A,
                info=f"Erst durch den Nenner 5 teilen: 30 m : 5 = {e} m. Das ist ein Fünftel. Dann mal den Zähler 2: {e} m · 2 = {tt} m. "
                     "Bei 75 m wurde durch den Zähler geteilt. 6 m ist erst ein Fünftel. Bei 8 m wurde plus 2 statt mal 2 gerechnet."))
    # A6: Ablenker aus typischen Fehlern
    e, tt = teil(36, 3, 4)
    falsch = [36 // 3 * 4, 36 // 4, 36 // 3]
    assert tt not in falsch and len(set(falsch)) == 3
    t.append(mc("Was sind 3/4 von 36 kg?", f"{tt} kg", [f"{x} kg" for x in falsch], A,
                info=f"{weg(36, 3, 4, 'kg')}. {falsch[0]} kg: Hier wurde durch den Zähler geteilt und mit dem Nenner malgenommen. "
                     f"{falsch[1]} kg ist erst ein Viertel. {falsch[2]} kg ist ein Drittel, nicht drei Viertel."))
    # A7: zuordnen
    paare = [(1, 2), (3, 5), (7, 10), (4, 5)]
    erg = [teil(50, z, n)[1] for z, n in paare]
    extra = teil(50, 2, 5)[1]
    assert len(set(erg)) == 4 and extra not in erg
    t.append(zuordnen("Ordne jeder Aufgabe das Ergebnis zu.", [(f"{fr(z, n)} von 50 €", f"{x} €") for (z, n), x in zip(paare, erg)], A,
                      extra=[f"{extra} €"],
                      info="Immer 50 € : Nenner · Zähler. " + " ".join(f"{fr(z, n)}: 50 : {n} = {50 // n}, {50 // n} · {z} = {x}." for (z, n), x in zip(paare, erg))
                           + f" {extra} € gehört zu 2/5 von 50 €, das ist hier nicht dabei."))
    # A8: 5/10 = 1/2 (wahr)
    assert teil(40, 5, 10)[1] == teil(40, 1, 2)[1] == 20 and Fraction(5, 10) == Fraction(1, 2)
    t.append(tf("5/10 von 40 € sind genauso viel wie 1/2 von 40 €.", True, A,
                info="Richtig. 5/10 von 40 €: 40 € : 10 = 4 €, 4 € · 5 = 20 €. 1/2 von 40 €: 40 € : 2 = 20 €. "
                     "Kein Wunder: 5/10 gekürzt ist 1/2."))
    # A9: Finn vergisst das Malnehmen (falsch)
    e, tt = teil(40, 3, 8)
    t.append(tf(f"Finn rechnet: 3/8 von 40 € = 40 € : 8 = {e} €.", False, A, lesen=[T_TEIL, T_FEHLER],
                info=f"Falsch. {e} € ist erst ein Achtel. Für drei Achtel muss Finn noch mal 3 rechnen: {e} € · 3 = {tt} €."))
    # A10: Balken
    e, tt = teil(42, 5, 6)
    t.append(luecke("Der Balken steht für 42 €. Er ist in gleich große Teile geteilt.", f"a) Ein Teil sind {L(e)} €.\nb) Die blauen Teile sind {L(tt)} €.", A,
                    wortbank=False, bild=svg_balken(6, 5, oben="42 €"),
                    bildAlt="Ein Balken steht für 42 €. Er ist in gleich große Teile geteilt, einige Teile sind blau. Wie viele es sind, siehst du im Bild.",
                    info=f"Der Balken hat 6 Teile. Ein Teil: 42 € : 6 = {e} €. 5 Teile sind blau: {e} € · 5 = {tt} €. Das sind 5/6 von 42 €."))
    # A11: Fehler finden
    aufg = [(3, 4, 32, "€"), (2, 3, 36, "m"), (5, 6, 54, "kg"), (1, 2, 70, "min")]
    texte = []
    for z, n, g, ein in aufg:
        e, tt = teil(g, z, n)
        angabe = e if (z, n) == (5, 6) else tt   # bei 5/6 vergisst Sara das Malnehmen
        texte.append(f"{fr(z, n)} von {g} {ein} = {angabe} {ein}")
    t.append(mc("Sara hat vier Aufgaben gerechnet. Welche Rechnung ist falsch?", texte[2], [texte[0], texte[1], texte[3]], A, lesen=[T_TEIL, T_FEHLER],
                info=f"5/6 von 54 kg: 54 kg : 6 = {teil(54, 5, 6)[0]} kg. Das ist erst ein Sechstel. Richtig ist {teil(54, 5, 6)[0]} kg · 5 = {teil(54, 5, 6)[1]} kg. "
                     f"Die anderen stimmen: {weg(32, 3, 4, '€')}; {weg(36, 2, 3, 'm')}; 70 min : 2 = 35 min."))
    return t


def block_b():
    t = []
    alt = "Pfeilbild: oben links das Ganze, oben rechts der Teil, unten in der Mitte ein Zwischenwert. "
    # B1
    e, tt = teil(48, 3, 4)
    t.append(luecke("Fülle das Pfeilbild aus.", f"a) Mitte: {L(e)} m\nb) Teil: {L(tt)} m", B, wortbank=False,
                    bild=svg_pfeilbild("48 m", (3, 4), "?", "?"), bildAlt=alt + "Ganzes 48 m, Anteil 3/4. Mitte und Teil fehlen.",
                    info=f"{weg(48, 3, 4, 'm')}. In die Mitte kommt {e} m, rechts oben {tt} m."))
    # B2: auch die Pfeile
    e, tt = teil(56, 5, 7)
    t.append(luecke("Fülle das Pfeilbild aus. Was steht an den unteren Pfeilen?",
                    f"a) linker Pfeil: geteilt durch {L(7)}\nb) rechter Pfeil: mal {L(5)}\nc) Mitte: {L(e)} kg\nd) Teil: {L(tt)} kg", B, wortbank=False,
                    bild=svg_pfeilbild("56 kg", (5, 7), "?", "?", unten_links="?", unten_rechts="?"),
                    bildAlt=alt + "Ganzes 56 kg, Anteil 5/7. Die Zahlen an den unteren Pfeilen, die Mitte und der Teil fehlen.",
                    tipp="Erst teilen, dann malnehmen.",
                    info=f"Links unten steht „: 7“ (Nenner), rechts unten „· 5“ (Zähler). {weg(56, 5, 7, 'kg')}."))
    # B3: welche Rechnung passt?
    e, tt = teil(90, 2, 3)
    assert (e, tt) == (30, 60)
    t.append(mc("Welche Aussage passt zum Pfeilbild?", f"2/3 von 90 min = {tt} min",
                [f"3/2 von 90 min = {tt} min", f"2/3 von {tt} min = 90 min", f"1/3 von 90 min = {tt} min"], B,
                bild=svg_pfeilbild("90 min", (2, 3), f"{tt} min", f"{e} min"),
                bildAlt=alt + f"Ganzes 90 min, oberer Pfeil davon 2/3, Mitte {e} min, Teil {tt} min.",
                info=f"Links steht das Ganze (90 min), auf dem Pfeil der Anteil 2/3, rechts der Teil. 90 min : 3 = {e} min, {e} min · 2 = {tt} min. "
                     f"1/3 von 90 min wären nur {e} min."))
    # B4: Reihenfolge
    e, tt = teil(54, 4, 9)
    t.append(reihenfolge("Bringe die Schritte für 4/9 von 54 € in die richtige Reihenfolge.",
                         ["Das Ganze ist 54 €, der Anteil ist 4/9.", f"54 € : 9 = {e} €", f"{e} € · 4 = {tt} €", f"Antwort: 4/9 von 54 € sind {tt} €."], B,
                         info=f"Zuerst schaust du, was das Ganze und was der Anteil ist. Dann teilst du durch den Nenner ({e} €) "
                              f"und nimmst mal den Zähler ({tt} €). Zum Schluss kommt der Antwortsatz."))
    # B5: Anzahl
    e, tt = teil(72, 5, 8)
    t.append(luecke("72 Eier, davon 5/8. Fülle das Pfeilbild aus.", f"a) Mitte: {L(e)} Eier\nb) Teil: {L(tt)} Eier", B, wortbank=False,
                    bild=svg_pfeilbild("72 Eier", (5, 8), "?", "?"), bildAlt=alt + "Ganzes 72 Eier, Anteil 5/8. Mitte und Teil fehlen.",
                    info=f"{weg(72, 5, 8, 'Eier')}."))
    # B6: Pauls Fehler
    e, tt = teil(60, 3, 5)
    assert 60 // 3 * 5 == 100
    t.append(mc("Paul hat das Pfeilbild für 3/5 von 60 € ausgefüllt. Was hat er falsch gemacht?",
                "Er hat Zähler und Nenner vertauscht.",
                ["Er hat sich beim Teilen verrechnet.", "Er hätte zuerst malnehmen müssen.", "Er hat alles richtig gemacht."], B,
                lesen=[T_PFEIL, T_FEHLER],
                bild=svg_pfeilbild("60 €", (3, 5), "100 €", "20 €", unten_links=": 3", unten_rechts="· 5"),
                bildAlt=alt + "Ganzes 60 €, oberer Pfeil davon 3/5. Unten links steht „: 3“, Mitte 20 €, unten rechts „· 5“, Teil 100 €.",
                info=f"Paul hat 60 € : 3 und dann · 5 gerechnet. Richtig ist erst durch den Nenner 5, dann mal den Zähler 3: "
                     f"{weg(60, 3, 5, '€')}. Schon 100 € kann nicht stimmen: Der Teil muss kleiner als das Ganze sein."))
    # B7
    e, tt = teil(96, 7, 8)
    t.append(luecke("Fülle das Pfeilbild aus.", f"a) Mitte: {L(e)} cm\nb) Teil: {L(tt)} cm", B, wortbank=False,
                    bild=svg_pfeilbild("96 cm", (7, 8), "?", "?"), bildAlt=alt + "Ganzes 96 cm, Anteil 7/8. Mitte und Teil fehlen.",
                    info=f"{weg(96, 7, 8, 'cm')}."))
    # B8: richtig ausgefüllt (wahr)
    e, tt = teil(63, 5, 9)
    t.append(tf("Das Pfeilbild ist richtig ausgefüllt.", True, B,
                bild=svg_pfeilbild("63 kg", (5, 9), f"{tt} kg", f"{e} kg"),
                bildAlt=alt + f"Ganzes 63 kg, oberer Pfeil davon 5/9, Mitte {e} kg, Teil {tt} kg.",
                info=f"Richtig. {weg(63, 5, 9, 'kg')}. Die Mitte und der Teil stimmen."))
    # B9: nur die Mitte
    e, tt = teil(81, 2, 9)
    t.append(kurz_zahl("Welche Zahl gehört in die Mitte des Pfeilbilds?", e, B, einheit="kg",
                       bild=svg_pfeilbild("81 kg", (2, 9), "?", "?"), bildAlt=alt + "Ganzes 81 kg, Anteil 2/9. Mitte und Teil fehlen.",
                       info=f"In die Mitte kommt Ganzes : Nenner: 81 kg : 9 = {e} kg. Der Teil wäre dann {e} kg · 2 = {tt} kg."))
    return t


def block_c():
    t = []
    # C1: Bruchteile einer Stunde
    paare = [(1, 5), (1, 10), (5, 6), (4, 5)]
    erg = [teil(60, z, n)[1] for z, n in paare]
    extra = 20
    assert len(set(erg)) == len(paare) and extra not in erg and Fraction(extra, 60) not in [Fraction(z, n) for z, n in paare]
    t.append(zuordnen("Wie viele Minuten sind das? Ordne zu.", [(f"{fr(z, n)} h", f"{m} min") for (z, n), m in zip(paare, erg)], C,
                      extra=[f"{extra} min"], lesen=T_STUNDE,
                      info="1 h = 60 min. Rechne 60 min : Nenner · Zähler. "
                           + " ".join(f"{fr(z, n)} h: 60 : {n} = {60 // n}, {60 // n} · {z} = {m}." for (z, n), m in zip(paare, erg))
                           + f" {extra} min passt zu keinem dieser Brüche, das wäre 1/3 h."))
    # C2: Bruchteile von Einheiten
    items = [(2, 5, "kg", 1000, "g"), (3, 10, "h", 60, "min"), (5, 8, "km", 1000, "m"), (7, 10, "m²", 100, "dm²")]
    txt, inf = [], []
    for i, (z, n, e1, k, e2) in enumerate(items):
        _, tt = teil(k, z, n)
        txt.append(f"{'abcd'[i]}) {fr(z, n)} {e1} = {L(tt)} {e2}")
        inf.append(f"{'abcd'[i]}) 1 {e1} = {k} {e2}, {weg(k, z, n, e2)}.")
    t.append(luecke("Rechne in die kleinere Einheit um.", "\n".join(txt), C, wortbank=False, lesen=T_EINHEIT,
                    tipp="Schreibe zuerst auf, wie viel 1 kg, 1 h, 1 km und 1 m² in der kleineren Einheit sind.",
                    info=" ".join(inf)))
    # C3: von 1 m, 1 Tag, 1 Jahr
    items = [(9, 10, "m", 100, "cm"), (7, 8, "Tag", 24, "h"), (7, 12, "Jahr", 12, "Monate")]
    txt, inf = [], []
    for i, (z, n, e1, k, e2) in enumerate(items):
        _, tt = teil(k, z, n)
        txt.append(f"{'abc'[i]}) {fr(z, n)} von 1 {e1} = {L(tt)} {e2}")
        inf.append(f"{'abc'[i]}) 1 {e1} = {k} {e2}, {weg(k, z, n, e2)}.".replace("= 1 Monate", "= 1 Monat").replace(" 1 Monate ·", " 1 Monat ·"))
    t.append(luecke("Rechne zuerst in die kleinere Einheit um. Berechne dann den Teil.", "\n".join(txt), C, wortbank=False, lesen=T_EINHEIT,
                    info=" ".join(inf)))
    # C4: 5/8 von 2 l in Schritten
    e, tt = teil(2000, 5, 8)
    t.append(luecke("Berechne 5/8 von 2 l in drei Schritten.", f"a) 2 l sind {L(2000)} ml.\nb) 1/8 von 2 l sind {L(e)} ml.\nc) 5/8 von 2 l sind {L(tt)} ml.", C,
                    wortbank=False, lesen=T_EINHEIT,
                    info=f"1 l = 1000 ml, also 2 l = 2000 ml. Ein Achtel: 2000 ml : 8 = {e} ml. Fünf Achtel: {e} ml · 5 = {tt} ml."))
    # C5: 2/5 h (mc), Ablenker aus typischen Fehlern
    e, tt = teil(60, 2, 5)
    falsch = [teil(100, 2, 5)[1], e, 60 // 2]
    assert tt not in falsch and len(set(falsch)) == 3
    t.append(mc("Wie viele Minuten sind 2/5 h?", f"{tt} min", [f"{x} min" for x in falsch], C, lesen=[T_STUNDE, T_FEHLER],
                info=f"1 h = 60 min. {weg(60, 2, 5, 'min')}. {falsch[0]} min wäre mit 100 min gerechnet, eine Stunde hat aber 60 min. "
                     f"{e} min ist erst ein Fünftel. Bei {falsch[2]} min wurde durch den Zähler 2 geteilt."))
    # C6: Sekunden
    e, tt = teil(180, 5, 6)
    t.append(kurz_zahl("Wie viele Sekunden sind 5/6 von 3 min?", tt, C, einheit="s", lesen=T_EINHEIT,
                       tipp="1 min = 60 s. Wie viele Sekunden haben 3 min?",
                       info=f"3 min = 3 · 60 s = 180 s. {weg(180, 5, 6, 's')}."))
    # C7: Anteil einer Stunde, drei Zeiträume
    zeiten = [("9:00", "9:15"), ("10:20", "10:50"), ("7:10", "7:50")]
    txt, inf = [], []
    for i, (v, b) in enumerate(zeiten):
        m, f = stunde(v, b)
        txt.append(f"{'abc'[i]}) von {v} Uhr bis {b} Uhr: {LW(f)} h")
        inf.append(f"{'abc'[i]}) {m} min, {m}/60 = {T(f)}.")
    t.append(luecke("Welcher Anteil einer Stunde ist vergangen? Kürze vollständig.", "\n".join(txt), C, wortbank=False, lesen=T_STUNDE,
                    info="Minuten zählen, über 60 schreiben, vollständig kürzen. " + " ".join(inf)))
    # C8: Uhr
    m, f = 45 - 10, Fraction(45 - 10, 60)
    assert (m, f) == (35, Fraction(7, 12))
    t.append(luecke("Der blaue Teil der Uhr zeigt, wie viel Zeit vergangen ist. Kürze den Anteil vollständig.", f"a) Es sind {L(m)} Minuten.\nb) Das ist {LW(f)} Stunde.", C,
                    wortbank=False, lesen=T_STUNDE, bild=svg_uhr(10, 45),
                    bildAlt="Eine Uhr mit den Zahlen 1 bis 12. Ein Teil des Zifferblatts ist blau. Wo er beginnt und endet, siehst du im Bild.",
                    tipp="Von einer Zahl auf der Uhr zur nächsten sind es 5 Minuten.",
                    info=f"Der blaue Teil geht von der 2 bis zur 9. Das sind 7 Schritte zu 5 Minuten, also {m} Minuten. {m}/60 gekürzt durch 5 ist {T(f)}."))
    # C9: über die volle Stunde (mc)
    m, f = stunde("8:45", "9:05")
    falsch = ["2/3", "1/6", "1/2"]
    mc_falsch_pruefen(f, falsch)
    t.append(mc("Welcher Anteil einer Stunde ist es von 8:45 Uhr bis 9:05 Uhr?", T(f), falsch, C, lesen=T_STUNDE,
                tipp="Zähle zuerst bis 9:00 Uhr, dann weiter.",
                info=f"Bis 9:00 Uhr sind es 15 min, dann noch 5 min. Zusammen {m} min. {m}/60 = {T(f)}. "
                     "2/3 wären 40 min: Wer 45 − 5 rechnet, zählt falsch."))
    # C10: falsch
    m, f = stunde("14:35", "14:50")
    assert f == Fraction(1, 4) != Fraction(1, 3)
    t.append(tf("Von 14:35 Uhr bis 14:50 Uhr vergeht 1/3 Stunde.", False, C, lesen=T_STUNDE,
                info=f"Falsch. Es sind {m} Minuten. {m}/60 = {T(f)}. Es ist also eine Viertelstunde. 1/3 Stunde wären 20 Minuten."))
    return t


def block_d():
    t = []
    # D1
    e, tt = teil(45, 4, 9)
    t.append(kurz_zahl("Im Sportverein sind 45 Kinder. 4/9 davon spielen Fußball. Wie viele Kinder spielen Fußball?", tt, D, einheit="Kinder",
                       info=f"Das Ganze sind 45 Kinder, der Anteil ist 4/9. {weg(45, 4, 9, 'Kinder')}."))
    # D2: Jungen und Mädchen
    e, j = teil(32, 3, 8)
    mz, mn = 8 - 3, 8
    assert 32 - j == teil(32, mz, mn)[1] and ist_voll(mz, mn)
    t.append(luecke("In der Klasse 6c sind 32 Kinder. 3/8 sind Jungen, der Rest sind Mädchen. Berechne. Gib den Anteil der Mädchen vollständig gekürzt an.",
                    f"a) Jungen: {L(j)}\nb) Mädchen: {L(32 - j)}\nc) Anteil der Mädchen: {L(mz, mn)}", D, wortbank=False,
                    info=f"Jungen: {weg(32, 3, 8, 'Kinder')}. Mädchen: 32 − {j} = {32 - j}. "
                         f"Anteil der Mädchen: 8 − 3 = {mz}, also {fr(mz, mn)}. Zweiter Weg: 32 : 8 = {e}, {e} · {mz} = {32 - j}."))
    # D3: sparen und ausgeben
    e, s = teil(36, 5, 9)
    t.append(luecke("Noah bekommt 36 € Taschengeld. Er spart 5/9 davon. Den Rest gibt er aus. Berechne.",
                    f"a) Er spart {L(s)} €.\nb) Er gibt {L(36 - s)} € aus.", D, wortbank=False,
                    info=f"Gespart: {weg(36, 5, 9, '€')}. Ausgegeben: 36 € − {s} € = {36 - s} €. Oder: 4/9 von 36 € = {e} € · 4 = {e * 4} €."))
    assert e * 4 == 36 - s
    # D4: was fehlt noch?
    e, s = teil(240, 5, 8)
    assert teil(240, 3, 8)[1] == 240 - s
    t.append(kurz_zahl("Emma möchte ein Fahrrad für 240 € kaufen. Sie hat schon 5/8 davon gespart. Wie viel Geld fehlt noch?", 240 - s, D, einheit="€",
                       tipp="Berechne erst, wie viel sie schon hat. Oder überlege, welcher Anteil noch fehlt.",
                       info=f"Gespart: {weg(240, 5, 8, '€')}. Es fehlen 240 € − {s} € = {240 - s} €. Oder: Es fehlen 3/8, also {e} € · 3 = {240 - s} €."))
    # D5: freie Plätze (mc)
    e, b = teil(48, 3, 4)
    frei_ = 48 - b
    falsch = [b, 48 // 3, 48 - 3]
    assert frei_ not in falsch and len(set(falsch)) == 3
    t.append(mc("Ein Bus hat 48 Plätze. 3/4 der Plätze sind besetzt. Wie viele Plätze sind frei?", f"{frei_} Plätze", [f"{x} Plätze" for x in falsch], D,
                lesen=[T_REST, T_FEHLER],
                info=f"Besetzt: {weg(48, 3, 4, 'Plätze')}. Frei: 48 − {b} = {frei_}. Oder: 1/4 ist frei, 48 : 4 = {frei_}. "
                     f"{b} Plätze sind die besetzten Plätze, gefragt ist aber nach den freien."))
    # D6: zwei Wege (frei)
    e, j = teil(35, 2, 7)
    assert 35 - j == teil(35, 5, 7)[1] == 25
    t.append(frei("In einem Chor singen 35 Kinder. 2/7 davon sind Jungen. Wie viele Mädchen singen im Chor? Zeige zwei Rechenwege.",
                  f"Weg 1: Jungen: 35 : 7 = {e}, {e} · 2 = {j}. Mädchen: 35 − {j} = {35 - j}. "
                  f"Weg 2: Die Mädchen sind 5/7. 35 : 7 = {e}, {e} · 5 = {35 - j}. Im Chor singen {35 - j} Mädchen.",
                  [f"Ergebnis: {35 - j} Mädchen.", f"Weg 1: erst die Jungen ({j}), dann 35 − {j}.", f"Weg 2: Anteil der Mädchen 5/7, dann 35 : 7 · 5."], 3, D))
    # D7: Teil und Rest verwechselt (falsch)
    e, bus = teil(60, 2, 5)
    assert bus == 24 and 60 - bus == 36
    t.append(tf("Von 60 Kindern fahren 2/5 mit dem Bus. Also fahren 24 Kinder nicht mit dem Bus.", False, D, lesen=[T_REST, T_FEHLER],
                info=f"Falsch. {weg(60, 2, 5, 'Kinder')}. So viele fahren mit dem Bus. Nicht mit dem Bus fahren 60 − {bus} = {60 - bus} Kinder."))
    # D8: zwei Anteile und Rest
    G = 80
    e1, s_ = teil(G, 1, 4)
    e2, v = teil(G, 2, 5)
    z = G - s_ - v
    assert z > 0 and Fraction(z, G) == 1 - Fraction(1, 4) - Fraction(2, 5)
    t.append(luecke(f"Auf einem Fest gibt es {G} Muffins. 1/4 davon sind Schoko-Muffins, 2/5 sind Vanille-Muffins. Der Rest sind Zitronen-Muffins. Berechne.",
                    f"a) Schoko: {L(s_)} Muffins\nb) Vanille: {L(v)} Muffins\nc) Zitrone: {L(z)} Muffins", D, wortbank=False,
                    tipp="Berechne zuerst Schoko und Vanille. Der Rest ist Zitrone.",
                    info=f"Schoko: {G} : 4 = {s_}. Vanille: {G} : 5 = {e2}, {e2} · 2 = {v}. Zitrone: {G} − {s_} − {v} = {z}."))
    return t


def block_e():
    t = []
    # E1
    txt, inf = zeilen_teil([(5, 6, 72, "€"), (3, 8, 56, "kg"), (7, 10, 150, "m")])
    t.append(luecke("Berechne den Teil.", txt, E, wortbank=False, lesen=T_TEIL, info="Ganzes : Nenner · Zähler. " + inf))
    # E2: Pfeilbild
    e, tt = teil(84, 5, 7)
    t.append(luecke("Fülle das Pfeilbild aus.", f"a) Mitte: {L(e)} km\nb) Teil: {L(tt)} km", E, wortbank=False, lesen=T_PFEIL,
                    bild=svg_pfeilbild("84 km", (5, 7), "?", "?"),
                    bildAlt="Pfeilbild: oben links das Ganze 84 km, oberer Pfeil davon 5/7. Mitte und Teil fehlen.",
                    info=f"{weg(84, 5, 7, 'km')}."))
    # E3: Einheiten
    items = [(7, 10, "1 h", 60, "min"), (3, 8, "1 t", 1000, "kg"), (3, 5, "2 m", 200, "cm")]
    txt, inf = [], []
    for i, (z, n, ganz, k, e2) in enumerate(items):
        _, tt = teil(k, z, n)
        txt.append(f"{'abc'[i]}) {fr(z, n)} von {ganz} = {L(tt)} {e2}")
        inf.append(f"{'abc'[i]}) {ganz} = {k} {e2}, {weg(k, z, n, e2)}.")
    t.append(luecke("Rechne zuerst in die kleinere Einheit um. Berechne dann den Teil.", "\n".join(txt), E, wortbank=False, lesen=T_EINHEIT,
                    info=" ".join(inf)))
    # E4: Anteil einer Stunde
    zeiten = [("11:05", "11:30"), ("16:50", "17:35")]
    txt, inf = [], []
    for i, (v, b) in enumerate(zeiten):
        m, f = stunde(v, b)
        txt.append(f"{'ab'[i]}) von {v} Uhr bis {b} Uhr: {LW(f)} h")
        inf.append(f"{'ab'[i]}) {m} min, {m}/60 = {T(f)}.")
    assert [stunde(v, b)[1] for v, b in zeiten] == [Fraction(5, 12), Fraction(3, 4)]
    t.append(luecke("Welcher Anteil einer Stunde ist vergangen? Kürze vollständig.", "\n".join(txt), E, wortbank=False, lesen=T_STUNDE,
                    tipp="Bei b) zählst du zuerst bis 17:00 Uhr.",
                    info="Minuten zählen, über 60 schreiben, vollständig kürzen. " + " ".join(inf) + " Bei b): bis 17:00 Uhr 10 min, dann noch 35 min."))
    # E5: Rest
    e, rad = teil(480, 5, 12)
    t.append(kurz_zahl("Eine Schule hat 480 Kinder. 5/12 davon kommen mit dem Fahrrad. Wie viele Kinder kommen nicht mit dem Fahrrad?", 480 - rad, E,
                       einheit="Kinder", lesen=T_REST,
                       info=f"Mit dem Fahrrad: {weg(480, 5, 12, 'Kinder')}. Nicht mit dem Fahrrad: 480 − {rad} = {480 - rad}. "
                            f"Oder: 7/12 von 480 = {e} · 7 = {e * 7}."))
    assert e * 7 == 480 - rad
    # E6: wann umrechnen? (mehrere richtig)
    opts = [(2, 3, 1, "h", True), (2, 5, 3, "km", True), (3, 4, 8, "h", False), (2, 5, 20, "km", False)]
    for z, n, g, _, muss in opts:
        assert (g % n != 0) == muss
    t.append(mc("Bei welchen Aufgaben musst du zuerst in eine kleinere Einheit umrechnen? Es können mehrere Antworten richtig sein.",
                [f"{fr(z, n)} von {g} {e1}" for z, n, g, e1, m in opts if m], [f"{fr(z, n)} von {g} {e1}" for z, n, g, e1, m in opts if not m], E,
                lesen=T_EINHEIT,
                info="Umrechnen musst du, wenn das Ganze nicht glatt durch den Nenner geht. 1 : 3 und 3 : 5 gehen nicht glatt. "
                     f"Also: 1 h = 60 min, 2/3 davon sind {teil(60, 2, 3)[1]} min. 3 km = 3000 m, 2/5 davon sind {teil(3000, 2, 5)[1]} m. "
                     f"8 h : 4 = 2 h und 20 km : 5 = 4 km gehen glatt."))
    # E7: Bens Fehler (frei)
    assert teil(100, 3, 4)[1] == 75 and teil(60, 3, 4)[1] == 45
    t.append(frei("Ben rechnet: 3/4 h sind 75 min, denn 100 : 4 · 3 = 75. Erkläre seinen Fehler und rechne richtig.",
                  "Ben hat mit 100 Minuten gerechnet. Eine Stunde hat aber 60 Minuten. Richtig: 60 min : 4 = 15 min, 15 min · 3 = 45 min. 3/4 h sind 45 min.",
                  ["Fehler: Eine Stunde hat 60 min, nicht 100 min.", "Richtig gerechnet: 60 : 4 · 3 = 45, also 45 min."], 2, E, lesen=[T_EINHEIT, T_FEHLER]))
    # E8: wahr
    e, hund = teil(24, 5, 8)
    assert 24 - hund == 9
    t.append(tf("In einer Gruppe sind 24 Kinder. 5/8 davon haben ein Haustier. Dann haben 9 Kinder kein Haustier.", True, E, lesen=T_REST,
                info=f"Richtig. Mit Haustier: {weg(24, 5, 8, 'Kinder')}. Ohne Haustier: 24 − {hund} = {24 - hund}. Oder: 3/8 von 24 = {e} · 3 = {e * 3}."))
    # E9: Film
    e, vorbei = teil(120, 3, 8)
    t.append(luecke("Ein Film dauert 2 h. 3/8 des Films sind schon vorbei. Berechne.", f"a) Vorbei sind {L(vorbei)} min.\nb) Der Film läuft noch {L(120 - vorbei)} min.", E,
                    wortbank=False, lesen=[T_EINHEIT, T_REST], tipp="Rechne die 2 h zuerst in Minuten um.",
                    info=f"2 h = 120 min. Vorbei: {weg(120, 3, 8, 'min')}. Noch: 120 min − {vorbei} min = {120 - vorbei} min."))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), aufgaben(), hinweis=HINWEIS, min_aufgaben=40)
    assert 40 <= len(p["aufgaben"]) <= 48, len(p["aufgaben"])
    nachlesen(p, {A: T_TEIL, B: T_PFEIL, C: [T_EINHEIT, T_STUNDE], D: T_REST, E: [T_TEIL, T_EINHEIT, T_REST, T_STUNDE]})
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
