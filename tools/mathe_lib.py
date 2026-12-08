"""Hilfen für Mathe-Lernpakete (Klasse 6, Brüche): Paketbau, Prüfungen und Zeichnungen (SVG).

Baut auf geo_lib.py auf (mc, tf, kurz, luecke, zuordnen, reihenfolge, frei, lb, check_pack).
Alle Rechnungen laufen über fractions.Fraction und werden mit assert geprüft.
Anders als bei den Geschichte-Paketen wird `nachsicht` NICHT gesetzt: Die Nachsicht der App entfernt „/“ und Leerzeichen,
dann würde bei einer Texteingabe „34“ für „3/4“ gelten. Brüche werden deshalb in zwei Feldern (Zähler, Nenner) eingegeben.
"""
import math
import re
from fractions import Fraction

from geo_lib import *                      # noqa: F401,F403  (mc, tf, kurz, luecke, zuordnen, reihenfolge, frei, lb, check_pack ...)
from geo_lib import _svg, _label, _gaps, _arrow    # noqa: F401
from gesch_lib import _normalisiere, punkte_von   # noqa: F401  (Listen-Absätze, Punkte wie in der App)

FACH = "Mathe"

import geo_lib as _g


def _mit_lesen(f):
    """Baustein von geo_lib um das Aufgabenfeld "lesen" ergänzen (Titel oder Liste von Titeln eines Lernblatt-Abschnitts)."""
    def w(*a, lesen=None, **k):
        t = f(*a, **k)
        if lesen is not None:
            t["lesen"] = lesen
        return t
    w.__name__ = f.__name__
    return w


mc, tf, kurz, luecke, zuordnen, reihenfolge, frei = (_mit_lesen(getattr(_g, n)) for n in ("mc", "tf", "kurz", "luecke", "zuordnen", "reihenfolge", "frei"))


def bruch(z, n):
    """Text eines Bruchs: 3/4"""
    return f"{z}/{n}"


def ggt(a, b):
    return math.gcd(a, b)


def pack(id, titel, beschreibung, lernblatt, aufgaben, hinweis=None):
    """Ein Mathe-Paket für Joel und Dario. Jede Aufgabe außer frei braucht ein info (Regel vom 04.11.2026)."""
    for i, t in enumerate(aufgaben, 1):
        if t["typ"] != "frei":
            assert t.get("info", "").strip(), f"{id} Aufgabe {i}: info fehlt ({t['frage'][:50]})"
    p = {"typ": "lernpaket", "version": 1, "person": ["joel", "dario", "lio", "luca"], "id": id, "titel": titel,
         "fach": FACH, "klasse": "6", "beschreibung": beschreibung}
    if hinweis:
        p["hinweis"] = hinweis
    p["lernblatt"] = lernblatt
    p["aufgaben"] = aufgaben
    p = _normalisiere(p)
    check_pack(p)
    return p


def nachlesen(p, bloecke):
    """Setzt p["nachlesen"] (Aufgabenblock -> Titel eines Lernblatt-Abschnitts oder Liste) und prüft alles."""
    titel = {s["titel"] for s in p["lernblatt"]}
    vorhanden = {t["abschnitt"] for t in p["aufgaben"]}
    assert vorhanden == set(bloecke), (p["id"], "Blöcke ohne Verweis / Verweis ohne Block:", vorhanden ^ set(bloecke))
    for b, r in bloecke.items():
        for x in (r if isinstance(r, list) else [r]):
            assert x in titel, f"{p['id']} Block „{b}“: Abschnitt „{x}“ fehlt im Lernblatt ({sorted(titel)})"
    for i, t in enumerate(p["aufgaben"], 1):
        if "lesen" in t:
            for x in (t["lesen"] if isinstance(t["lesen"], list) else [t["lesen"]]):
                assert x in titel, f"{p['id']} Aufgabe {i}: lesen „{x}“ fehlt im Lernblatt"
    p["nachlesen"] = bloecke
    return p


# ------------------------------------------------------------------ Zeichnungen

BLAU, BLAU_HELL = "#3b6ea5", "#bcd6ee"
ORANGE = "#e2701a"


def _bruch_svg(x, y, z, n, size=20, fill="#222", bold=True):
    """Gestapelter Bruch, Mitte bei x, Bruchstrich bei y. Gibt SVG-Text zurück."""
    w = max(len(str(z)), len(str(n))) * size * 0.62 + 10
    wt = "bold" if bold else "normal"
    return (f'<text x="{x}" y="{y - 5}" font-size="{size}" font-weight="{wt}" fill="{fill}" text-anchor="middle">{z}</text>'
            f'<line x1="{x - w / 2:.1f}" y1="{y}" x2="{x + w / 2:.1f}" y2="{y}" stroke="{fill}" stroke-width="2.2"/>'
            f'<text x="{x}" y="{y + size + 1}" font-size="{size}" font-weight="{wt}" fill="{fill}" text-anchor="middle">{n}</text>')


def _bogen(x1, y1, x2, y2, hoch, farbe=ORANGE):
    """Gebogener Pfeil von (x1,y1) nach (x2,y2); hoch>0: Bogen nach oben, <0: nach unten. Spitze am Ende."""
    cx, cy = (x1 + x2) / 2, min(y1, y2) - hoch if hoch > 0 else max(y1, y2) - hoch
    # Richtung am Ende für die Pfeilspitze
    dx, dy = x2 - cx, y2 - cy
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    s = 11
    a = (x2 - s * ux + 0.55 * s * px, y2 - s * uy + 0.55 * s * py)
    b = (x2 - s * ux - 0.55 * s * px, y2 - s * uy - 0.55 * s * py)
    return (f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" fill="none" stroke="{farbe}" stroke-width="3"/>'
            f'<polygon points="{x2},{y2} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{farbe}"/>')


def svg_streifen(zeilen, breite=520, titel_links=True):
    """Bruchstreifen untereinander, alle gleich lang. zeilen: [(Zähler, Nenner)] oder [(Zähler, Nenner, 'Beschriftung')].

    Zeilen mit Beschriftung None zeigen links keinen Bruch (für Aufgaben, in denen man den Bruch ablesen soll);
    eine Beschriftung aus Buchstaben (A, B) steht dann links als Buchstabe.
    """
    x0, h, abst = 100, 40, 70
    H = 24 + len(zeilen) * abst
    g = []
    for i, z in enumerate(zeilen):
        zz, nn = z[0], z[1]
        lab = z[2] if len(z) > 2 else "bruch"
        y = 20 + i * abst
        w = breite / nn
        for k in range(nn):
            fill = BLAU if k < zz else "#ffffff"
            g.append(f'<rect x="{x0 + k * w:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{fill}" stroke="#222" stroke-width="2"/>')
        if lab == "bruch":
            g.append(_bruch_svg(48, y + h / 2 - 2, zz, nn, size=22))
        elif lab:
            g.append(_label(48, y + h / 2 + 8, lab, size=26, weight="bold"))
    return _svg(x0 + breite + 20, H, ''.join(g))


def svg_rechenweg(z, n, op, k):
    """z/n --(·k)--> Ergebnis. op '·' (Erweitern) oder ':' (Kürzen). Oben und unten ein Pfeil mit „· k“ bzw. „: k“."""
    if op == "·":
        z2, n2 = z * k, n * k
    else:
        assert z % k == 0 and n % k == 0, (z, n, k)
        z2, n2 = z // k, n // k
    assert Fraction(z, n) == Fraction(z2, n2)
    xa, xb, y = 170, 430, 108
    g = [_bruch_svg(xa, y, z, n, size=34), _label((xa + xb) / 2, y + 12, "=", size=40, weight="bold"),
         _bruch_svg(xb, y, z2, n2, size=34)]
    g.append(_bogen(xa + 56, y - 46, xb - 56, y - 46, 36))
    g.append(_bogen(xa + 56, y + 52, xb - 56, y + 52, -36))
    g.append(_label((xa + xb) / 2, y - 76, f"{op} {k}", size=28, weight="bold", fill=ORANGE))
    g.append(_label((xa + xb) / 2, y + 104, f"{op} {k}", size=28, weight="bold", fill=ORANGE))
    return _svg(600, 232, ''.join(g))


def svg_zahlenstrahl12(markiert):
    """Zahlenstrahl von 0 bis 1 in Zwölfteln. markiert: Liste von Brüchen (Fraction), die oben gekürzt beschriftet werden."""
    x0, x1, ay = 40, 720, 130
    X = lambda f: x0 + float(f) * (x1 - x0)
    g = [f'<line x1="{x0 - 16}" y1="{ay}" x2="{x1 + 22}" y2="{ay}" stroke="#222" stroke-width="3"/>']
    for k in range(13):
        x = X(Fraction(k, 12))
        g.append(f'<line x1="{x:.1f}" y1="{ay - 11}" x2="{x:.1f}" y2="{ay + 11}" stroke="#222" stroke-width="2"/>')
        g.append(_label(round(x, 1), ay + 34, f"{k}/12" if k not in (0, 12) else ("0" if k == 0 else "1"), size=15, weight="bold" if k in (0, 12) else "normal"))
    for f in markiert:
        assert (f * 12).denominator == 1
        x = X(f)
        g.append(f'<line x1="{x:.1f}" y1="{ay}" x2="{x:.1f}" y2="{ay - 40}" stroke="{ORANGE}" stroke-width="2.5"/>')
        g.append(f'<circle cx="{x:.1f}" cy="{ay}" r="6" fill="{ORANGE}"/>')
        g.append(_bruch_svg(round(x, 1), ay - 62, f.numerator, f.denominator, size=20, fill=ORANGE))
    return _svg(760, 180, ''.join(g))


# ====================================================================== Erweiterung für die Mathearbeit am 15.12.2026 (Brüche, 6 Themen)
# Schreibweisen (für alle Pakete gleich, siehe mathe-klasse-6-fakten.md im Projekt):
#   Bruch im Text:          3/4
#   gemischte Zahl im Text: 2 3/4   (natürliche Zahl, Leerzeichen, echter Bruch)
#   Eingabe Bruch:          {{3}}/{{4}}          -> 2 Lücken (2 Punkte)
#   Eingabe gemischte Zahl: {{2}} {{3}}/{{4}}    -> 3 Lücken
#   In einer Lücke steht immer nur eine ganze Zahl (nie „3/4“ in einer Lücke, nie Komma-Zahlen ohne Absprache).

def B(z, n):
    """Ungekürzter Bruch als Paar (z, n), z. B. B(6, 8). Fraction würde sofort kürzen, deshalb Paare für „wie geschrieben“."""
    assert isinstance(z, int) and isinstance(n, int) and n > 0 and z >= 0, (z, n)
    return (z, n)


def wert(x):
    """Wert als Fraction aus (z, n), 'z/n', 'g z/n', int oder Fraction."""
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, tuple):
        return Fraction(x[0], x[1])
    s = str(x).strip()
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        g, z, n = map(int, m.groups())
        assert 0 < z < n, f"gemischte Zahl mit unechtem Bruchteil: {s}"
        return g + Fraction(z, n)
    m = re.fullmatch(r"(\d+)/(\d+)", s)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    assert re.fullmatch(r"\d+", s), s
    return Fraction(int(s))


def gemischt(f):
    """Fraction -> (Ganze, Zähler, Nenner) mit vollständig gekürztem Bruchteil; Zähler 0, wenn f ganz ist."""
    f = Fraction(f)
    assert f >= 0
    g = f.numerator // f.denominator
    r = f - g
    return g, r.numerator, r.denominator


def T(x, form="auto"):
    """Text einer Zahl. x: Fraction/int (wird gekürzt) oder (z, n) (bleibt wie geschrieben).
    form: 'auto' (Fraction: >1 als gemischte Zahl, ganz als Zahl), 'bruch' (immer z/n), 'gemischt' (g z/n)."""
    if isinstance(x, tuple):
        z, n = x
        if form == "gemischt":
            g, r = divmod(z, n)
            return f"{g} {r}/{n}" if g and r else (str(g) if not r else f"{r}/{n}")
        return f"{z}/{n}"
    f = Fraction(x)
    if form == "bruch":
        return f"{f.numerator}/{f.denominator}"
    g, z, n = gemischt(f)
    if z == 0:
        return str(g)
    if g == 0:
        return f"{z}/{n}"
    return f"{g} {z}/{n}"


def GT(g, z, n):
    """Text einer gemischten Zahl, wie geschrieben (Bruchteil muss echt sein, darf ungekürzt sein): GT(2, 6, 8) -> '2 6/8'."""
    assert 0 < z < n and g >= 1, (g, z, n)
    return f"{g} {z}/{n}"


def L(*zahlen):
    """Lücke(n) für Zahlen: L(3, 4) -> '{{3}}/{{4}}', L(2, 3, 4) -> '{{2}} {{3}}/{{4}}', L(5) -> '{{5}}'."""
    for z in zahlen:
        assert isinstance(z, int), zahlen
    if len(zahlen) == 1:
        return f"{{{{{zahlen[0]}}}}}"
    if len(zahlen) == 2:
        return f"{{{{{zahlen[0]}}}}}/{{{{{zahlen[1]}}}}}"
    assert len(zahlen) == 3 and 0 < zahlen[1] < zahlen[2], zahlen
    return f"{{{{{zahlen[0]}}}}} {{{{{zahlen[1]}}}}}/{{{{{zahlen[2]}}}}}"


def LW(f, form="auto"):
    """Lücken für einen WERT (Fraction), vollständig gekürzt: 'auto' (echter Bruch z/n, >1 gemischt g z/n, ganze Zahl eine Lücke),
    'bruch' (immer z/n, auch unecht). Die Aufgabe muss die verlangte Form nennen (z. B. „vollständig gekürzt, als gemischte Zahl“)."""
    f = Fraction(f)
    if form == "bruch":
        return L(f.numerator, f.denominator)
    g, z, n = gemischt(f)
    if z == 0:
        return L(g)
    if g == 0:
        return L(z, n)
    return L(g, z, n)


FORM_AUTO = "Kürze vollständig. Ist das Ergebnis größer als 1, schreibe es als gemischte Zahl."


def kgv(a, b):
    return a * b // math.gcd(a, b)


def hauptnenner(*nenner):
    h = 1
    for n in nenner:
        h = kgv(h, n)
    return h


def erweitert(z, n, k):
    """(z·k, n·k) mit Prüfung."""
    assert k >= 2 and Fraction(z * k, n * k) == Fraction(z, n)
    return z * k, n * k


def gekuerzt(z, n, k):
    """(z:k, n:k) mit Prüfung."""
    assert k >= 2 and z % k == 0 and n % k == 0, (z, n, k)
    return z // k, n // k


def ist_voll(z, n):
    return math.gcd(z, n) == 1


def zeichen(a, b):
    """Vergleichszeichen für zwei Werte (alles, was wert() versteht)."""
    a, b = wert(a), wert(b)
    return "<" if a < b else (">" if a > b else "=")


def mc_falsch_pruefen(richtig_wert, falsch_texte):
    """Prüft, dass kein falsches Auswahl-Wort denselben Wert hat wie die richtige Antwort."""
    for f in falsch_texte:
        assert wert(f) != Fraction(richtig_wert), f"Ablenker {f} hat denselben Wert wie die Lösung {richtig_wert}"


def pruefe_mathe_luecken(p):
    """In Mathe-Lücken stehen nur ganze Zahlen oder die Zeichen <, >, =; Brüche werden in zwei Felder getippt."""
    for i, t in enumerate(p["aufgaben"], 1):
        if t["typ"] != "luecke":
            continue
        for g in _gaps(t["text"]):
            for a in g.split("|"):
                a = a.strip()
                ok = re.fullmatch(r"\d+", a) or a in ("<", ">", "=") or ("wortbank" in t)
                assert ok, f"{p['id']} Aufgabe {i}: Lücke „{a}“ ist keine ganze Zahl (Brüche in zwei Felder: L(z, n))"
        if "wortbank" not in t:
            assert not t.get("nachsicht"), f"{p['id']} Aufgabe {i}: bei Mathe-Zahlenlücken keine nachsicht"


def pack_arbeit(id, titel, beschreibung, lernblatt, aufgaben, hinweis=None, min_aufgaben=None):
    """Paket der Mathearbeit 15.12.2026. termin, reihenfolge, gruppe, dauerhaft, probe und karte setzt build_mathearbeit.py."""
    if min_aufgaben:
        assert len(aufgaben) >= min_aufgaben, f"{id}: nur {len(aufgaben)} Aufgaben (Ziel {min_aufgaben})"
    p = pack(id, titel, beschreibung, lernblatt or [], aufgaben, hinweis=hinweis)
    if not lernblatt:
        del p["lernblatt"]
    pruefe_mathe_luecken(p)
    return p


# ------------------------------------------------------------------ weitere Zeichnungen

ORANGE_HELL = "#f6c48a"


def _sektor(cx, cy, r, a0, a1, fill):
    """Kreissektor von Winkel a0 bis a1 (Grad, 0 = oben, im Uhrzeigersinn)."""
    def pt(a):
        rad = math.radians(a - 90)
        return cx + r * math.cos(rad), cy + r * math.sin(rad)
    x0, y0 = pt(a0)
    x1, y1 = pt(a1)
    gross = 1 if (a1 - a0) > 180 else 0
    return (f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {gross} 1 {x1:.1f},{y1:.1f} Z" '
            f'fill="{fill}" stroke="#222" stroke-width="2"/>')


def svg_kreise(ganze, r=70, farbe=BLAU, beschriftung=None):
    """Ein oder mehrere Kreise („Pizzen“) nebeneinander. ganze: [(n, k)] = Kreis in n gleiche Stücke, k davon gefärbt.
    beschriftung: optional Liste von Texten unter den Kreisen (z. B. „A“, „B“)."""
    abst = 2 * r + 30
    W = 20 + len(ganze) * abst
    H = 2 * r + (60 if beschriftung else 30)
    g = []
    for i, (n, k) in enumerate(ganze):
        assert 1 <= n <= 24 and 0 <= k <= n, (n, k)
        cx, cy = 10 + r + 15 + i * abst, r + 15
        if n == 1:
            g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{farbe if k else "#fff"}" stroke="#222" stroke-width="2"/>')
        else:
            for j in range(n):
                g.append(_sektor(cx, cy, r, 360 * j / n, 360 * (j + 1) / n, farbe if j < k else "#ffffff"))
        if beschriftung:
            g.append(_label(cx, 2 * r + 50, beschriftung[i], size=22, weight="bold"))
    return _svg(W, H, ''.join(g))


def svg_raster(zeilen, spalten, gefaerbt, zelle=40, farbe=BLAU):
    """Rechteck aus zeilen x spalten Kästchen; gefaerbt: Menge von Nummern (0 .. zeilen*spalten-1, zeilenweise) oder Zahl k (erste k Kästchen)."""
    if isinstance(gefaerbt, int):
        gefaerbt = set(range(gefaerbt))
    gefaerbt = set(gefaerbt)
    assert all(0 <= x < zeilen * spalten for x in gefaerbt)
    g = []
    for r_ in range(zeilen):
        for c in range(spalten):
            idx = r_ * spalten + c
            fill = farbe if idx in gefaerbt else "#ffffff"
            g.append(f'<rect x="{10 + c * zelle}" y="{10 + r_ * zelle}" width="{zelle}" height="{zelle}" fill="{fill}" stroke="#222" stroke-width="2"/>')
    return _svg(20 + spalten * zelle, 20 + zeilen * zelle, ''.join(g))


def _kasten(x, y, text, w=None, size=24, fill="#ffffff", rand="#222", farbe="#222"):
    """Kasten mit Text (Mitte x, y). text '?' oder '' zeigt einen leeren grauen Kasten (Lücke)."""
    w = w or max(70, len(text) * size * 0.62 + 24)
    h = size + 20
    if text in ("?", ""):
        return f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h}" rx="6" fill="#e3e3e3" stroke="#999" stroke-width="2"/>' + \
            (_label(x, y + size * 0.36, "?", size=size, weight="bold", fill="#777") if text == "?" else "")
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h}" rx="6" fill="{fill}" stroke="{rand}" stroke-width="2"/>'
            + _label(x, y + size * 0.36, text, size=size, weight="bold", fill=farbe))


def svg_pfeilbild(ganzes, anteil, teil, mitte, unten_links=None, unten_rechts=None):
    """Pfeilbild wie im Buch: Ganzes --davon z/n--> Teil; unten über einen Zwischenwert: „: n“ und „· z“.
    ganzes, teil, mitte: Texte (z. B. '36 km'); '?' zeichnet einen leeren Kasten mit Fragezeichen.
    anteil: (z, n) oder Text wie '?'. unten_links/unten_rechts: Texte an den unteren Pfeilen (Standard ': n' und '· z')."""
    if isinstance(anteil, tuple):
        z, n = anteil
        ul = unten_links or f": {n}"
        ur = unten_rechts or f"· {z}"
    else:
        ul, ur = unten_links or "?", unten_rechts or "?"
    W, H = 640, 260
    xa, xb, y = 120, 520, 70
    xm, ym = 320, 200
    g = [_kasten(xa, y, ganzes), _kasten(xb, y, teil), _kasten(xm, ym, mitte)]
    g.append(_arrow(xa + 75, y, xb - 75, y, color=BLAU, w=3))
    if isinstance(anteil, tuple):
        g.append(_label((xa + xb) / 2 - 24, y - 24, "davon", size=20, fill=BLAU))
        g.append(_bruch_svg((xa + xb) / 2 + 34, y - 30, anteil[0], anteil[1], size=18, fill=BLAU))
    else:
        g.append(_label((xa + xb) / 2, y - 20, f"davon {anteil}", size=20, fill=BLAU))
    g.append(_arrow(xa + 20, y + 26, xm - 62, ym - 14, color=ORANGE, w=3))
    g.append(_arrow(xm + 62, ym - 14, xb - 20, y + 26, color=ORANGE, w=3))
    g.append(_label(xa + 40, ym - 30, ul, size=22, weight="bold", fill=ORANGE))
    g.append(_label(xb - 40, ym - 30, ur, size=22, weight="bold", fill=ORANGE))
    return _svg(W, H, ''.join(g))


def svg_zahlenstrahl(bis, teilung, punkte=(), start=0, breite=680):
    """Zahlenstrahl von start bis bis (ganze Zahlen), jede ganze Einheit in `teilung` gleiche Teile.
    punkte: [(Wert, Beschriftung)] — Beschriftung ist ein Text (z. B. 'A') oder None (dann der Wert als Bruch/gemischte Zahl)."""
    x0, x1, ay = 40, 40 + breite, 120
    X = lambda f: x0 + float((Fraction(f) - start) / (bis - start)) * (x1 - x0)
    g = [f'<line x1="{x0 - 14}" y1="{ay}" x2="{x1 + 22}" y2="{ay}" stroke="#222" stroke-width="3"/>',
         f'<polygon points="{x1 + 30},{ay} {x1 + 16},{ay - 7} {x1 + 16},{ay + 7}" fill="#222"/>']
    for k in range((bis - start) * teilung + 1):
        f = start + Fraction(k, teilung)
        x = X(f)
        ganz = f.denominator == 1
        h = 14 if ganz else 8
        g.append(f'<line x1="{x:.1f}" y1="{ay - h}" x2="{x:.1f}" y2="{ay + h}" stroke="#222" stroke-width="{2.5 if ganz else 1.6}"/>')
        if ganz:
            g.append(_label(round(x, 1), ay + 40, str(f.numerator), size=22, weight="bold"))
    for f, lab in punkte:
        f = Fraction(f)
        assert start <= f <= bis and (f * teilung).denominator == 1, (f, teilung)
        x = X(f)
        g.append(f'<circle cx="{x:.1f}" cy="{ay}" r="7" fill="{ORANGE}"/>')
        g.append(f'<line x1="{x:.1f}" y1="{ay - 8}" x2="{x:.1f}" y2="{ay - 34}" stroke="{ORANGE}" stroke-width="2.5"/>')
        if lab is None:
            gg, zz, nn = gemischt(f)
            if zz == 0:
                g.append(_label(round(x, 1), ay - 44, str(gg), size=22, weight="bold", fill=ORANGE))
            elif gg == 0:
                g.append(_bruch_svg(round(x, 1), ay - 64, zz, nn, size=18, fill=ORANGE))
            else:
                g.append(_label(round(x, 1) - 14, ay - 54, str(gg), size=22, weight="bold", fill=ORANGE))
                g.append(_bruch_svg(round(x, 1) + 10, ay - 64, zz, nn, size=16, fill=ORANGE))
        else:
            g.append(_label(round(x, 1), ay - 44, lab, size=22, weight="bold", fill=ORANGE))
    return _svg(x1 + 50, 180, ''.join(g))


def svg_rechnung(zeilen, breite=640):
    """Rechenweg als Bild, Zeile für Zeile. zeilen: Liste von Listen aus Teilen: Zahl/Text (str) oder Bruch (z, n) oder
    gemischte Zahl (g, z, n). Beispiel: [[(1, 4), '+', (2, 5), '=', (5, 20), '+', (8, 20), '=', (13, 20)]]."""
    size = 24
    zh = 86
    g = []
    for zi, teile in enumerate(zeilen):
        y = 52 + zi * zh
        x = 24
        for t in teile:
            if isinstance(t, tuple) and len(t) == 2:
                w = max(len(str(t[0])), len(str(t[1]))) * size * 0.62 + 14
                g.append(_bruch_svg(x + w / 2, y, t[0], t[1], size=size))
                x += w + 10
            elif isinstance(t, tuple) and len(t) == 3:
                gg, z, n = t
                wg = len(str(gg)) * size * 0.62 + 4
                g.append(_label(x + wg / 2, y + 9, str(gg), size=size + 4, weight="bold"))
                x += wg + 2
                w = max(len(str(z)), len(str(n))) * size * 0.62 + 14
                g.append(_bruch_svg(x + w / 2, y, z, n, size=size))
                x += w + 10
            else:
                s = str(t)
                w = len(s) * size * 0.6 + 10
                farbe = ORANGE if s.startswith(("·", ":")) or s.startswith("(") else "#222"
                g.append(_label(x + w / 2, y + 9, s, size=size, weight="bold", fill=farbe))
                x += w + 8
        assert x <= breite + 10, f"Rechnung zu breit ({x:.0f} px): {teile}"
    return _svg(breite, 24 + len(zeilen) * zh, ''.join(g))


def kurz_zahl(frage, zahl, abschnitt, einheit=None, wort=None, **k):
    """Kurzantwort mit einer ganzen Zahl. Mit einheit (z. B. '€', 'g', 'min') steht die Einheit hinter dem Feld;
    getippt werden darf die Zahl allein oder mit Einheit („15“, „15 €“, „15€“)."""
    assert isinstance(zahl, int), zahl
    r = [str(zahl)]
    if einheit:
        r += [f"{zahl} {einheit}", f"{zahl}{einheit}"]
    for w in wort or []:   # z. B. wort=["durch", ":"] erlaubt auch „durch 8“, „: 8“, „:8“
        r += [f"{w} {zahl}", f"{w}{zahl}"] if not w[-1].isalpha() else [f"{w} {zahl}"]
    return kurz(frage, list(dict.fromkeys(r)), abschnitt, einheit=einheit, **k)


# ------------------------------------------------------------------ gleiche Rechnungen finden

def _ohne_luecken(text):
    return re.sub(r"\{\{([^}|]*)[^}]*\}\}", r"\1", text or "")


def rechnungen(text):
    """Rechnungen „A op B“ in einem Text (Lücken durch ihre Lösung ersetzt), mindestens ein Bruch oder eine gemischte Zahl dabei.
    op: + − · : < > = von. Bei + und = ist die Reihenfolge egal, „A > B“ zählt wie „B < A“.
    Gleiche Rechnungen in zwei Aufgaben heißen: dieselbe Aufgabe mit denselben Zahlen."""
    t = _ohne_luecken(text).replace("−", "-").replace("–", "-")
    zahl = r"\d+ \d+/\d+|\d+/\d+|\d+"
    out = set()
    for m in re.finditer(rf"(?=(?<![\d/])(?<!\d )({zahl})(\s*)(\+|-|·|:|<|>|=|von)\s*({zahl})(?![\d/]))", t):
        a, leer, op, b = m.group(1), m.group(2), m.group(3), m.group(4)
        if "/" not in a + b:
            continue
        if op == ":" and not leer:
            continue   # „Hauptnenner 24: 5/8 = …“: Doppelpunkt als Satzzeichen, keine Division
        if op == "=" and re.search(r"(?:[-+·]|\s:)\s*$", t[:m.start()]):
            continue   # „x + A = B“: A = B ist keine eigene Rechnung
        if op == ">":
            a, b, op = b, a, "<"
        if op in "+=":
            a, b = sorted((a, b))
        out.add((a, op, b))
    return out


def aufgaben_text(t):
    teile = [t.get("frage", ""), t.get("text", "")] + [str(x) for x in t.get("antworten", [])]
    teile += [str(x) for paar in t.get("paare", []) for x in (paar if isinstance(paar, (list, tuple)) else paar.values())]
    teile += [str(x) for x in t.get("schritte", [])]
    if t.get("typ") == "kurz":
        teile += [str(x) for x in (t.get("richtig") or [])[:1]]
    return "\n".join(teile)


def gleiche_rechnungen(aufgaben, pakete, mit_lernblatt=True, ausnahmen=()):
    """Liste (Aufgabe-Nr., Paket-ID, Ort, gemeinsame Paare) aller Aufgaben, die eine Rechnung mit einer Aufgabe
    (oder einem Lernblatt-Beispiel) der anderen Pakete teilen. ausnahmen: Paare, die erlaubt sind."""
    treffer = []
    for i, t in enumerate(aufgaben, 1):
        r = rechnungen(aufgaben_text(t)) - set(ausnahmen)
        if not r:
            continue
        for p in pakete:
            for j, u in enumerate(p.get("aufgaben", []), 1):
                g = r & rechnungen(aufgaben_text(u))
                if g:
                    treffer.append((i, p["id"], f"Aufgabe {j}", sorted(g)))
            if mit_lernblatt:
                for s in p.get("lernblatt", []):
                    g = r & rechnungen(s.get("text", "") + "\n" + (s.get("merke") or ""))
                    if g:
                        treffer.append((i, p["id"], f"Lernblatt „{s['titel']}“", sorted(g)))
    return treffer
