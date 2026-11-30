"""Hilfen für die Deutsch-Pakete in Klasse 2: Aufgaben-Bausteine, Bildtafeln (SVG) und Prüfungen.

Eigene Datei, weil deutsch_lib auf Klasse 6 zugeschnitten ist. Aufgaben mit Schreibung zählen hier immer Groß- und Kleinschreibung
(Feld "gross") und haben bewusst keine Nachsicht: In der Klasse 2 ist die richtige Schreibung selbst die Aufgabe.
"""
from geo_lib import mc, tf, kurz, luecke, zuordnen, lb, check_pack, _gaps   # noqa: F401
from gesch_lib import nachlesen, punkte_von   # noqa: F401

PERSON = "aurelio"
FACH = "Deutsch"
KLASSE = "2"
SPRACHE = "de-DE"


def pack(id, titel, beschreibung, lernblatt, aufgaben, hinweis=None):
    p = {"typ": "lernpaket", "version": 1, "person": PERSON, "id": id, "titel": titel, "fach": FACH, "klasse": KLASSE,
         "beschreibung": beschreibung}
    if hinweis:
        p["hinweis"] = hinweis
    if lernblatt:
        p["lernblatt"] = lernblatt
    p["aufgaben"] = aufgaben
    check_pack(p)
    return p


def anfang_gross(s):
    return s[0].upper() + s[1:]


def wahl(frage, optionen, richtig, abschnitt, info, punkte=None):
    """Auswahl mit fester Reihenfolge. richtig: Text (eine Antwort) oder Liste (mehrere)."""
    rl = [richtig] if isinstance(richtig, str) else list(richtig)
    assert len(set(optionen)) == len(optionen) and 2 <= len(optionen) <= 6, optionen
    assert all(r in optionen for r in rl), (frage, rl)
    idx = [optionen.index(r) for r in rl]
    t = {"typ": "mc", "abschnitt": abschnitt, "frage": frage, "info": info, "antworten": list(optionen),
         "richtig": idx[0] if isinstance(richtig, str) else sorted(idx), "mischen": False}
    if punkte:
        t["punkte"] = punkte
    return t


def schreib(frage, richtig, abschnitt, info, vorlesen=None, tipp=None, punkte=None):
    """Wort oder Satz tippen; Groß- und Kleinschreibung zählt. richtig: Text oder Liste erlaubter Schreibungen."""
    t = kurz(frage, richtig, abschnitt, info=info, tipp=tipp)
    t["gross"] = True
    if vorlesen:
        t["vorlesen"] = {"text": vorlesen, "sprache": SPRACHE}
    if punkte:
        t["punkte"] = punkte
    return t


def nomen(frage, loesung, abschnitt, info, tipp=None, punkte=None):
    """Artikel + Nomen tippen. Am Anfang darf der Artikel auch groß sein, das Nomen muss groß sein."""
    art, wort = loesung.split(" ", 1)
    assert art in ("der", "die", "das", "ein", "eine") and wort[0].isupper(), loesung
    return schreib(frage, [loesung, anfang_gross(loesung)], abschnitt, info, tipp=tipp, punkte=punkte)


def tippluecke(frage, text, abschnitt, info, gross=False):
    t = luecke(frage, text, abschnitt, info=info, wortbank=False)
    if gross:
        t["gross"] = True
    return t


# ------------------------------------------------------------------ Bildtafeln

DER, DIE, DAS, TINTE = "#1b5fbf", "#b3261e", "#17703a", "#1d1d1d"
FARBE = {"der": DER, "die": DIE, "das": DAS}
GRUND = ["#fff3e6", "#eaf3ff", "#ecf8ee", "#fdeef0", "#f4efff", "#fff9db"]
BREITE = 420


def txt(x, y, text, groesse=26, farbe=TINTE, fett=True, anker="start"):
    w = "bold" if fett else "normal"
    return f'<text x="{x}" y="{y}" font-size="{groesse}" font-weight="{w}" fill="{farbe}" text-anchor="{anker}">{text}</text>'


def tafel(zeilen):
    """Bunte Zeilen untereinander. zeilen: Liste von (Höhe, [SVG-Teile mit y relativ zur Zeile als Funktion von y])."""
    y, g = 6, []
    for i, (h, teile) in enumerate(zeilen):
        g.append(f'<rect x="6" y="{y}" width="{BREITE - 12}" height="{h}" rx="14" fill="{GRUND[i % len(GRUND)]}"/>')
        g += [f(y) for f in teile]
        y += h + 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BREITE} {y - 2}" width="{BREITE}" height="{y - 2}" '
            f'font-family="Arial,Helvetica,sans-serif"><rect width="{BREITE}" height="{y - 2}" fill="#ffffff"/>{"".join(g)}</svg>')


def T(x, dy, text, groesse=26, farbe=TINTE, fett=True, anker="start"):
    return lambda y: txt(x, y + dy, text, groesse, farbe, fett, anker)
