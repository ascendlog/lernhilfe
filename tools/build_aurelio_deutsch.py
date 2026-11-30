#!/usr/bin/env python3
"""Erzeugt alle Deutsch-Lernpakete (Klasse 2, Deutscharbeit am 10.12.2026) für Aurelio.

Aufruf: python3 tools/build_aurelio_deutsch.py

Pakete: 1 Merkwörter, 2 Hördiktat, 3 Artikel, 4 Einzahl und Mehrzahl, 5 zusammengesetzte Nomen, 6 Nomen großschreiben,
eine Probearbeit und die Kurzwiederholung. Sie liegen in pakete/aurelio/deutscharbeit-10.12.2026/ (in der App eine eigene Gruppe).
Kommen neue Merkwörter dazu: in aurelio_deutsch_ueben.py bei MW, TIPP_WORT und DIKTAT ergänzen und neu bauen.
Getestet wird mit tools/deutsch_test.py --json pakete/aurelio/deutscharbeit-10.12.2026/*.json
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
OUT = os.path.join(HIER, '..', 'pakete', 'aurelio')
ARBEIT = 'deutscharbeit-10.12.2026'

import aurelio_deutsch_ueben   # noqa: E402
import aurelio_deutsch_proben   # noqa: E402
from repo_ziel import finde   # noqa: E402

THEMA = 'deutsch'
TERMIN = '2026-12-10'
GRUPPE = 'Deutscharbeit 10.12.2026'
KARTEN = {
    'deutsch-aurelio-1-merkwoerter': {'titel': 'Wörter-Sammler', 'motiv': '🧺', 'text': 'und, wenn, dann, ihn, ihm, ihr: Du hast deine Merkwörter gesammelt.'},
    'deutsch-aurelio-2-hoerdiktat': {'titel': 'Super-Ohr', 'motiv': '👂', 'text': 'Genau hingehört und richtig geschrieben.'},
    'deutsch-aurelio-3-artikel': {'titel': 'Artikel-Löwe', 'motiv': '🦁', 'text': 'der, die, das und ein, eine: Du weißt, was passt.'},
    'deutsch-aurelio-4-mehrzahl': {'titel': 'Viele-Zauberer', 'motiv': '🪄', 'text': 'Aus eins wird viele: der Baum, die Bäume.'},
    'deutsch-aurelio-5-zusammengesetzt': {'titel': 'Wort-Baumeister', 'motiv': '🏗️', 'text': 'Aus zwei Nomen baust du ein neues Wort.'},
    'deutsch-aurelio-6-nomen': {'titel': 'Nomen-Detektiv', 'motiv': '🔎', 'text': 'Du findest die Nomen und schreibst sie groß.'},
    'deutsch-aurelio-probearbeit': {'titel': 'Probe-Pokal', 'motiv': '🏆', 'text': 'Die ganze Probearbeit geschafft!'},
    'deutsch-aurelio-crashkurs': {'titel': 'Blitz-Karte', 'motiv': '⚡', 'text': 'Alles noch einmal kurz wiederholt.'},
}


def datei(p):
    return p['id'] + '.json'


def ziel(p):
    """(Ordner, Eintrag für index.json): Liegt das Paket schon irgendwo (Arbeits-Ordner, abgeschlossen/…), wird dort weitergeschrieben."""
    ordner, eintrag = finde(OUT, THEMA, datei(p))
    if eintrag == datei(p):
        return os.path.join(OUT, ARBEIT), f'{ARBEIT}/{datei(p)}'
    return ordner, eintrag


def main():
    pakete = aurelio_deutsch_ueben.build()
    pakete += aurelio_deutsch_proben.build(pakete)   # Probearbeit, zuletzt die Kurzwiederholung
    ids = [p['id'] for p in pakete]
    assert len(set(ids)) == len(ids) and set(ids) == set(KARTEN), ids
    for n, p in enumerate(pakete, 1):
        p['termin'] = TERMIN
        p['reihenfolge'] = n
        p['gruppe'] = GRUPPE
        p['dauerhaft'] = False
        if p['id'] != 'deutsch-aurelio-probearbeit':
            p['probe'] = False
        k = KARTEN[p['id']]
        assert len(k['titel']) <= 40 and len(k['text']) <= 200, k
        p['karte'] = k
    for p in pakete:
        d = ziel(p)[0]
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, datei(p)), 'w', encoding='utf-8') as f:
            json.dump(p, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(f"{p['id']:40s} {len(p['aufgaben']):3d} Aufgaben, {len(p.get('lernblatt', []))} Lernblatt-Abschnitte")
    ix_path = os.path.join(OUT, 'index.json')
    try:
        alt = json.load(open(ix_path, encoding='utf-8'))
    except Exception:
        alt = []
    eigene = [datei(p) for p in pakete]
    ix = [ziel(p)[1] for p in pakete] + [n for n in alt if n.split('/')[-1] not in eigene]
    with open(ix_path, 'w', encoding='utf-8') as f:
        json.dump(ix, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('Aufgaben gesamt:', sum(len(p['aufgaben']) for p in pakete))


if __name__ == '__main__':
    main()
