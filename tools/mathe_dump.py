#!/usr/bin/env python3
"""Hilfen zum Prüfen der Mathe-Pakete (Mathearbeit 15.12.2026).

  python3 tools/mathe_dump.py text mathe_p1a [mathe_p1b ...]    -> /tmp/mathe_dump/<id>.txt (Lernblatt, Aufgaben, Lösungen, info, tipp)
  python3 tools/mathe_dump.py bilder mathe_p1a [...]            -> /tmp/mathe_bilder/<id>/*.png und eine Übersicht <id>/_alle.png
  Statt Modulnamen geht auch --json <dateien>.

Die Textfassung ist für Prüfer gedacht: Sie zeigt jede Aufgabe mit allen erlaubten Antworten.
"""
import importlib
import json
import os
import re
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)


def laden(args):
    packs = []
    if args and args[0] == "--json":
        for f in args[1:]:
            packs.append(json.load(open(f, encoding="utf-8")))
    else:
        for m in args:
            r = importlib.import_module(m).build()
            packs += r if isinstance(r, list) else [r]
    return packs


def loesung(t):
    typ = t["typ"]
    if typ == "mc":
        r = t["richtig"] if isinstance(t["richtig"], list) else [t["richtig"]]
        return " | ".join(("[X] " if i in r else "[ ] ") + a for i, a in enumerate(t["antworten"]))
    if typ == "tf":
        return "richtig" if t["richtig"] else "falsch"
    if typ == "kurz":
        r = t["richtig"] if isinstance(t["richtig"], list) else [t["richtig"]]
        return " ODER ".join(r) + (f"  (Einheit hinter dem Feld: {t['einheit']})" if t.get("einheit") else "")
    if typ == "luecke":
        s = "Lückentext: " + t["text"]
        if "wortbank" in t:
            s += "\n      Wortbank: " + ", ".join(t["wortbank"])
        else:
            s += "\n      (Felder zum Tippen)"
        return s
    if typ == "zuordnen":
        s = "; ".join(f"{a} -> {b}" for a, b in t["paare"])
        if t.get("extra"):
            s += "   (Ablenker: " + ", ".join(t["extra"]) + ")"
        return s
    if typ == "reihenfolge":
        return " -> ".join(t["schritte"])
    if typ == "frei":
        return "Muster: " + t["muster"] + "\n      Kriterien: " + " / ".join(t["kriterien"]) + f"  ({t['punkte']} P.)"
    return "?"


def text(p):
    out = [f"# {p['id']} – {p['titel']}", p.get("beschreibung", ""), "Hinweis: " + p.get("hinweis", "-"), ""]
    for s in p.get("lernblatt", []):
        out.append(f"## Lernblatt: {s['titel']}" + ("   [Bild]" if s.get("bild") else ""))
        out.append(s["text"])
        if s.get("merke"):
            out.append("MERKE: " + s["merke"])
        if s.get("bild"):
            out.append("Bildbeschreibung: " + s.get("bildAlt", ""))
        out.append("")
    out.append(f"## Aufgaben ({len(p['aufgaben'])})   nachlesen: {json.dumps(p.get('nachlesen', {}), ensure_ascii=False)}")
    for i, t in enumerate(p["aufgaben"], 1):
        out.append(f"\n[{i}] ({t['typ']}) {t.get('abschnitt', '')}" + ("   [Bild]" if t.get("bild") else ""))
        out.append("   Frage: " + t["frage"])
        if t.get("bild"):
            out.append("   Bild: " + t.get("bildAlt", ""))
        out.append("   Lösung: " + loesung(t))
        if t.get("tipp"):
            out.append("   Tipp: " + t["tipp"])
        if t.get("info"):
            out.append("   Info: " + t["info"])
        if t.get("lesen"):
            out.append("   lesen: " + json.dumps(t["lesen"], ensure_ascii=False))
    return "\n".join(out) + "\n"


def bilder(p):
    d = os.path.join("/tmp/mathe_bilder", p["id"])
    os.makedirs(d, exist_ok=True)
    pngs = []
    items = [(f"lb{i:02d}", s.get("bild")) for i, s in enumerate(p.get("lernblatt", []), 1)]
    items += [(f"a{i:03d}", t.get("bild")) for i, t in enumerate(p["aufgaben"], 1)]
    for name, svg in items:
        if not svg or not svg.startswith("<svg"):
            continue
        f = os.path.join(d, name + ".svg")
        open(f, "w", encoding="utf-8").write(svg)
        subprocess.run(["rsvg-convert", f, "-o", f[:-4] + ".png"], check=True)
        pngs.append(f[:-4] + ".png")
    if pngs:
        from PIL import Image, ImageDraw
        ims = [(os.path.basename(x)[:-4], Image.open(x).convert("RGB")) for x in pngs]
        W = max(i.width for _, i in ims) + 90
        H = sum(i.height + 12 for _, i in ims)
        c = Image.new("RGB", (W, H), "#cccccc")
        y = 0
        dr = ImageDraw.Draw(c)
        for n, i in ims:
            dr.text((4, y + 4), n, fill="#000000")
            c.paste(i, (90, y))
            y += i.height + 12
        c.save(os.path.join(d, "_alle.png"))
    return d, len(pngs)


def main(args):
    art, rest = args[0], args[1:]
    for p in laden(rest):
        if art == "text":
            os.makedirs("/tmp/mathe_dump", exist_ok=True)
            f = f"/tmp/mathe_dump/{p['id']}.txt"
            open(f, "w", encoding="utf-8").write(text(p))
            print(f)
        else:
            d, n = bilder(p)
            print(d, n, "Bilder")


if __name__ == "__main__":
    main(sys.argv[1:])
