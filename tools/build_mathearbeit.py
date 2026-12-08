#!/usr/bin/env python3
"""Erzeugt alle Mathe-Lernpakete (Klasse 6, Mathearbeit am 15.12.2026, Brüche) für Joel, Dario, Lio und Luca.

Aufruf: python3 tools/build_mathearbeit.py

Pakete (Themen vom Lernzettel der Lehrerin):
  1a Grundbegriffe und Anteile ablesen, 1b Teil eines Ganzen berechnen,
  2a Echte und unechte Brüche, gemischte Zahlen, 2b Gemischte Zahlen umwandeln und kürzen,
  3a Erweitern, 3b Kürzen, 4a Vergleichen (gleicher Nenner/Zähler), 4b Ungleichnamige Brüche vergleichen und ordnen,
  5a Addieren, 5b Gemischte Zahlen addieren, 6a Subtrahieren, 6b Gemischte Zahlen subtrahieren,
  dazu eine eigene Probearbeit (45 Minuten) und der Crashkurs.
Die Pakete liegen im Arbeits-Ordner pakete/joel-dario/mathearbeit-15.12.2026/ (in der App eine eigene Gruppe mit „Alle hinzufügen“).
Alle Lösungen werden in den mathe_*.py-Dateien mit Fraction und assert geprüft; getestet wird mit tools/mathe_test.py.
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
OUT = os.path.join(HIER, '..', 'pakete', 'joel-dario')
ARBEIT = 'mathearbeit-15.12.2026'
os.makedirs(os.path.join(OUT, ARBEIT), exist_ok=True)

import mathe_p1a, mathe_p1b, mathe_p2a, mathe_p2b, mathe_p3a, mathe_p3b   # noqa: E402
import mathe_p4a, mathe_p4b, mathe_p5a, mathe_p5b, mathe_p6a, mathe_p6b   # noqa: E402
from repo_ziel import finde   # noqa: E402

MODULE = (mathe_p1a, mathe_p1b, mathe_p2a, mathe_p2b, mathe_p3a, mathe_p3b,
          mathe_p4a, mathe_p4b, mathe_p5a, mathe_p5b, mathe_p6a, mathe_p6b)
THEMA = 'mathe'
TERMIN = '2026-12-15'   # Mathearbeit (Dienstag)
GRUPPE = 'Mathearbeit 15.12.2026'
DAUER = {'mathe-probearbeit': 45}   # eigene Probearbeit, 45 Minuten mit Timer
# Sammelkarte je Paket (Album in der App): Titel höchstens 40 Zeichen, ein Emoji als Motiv, kurzer Text (höchstens 200 Zeichen).
KARTEN = {
    'mathe-1a-grundbegriffe-anteile': {'titel': 'Bruch-Entdecker', 'motiv': '🍕', 'text': 'Zähler, Nenner, Bruchstrich: Anteile aus Bildern ablesen und sagen, was zum Ganzen noch fehlt.'},
    'mathe-1b-teil-eines-ganzen': {'titel': 'Anteil-Rechner', 'motiv': '💶', 'text': '3/4 von 20 € sind 15 €: erst durch den Nenner teilen, dann mit dem Zähler malnehmen.'},
    'mathe-2a-bruchsorten-umwandeln': {'titel': 'Bruch-Sortierer', 'motiv': '🗂️', 'text': 'Echte und unechte Brüche erkennen und unechte Brüche in gemischte Zahlen umwandeln: 17/5 = 3 2/5.'},
    'mathe-2b-gemischte-zahlen-umwandeln': {'titel': 'Umwandlungs-Profi', 'motiv': '🔄', 'text': 'Aus 3 2/5 wird 17/5: Ganze mal Nenner plus Zähler. Danach kürzen nicht vergessen.'},
    'mathe-3a-erweitern': {'titel': 'Erweiterungs-Meister', 'motiv': '🔍', 'text': 'Zähler und Nenner mal dieselbe Zahl: Der Bruch bekommt feinere Stücke, der Wert bleibt gleich.'},
    'mathe-3b-kuerzen': {'titel': 'Kürzungs-Künstler', 'motiv': '✂️', 'text': 'Zähler und Nenner durch dieselbe Zahl: vollständig kürzen mit Teilbarkeitsregeln und der größten Kürzungszahl.'},
    'mathe-4a-vergleichen-gleichnamig': {'titel': 'Vergleichs-Detektiv', 'motiv': '⚖️', 'text': 'Gleicher Nenner: größerer Zähler gewinnt. Gleicher Zähler: kleinerer Nenner gewinnt.'},
    'mathe-4b-vergleichen-ungleichnamig': {'titel': 'Ordnungs-Champion', 'motiv': '📏', 'text': 'Mit dem Hauptnenner gleichnamig machen, dann vergleichen und ordnen.'},
    'mathe-5a-addieren': {'titel': 'Plus-Profi', 'motiv': '➕', 'text': 'Gleichnamig: Zähler addieren, der Nenner bleibt. Ungleichnamig: erst auf den Hauptnenner erweitern.'},
    'mathe-5b-gemischte-zahlen-addieren': {'titel': 'Gemischte-Zahlen-Held', 'motiv': '🧮', 'text': 'Ganze plus Ganze, Bruch plus Bruch. Wird der Bruch größer als 1, wandert ein Ganzes hinüber.'},
    'mathe-6a-subtrahieren': {'titel': 'Minus-Meister', 'motiv': '➖', 'text': 'Zähler subtrahieren, der Nenner bleibt. Von 1 abziehen und die Probe mit Plus machen.'},
    'mathe-6b-gemischte-zahlen-subtrahieren': {'titel': 'Ganze-Knacker', 'motiv': '🔨', 'text': 'Reicht der Bruch nicht, wird ein Ganzes in Bruchteile umgewandelt: 5 1/4 = 4 5/4.'},
    'mathe-probearbeit': {'titel': 'Probearbeit-Urkunde', 'motiv': '🏆', 'text': 'Die Probearbeit gemeistert: Anteile, Umwandeln, Erweitern und Kürzen, Vergleichen, Plus und Minus.'},
    'mathe-crashkurs': {'titel': 'Spickzettel', 'motiv': '⚡', 'text': 'Das Wichtigste über Brüche für die Mathearbeit kurz gefasst – schnell wiederholt.'},
}


def datei(p):
    return p['id'] + '.json'


def ziel(p):
    """(Ordner, Eintrag für index.json): Liegt das Paket schon irgendwo (Arbeits-Ordner, abgeschlossen/…), wird dort weitergeschrieben, sonst im Arbeits-Ordner."""
    ordner, eintrag = finde(OUT, THEMA, datei(p))
    if eintrag == datei(p):   # nirgends gefunden: in den Arbeits-Ordner
        return os.path.join(OUT, ARBEIT), f'{ARBEIT}/{datei(p)}'
    return ordner, eintrag


def main():
    pakete = []
    for m in MODULE:
        r = m.build()
        pakete += r if isinstance(r, list) else [r]
    import mathe_pt
    pakete.append(mathe_pt.build(pakete))   # prüft auch alle Nachlese-Verweise auf die Übungspakete
    import mathe_crashkurs
    pakete.append(mathe_crashkurs.build(pakete))   # Crashkurs zuletzt: prüft Fachwörter und Ähnlichkeit gegen die anderen Pakete
    ids = [p['id'] for p in pakete]
    assert len(set(ids)) == len(ids), ids
    assert set(ids) == set(KARTEN), set(ids) ^ set(KARTEN)
    # Termin der Arbeit, Gruppe auf der Startseite und empfohlene Reihenfolge: erst üben (1a–6b), dann Probearbeit, zuletzt der Crashkurs
    for n, p in enumerate(pakete, 1):
        p['termin'] = TERMIN
        p['reihenfolge'] = n
        p['gruppe'] = GRUPPE
        p['dauerhaft'] = False   # sonst bleiben Pakete mit „gruppe“ bei „Alle Pakete löschen“ stehen
        if p['id'] != 'mathe-probearbeit':
            p['probe'] = False   # Übungspakete und Crashkurs ohne Probearbeit: die gibt es nur im eigenen Paket „mathe-probearbeit“
        if p['id'] in DAUER:
            p['dauer'] = DAUER[p['id']]   # Timer der Probearbeit in Minuten
        k = KARTEN[p['id']]
        assert len(k['titel']) <= 40 and len(k['text']) <= 200, k
        p['karte'] = k   # Sammelkarte fürs Album
    for p in pakete:
        d = ziel(p)[0]
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, datei(p)), 'w', encoding='utf-8') as f:
            json.dump(p, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(f"{p['id']:50s} {len(p['aufgaben']):3d} Aufgaben, {len(p.get('lernblatt', []))} Lernblatt-Abschnitte")
    # index.json: bestehende Einträge bleiben. Die aktuellen Arbeits-Ordner (z. B. Englisch) stehen zuerst, dann Mathe, dann abgeschlossene Themen.
    ix_path = os.path.join(OUT, 'index.json')
    try:
        alt = json.load(open(ix_path, encoding='utf-8'))
    except Exception:
        alt = []
    eigene = [datei(p) for p in pakete]
    fremde = [n for n in alt if n.split('/')[-1] not in eigene]
    aktiv = [n for n in fremde if not n.startswith('abgeschlossen/')]
    erledigt = [n for n in fremde if n.startswith('abgeschlossen/')]
    ix = aktiv + [ziel(p)[1] for p in pakete] + erledigt
    with open(ix_path, 'w', encoding='utf-8') as f:
        json.dump(ix, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('Aufgaben gesamt:', sum(len(p['aufgaben']) for p in pakete))


if __name__ == '__main__':
    main()
