"""Mathe Teil 2a: Echte und unechte Brüche, gemischte Zahlen (Mathearbeit 15.12.2026).
Bruchsorten erkennen und zuordnen, Vergleich mit 1, unechte Brüche in gemischte Zahlen und natürliche Zahlen umwandeln,
Zahlenstrahl ablesen. Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden."""
import re

from mathe_lib import *   # noqa: F401,F403

ID = "mathe-2a-bruchsorten-umwandeln"
TITEL = "Mathe Teil 2a: Echte und unechte Brüche, gemischte Zahlen"
BESCHREIBUNG = ("Echte Brüche, unechte Brüche und gemischte Zahlen erkennen und zuordnen. "
                "Unechte Brüche in gemischte Zahlen oder natürliche Zahlen umwandeln und Zahlen am Zahlenstrahl ablesen.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder: Ganze, Zähler, Nenner. "
           "Alle Aufgaben und Namen sind selbst ausgedacht. Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_SORTEN = "Echte Brüche, unechte Brüche, gemischte Zahlen"
T_UMW = "Unechte Brüche in gemischte Zahlen umwandeln"
T_NAT = "Brüche, die natürliche Zahlen sind"
T_FEHLER = "Typische Fehler"

A = "A – Bruchsorten erkennen"
B = "B – Unechte Brüche umwandeln"
C = "C – Natürliche Zahlen und Zahlenstrahl"
D = "D – Anwenden und Fehler finden"
E = "E – Klassenarbeits-Mix"

ECHT, UNECHT, GEMISCHT = "echter Bruch", "unechter Bruch", "gemischte Zahl"
# Nennerwörter: (Nominativ, Dativ Plural)
WORT = {3: ("Drittel", "Dritteln"), 4: ("Viertel", "Vierteln"), 5: ("Fünftel", "Fünfteln"), 6: ("Sechstel", "Sechsteln"),
        7: ("Siebtel", "Siebteln"), 8: ("Achtel", "Achteln"), 9: ("Neuntel", "Neunteln"), 10: ("Zehntel", "Zehnteln"),
        12: ("Zwölftel", "Zwölfteln")}


# ---------------------------------------------------------------- Helfer (nur in diesem Modul)

def zerlege(z, n):
    """Unechter Bruch z/n -> (Ganze, Rest). Prüft Ganze · Nenner + Rest = Zähler."""
    assert n >= 2 and z > n, (z, n)
    g, r = divmod(z, n)
    assert g * n + r == z and 0 <= r < n and Fraction(z, n) == g + Fraction(r, n)
    return g, r


def gm(z, n):
    """Ergebnis als Text: gemischte Zahl (Bruchteil so, wie er entsteht) oder natürliche Zahl."""
    g, r = zerlege(z, n)
    return str(g) if r == 0 else GT(g, r, n)


def rechnung(z, n):
    """Rechenweg für info: '23 : 4 = 5 Rest 3, also 23/4 = 5 3/4'."""
    g, r = zerlege(z, n)
    if r == 0:
        return f"{z} : {n} = {g} ohne Rest, also {z}/{n} = {g}"
    return f"{z} : {n} = {g} Rest {r}, also {z}/{n} = {g} {r}/{n}"


def lz(z, n):
    """Lücken für z/n als gemischte Zahl oder natürliche Zahl. Nur bei vollständig gekürzten Brüchen (oder Vielfachen):
    dann ist der Bruchteil schon gekürzt, und es gibt genau eine richtige Eingabe."""
    assert ggt(z, n) == 1 or z % n == 0, (z, n)
    return LW(Fraction(z, n))


def sorte(s):
    """'echter Bruch', 'unechter Bruch' oder 'gemischte Zahl'. Zähler = Nenner oder Vielfache werden nicht eingeordnet (Briefing)."""
    m = re.fullmatch(r"(\d+) (\d+)/(\d+)", s)
    if m:
        g, z, n = map(int, m.groups())
        assert g >= 1 and 0 < z < n, s
        return GEMISCHT
    z, n = map(int, s.split("/"))
    assert z % n != 0, f"{s}: Zähler gleich Nenner oder Vielfaches nicht als echt/unecht einordnen"
    return ECHT if z < n else UNECHT


def abc(i):
    return "abcdef"[i] + ")"


def Z(c):
    """Lücke für ein Vergleichszeichen (mit Wortbank)."""
    assert c in ("<", ">", "=")
    return "{{" + c + "}}"


_GEM = re.compile(r"(?<![\d/])(\d+) (\d+)/(\d+)")


def _texte(t):
    out = [t.get(k, "") for k in ("frage", "info", "tipp", "muster")]
    if "text" in t:
        out.append(re.sub(r"\{\{[^}]*\}\}", "□", t["text"]))
    out += [str(a) for a in t.get("antworten", [])] + [x for pr in t.get("paare", []) for x in pr]
    out += list(t.get("extra", [])) + list(t.get("schritte", [])) + list(t.get("kriterien", []))
    return " ¦ ".join(out)


def pruefe_verwechslung(p):
    """Briefing: nie „2 3/4“ und „23/4“ in derselben Aufgabe so, dass man sie verwechseln kann.
    Fehler, wenn eine gemischte Zahl g z/n und der Bruch (g z)/n (Ziffern nebeneinander) mit anderem Wert zusammen vorkommen.
    (Bei Nenner 10 und 100 ist beides oft derselbe Wert, z. B. 37/10 = 3 7/10: das ist erlaubt.)"""
    stellen = [(f"Aufgabe {i}", _texte(t)) for i, t in enumerate(p["aufgaben"], 1)]
    stellen += [(f"Lernblatt „{s['titel']}“", s["text"] + " ¦ " + s.get("merke", "")) for s in p.get("lernblatt", [])]
    for wo, s in stellen:
        for m in _GEM.finditer(s):
            g, z, n = m.groups()
            zus = g + z
            if re.search(r"(?<![\d/])" + zus + "/" + n + r"(?!\d)", s):
                assert Fraction(int(zus), int(n)) == int(g) + Fraction(int(z), int(n)), \
                    f"{p['id']} {wo}: „{g} {z}/{n}“ und „{zus}/{n}“ stehen zusammen (Verwechslungsgefahr)"


def woerter(s):
    return len(re.findall(r"\w+", s))


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    # Abschnitt 1: Sorten
    e1, u1 = (3, 4), (7, 4)
    g1, r1 = zerlege(*u1)
    assert sorte("3/4") == ECHT and sorte("7/4") == UNECHT and sorte(GT(g1, r1, 4)) == GEMISCHT
    assert Fraction(*u1) == 1 + Fraction(r1, 4) and (g1, r1) == (1, 3)
    assert Fraction(2) + Fraction(3, 4) == Fraction(11, 4)
    s1 = lb(T_SORTEN,
            "Es gibt verschiedene Sorten von Brüchen. Du schaust dafür auf den Zähler und den Nenner.\n\n"
            f"- **echter Bruch**: Der Zähler ist kleiner als der Nenner. Der Wert ist kleiner als 1. Beispiel: {e1[0]}/{e1[1]}.\n"
            f"- **unechter Bruch**: Der Zähler ist größer als der Nenner. Der Wert ist größer als 1. Beispiel: {u1[0]}/{u1[1]}.\n"
            f"- **gemischte Zahl**: eine natürliche Zahl und ein echter Bruch zusammen. Beispiel: {GT(g1, r1, 4)}.\n\n"
            "2 3/4 liest man „zwei drei Viertel“ und meint 2 + 3/4. Das sind 2 Ganze und dazu 3 Viertel. "
            "Der Bruchteil einer gemischten Zahl ist immer ein echter Bruch.\n\n"
            f"Ein unechter Bruch und eine gemischte Zahl können denselben Wert haben: {u1[0]}/{u1[1]} = {GT(g1, r1, 4)}.\n\n"
            f"**Um wie viel größer als 1?** Ein Ganzes sind 4 Viertel. {u1[0]} Viertel sind {u1[0] - 4} Viertel mehr. "
            f"Also ist {u1[0]}/{u1[1]} um {r1}/4 größer als 1.\n\n"
            "**Am Zahlenstrahl** siehst du es gut: Echte Brüche liegen zwischen 0 und 1. "
            "Unechte Brüche und gemischte Zahlen liegen rechts von der 1.",
            merke="Beim echten Bruch ist der Zähler kleiner als der Nenner, beim unechten Bruch ist er größer.",
            bild=svg_zahlenstrahl(3, 4, [(Fraction(3, 4), None), (Fraction(7, 4), None), (Fraction(9, 4), None)]),
            bildAlt="Zahlenstrahl von 0 bis 3, jedes Ganze in 4 gleich große Teile geteilt. Markiert sind 3/4 (zwischen 0 und 1), "
                    "1 3/4 (zwischen 1 und 2) und 2 1/4 (zwischen 2 und 3).")

    # Abschnitt 2: Umwandeln
    z, n = 11, 4
    g, r = zerlege(z, n)
    assert (g, r) == (2, 3) and g * n == 8
    z10, n10 = 37, 10
    g10, r10 = zerlege(z10, n10)
    z100, n100 = 143, 100
    g100, r100 = zerlege(z100, n100)
    s2 = lb(T_UMW,
            "Einen unechten Bruch kannst du als gemischte Zahl schreiben. Du fragst: Wie viele Ganze stecken darin? Was bleibt übrig?\n\n"
            f"**Mit Worten:** {z}/{n} sind {z} {WORT[n][0]}. {n} {WORT[n][0]} sind ein Ganzes. {g * n} {WORT[n][0]} sind {g} Ganze. "
            f"Es bleiben {r} {WORT[n][0]} übrig. Also ist {z}/{n} = {g} {r}/{n}.\n\n"
            "**Mit einer Rechnung:** Teile den Zähler durch den Nenner, mit Rest.\n\n"
            f"- {z} : {n} = {g} Rest {r}\n"
            f"- Das Ergebnis {g} sind die **Ganzen**.\n"
            f"- Der **Rest** {r} ist der neue Zähler.\n"
            f"- Der **Nenner** {n} bleibt.\n\n"
            f"Das klappt auch mit großen Nennern: {z10}/{n10} = {g10} {r10}/{n10}, denn {z10} : {n10} = {g10} Rest {r10}. "
            f"Und {z100}/{n100} = {g100} {r100}/{n100}, denn {z100} : {n100} = {g100} Rest {r100}.\n\n"
            f"**Probe:** {g} Ganze sind {g * n} {WORT[n][0]}. Dazu {r} {WORT[n][0]} ergibt {g * n + r} {WORT[n][0]}. Es stimmt.",
            merke="Zähler durch Nenner mit Rest: Das Ergebnis sind die Ganzen, der Rest ist der neue Zähler, der Nenner bleibt.",
            bild=svg_kreise([(4, 4), (4, 4), (4, 3)]),
            bildAlt="Drei gleich große Kreise, jeder in 4 gleich große Stücke geteilt. Die ersten beiden sind ganz gefärbt, "
                    "beim dritten sind 3 von 4 Stücken gefärbt: 11/4 = 2 3/4.")

    # Abschnitt 3: natürliche Zahlen
    zn, nn = 12, 4
    assert zn % nn == 0 and zn // nn == 3
    reihe = [k * 5 for k in range(1, 5)]
    assert Fraction(14, 7) == 2 and Fraction(300, 100) == 3 and Fraction(84, 12) == 7
    s3 = lb(T_NAT,
            "Manchmal geht die Division ohne Rest auf. Dann stellt der Bruch eine **natürliche Zahl** dar.\n\n"
            f"Beispiel: {zn}/{nn}. {zn} : {nn} = {zn // nn}, es bleibt kein Rest. {zn} {WORT[nn][0]} sind genau {zn // nn} Ganze. "
            f"Also stellt {zn}/{nn} die natürliche Zahl {zn // nn} dar.\n\n"
            "Das passiert immer, wenn der Zähler in der Einmaleins-Reihe des Nenners steht. Man sagt: Der Zähler ist ein **Vielfaches** des Nenners. "
            "Beispiel mit dem Nenner 5: " + ", ".join(f"{x}/5 = {x // 5}" for x in reihe) + ".\n\n"
            "Ist der Zähler gleich dem Nenner, ist das genau 1 Ganzes: 4/4 = 1 und 9/9 = 1.\n\n"
            "**Rückwärts:** Jede natürliche Zahl kannst du als Bruch schreiben. Rechne Zahl mal Nenner. "
            "Beispiel: 2 als Bruch mit dem Nenner 7. 2 · 7 = 14, also 2 = 14/7.\n\n"
            "Auch große Nenner sind kein Problem: 300/100 = 3 und 84/12 = 7.",
            merke="Geht der Zähler ohne Rest durch den Nenner, stellt der Bruch eine natürliche Zahl dar.",
            bild=svg_kreise([(4, 4), (4, 4), (4, 4)]),
            bildAlt="Drei gleich große Kreise, jeder in 4 gleich große Stücke geteilt. Alle Stücke sind gefärbt: 12/4 = 3.")

    # Abschnitt 4: typische Fehler
    zf, nf = 19, 7
    gf, rf = zerlege(zf, nf)
    assert (gf, rf) == (2, 5)
    zg, ng = 33, 8
    gg, rg = zerlege(zg, ng)
    assert (gg, rg) == (4, 1) and (gg + 1) * ng > zg
    assert 2 + Fraction(8, 5) == 3 + Fraction(3, 5) and Fraction(8, 5) == 1 + Fraction(3, 5)
    s4 = lb(T_FEHLER,
            "Diese Fehler passieren oft. Wenn du sie kennst, passieren sie dir nicht.\n\n"
            f"- **Rest und Nenner vertauscht:** {zf}/{nf} = {gf} {nf}/{rf} ist falsch. Der Rest {rf} wird der Zähler, der Nenner {nf} bleibt: {zf}/{nf} = {gf} {rf}/{nf}.\n"
            f"- **Ganze vergessen:** {zf}/{nf} = {rf}/{nf} ist falsch. Die {gf} Ganzen gehören dazu.\n"
            f"- **Zu viele Ganze:** Bei {zg}/{ng} passen {gg} Ganze hinein ({gg} · {ng} = {gg * ng}). {gg + 1} Ganze wären schon {(gg + 1) * ng} {WORT[ng][0]}. Das ist zu viel. Also {zg}/{ng} = {gg} {rg}/{ng}.\n"
            "- **Mal statt plus:** 1 2/5 bedeutet 1 + 2/5, nicht 1 · 2/5.\n"
            "- **Bruchteil zu groß:** 2 8/5 ist keine richtige gemischte Zahl. 8/5 = 1 3/5, also ist 2 8/5 = 3 3/5.\n\n"
            f"Mache immer die **Probe**: Ganze mal Nenner plus Rest muss wieder den Zähler ergeben. Bei {zf}/{nf}: {gf} · {nf} + {rf} = {gf * nf + rf}. Es stimmt.",
            merke="Probe: Ganze mal Nenner plus Rest ergibt wieder den Zähler.")
    return [s1, s2, s3, s4]


# ---------------------------------------------------------------- Block A: Bruchsorten erkennen

def block_a():
    t = []
    # A1 Begriff
    t.append(kurz("Bei einem Bruch ist der Zähler kleiner als der Nenner. Wie heißt so ein Bruch?",
                  ["echter Bruch", "ein echter Bruch", "der echte Bruch", "echte Brüche", "echte Bruch", "echter", "echt",
                   "ächter Bruch", "echter Bruh", "echte Brueche"], A,
                  info="Ist der Zähler kleiner als der Nenner, ist es ein echter Bruch. Sein Wert ist kleiner als 1. Beispiel: 5/6."))
    # A2 Sortieren in drei Gruppen
    items = ["3/5", "7/3", "1 1/2", "11/12", "15/8", "4 2/7"]
    paare = [(x, sorte(x)) for x in items]
    gruppen = {s: [x for x, y in paare if y == s] for s in (ECHT, UNECHT, GEMISCHT)}
    assert all(len(v) == 2 for v in gruppen.values())
    t.append(zuordnen("Ordne jede Zahl der richtigen Sorte zu.", paare, A,
                      tipp="Vergleiche Zähler und Nenner. Steht vor dem Bruch noch eine Zahl?",
                      info=f"{' und '.join(gruppen[ECHT])}: Der Zähler ist kleiner als der Nenner, also echte Brüche. "
                           f"{' und '.join(gruppen[UNECHT])}: Der Zähler ist größer als der Nenner, also unechte Brüche. "
                           f"{' und '.join(gruppen[GEMISCHT])}: eine natürliche Zahl und ein echter Bruch, also gemischte Zahlen."))
    # A3 unechte Brüche ankreuzen
    richtig, falsch = ["9/5", "13/10", "17/12"], ["5/9", "2 1/4", "7/8"]
    assert all(sorte(x) == UNECHT for x in richtig) and all(sorte(x) != UNECHT for x in falsch)
    t.append(mc("Welche Zahlen sind unechte Brüche? Kreuze alle richtigen an.", richtig, falsch, A,
                info="Bei 9/5, 13/10 und 17/12 ist der Zähler größer als der Nenner. Das sind unechte Brüche. "
                     "5/9 und 7/8 sind echte Brüche. 2 1/4 ist eine gemischte Zahl."))
    # A4 gemischte Zahlen ankreuzen
    richtig, falsch = ["1 3/4", "5 2/3", "3 1/6"], ["7/4", "2/9", "12/7"]
    assert all(sorte(x) == GEMISCHT for x in richtig) and all(sorte(x) != GEMISCHT for x in falsch)
    t.append(mc("Welche Zahlen sind gemischte Zahlen? Kreuze alle richtigen an.", richtig, falsch, A,
                info="Eine gemischte Zahl hat vorne eine natürliche Zahl und dahinter einen echten Bruch: 1 3/4, 5 2/3 und 3 1/6. "
                     "7/4 und 12/7 sind unechte Brüche, 2/9 ist ein echter Bruch."))
    # A5 kleiner oder größer als 1 (Zeichen)
    items = [(5, 7), (9, 8), (11, 12), (13, 10)]
    zeilen = [f"{abc(i)} {z}/{n} {Z(zeichen((z, n), 1))} 1" for i, (z, n) in enumerate(items)]
    assert [zeichen((z, n), 1) for z, n in items] == ["<", ">", "<", ">"]
    t.append(luecke("Ist der Bruch kleiner oder größer als 1? Setze < oder > ein.", "\n".join(zeilen), A, extra=["="],
                    info=" ".join(f"{z}/{n}: Zähler {z} {'<' if z < n else '>'} Nenner {n}, also {'kleiner' if z < n else 'größer'} als 1."
                                  for z, n in items)))
    # A6 tf wahr
    t.append(tf("Ein echter Bruch ist immer kleiner als 1.", True, A,
                info="Richtig. Beim echten Bruch ist der Zähler kleiner als der Nenner. Es sind weniger Teile als ein Ganzes hat. "
                     "Beispiel: 3/5 ist kleiner als 5/5 = 1."))
    # A7 tf falsch: Bruchteil unecht
    assert 1 + Fraction(5, 4) == 2 + Fraction(1, 4)
    t.append(tf("1 5/4 ist eine richtig geschriebene gemischte Zahl.", False, A,
                info="Falsch. Der Bruchteil einer gemischten Zahl muss ein echter Bruch sein. 5/4 ist größer als 1: 5/4 = 1 1/4. "
                     "Darum schreibt man 1 5/4 richtig als 2 1/4."))
    # A8 um wie viel größer als 1
    items = [(5, 3), (13, 8), (9, 5), (17, 12)]
    for z, n in items:
        assert n < z < 2 * n and ggt(z, n) == 1
    zeilen = [f"{abc(i)} {z}/{n} = 1 + {L(z - n)}/{n}" for i, (z, n) in enumerate(items)]
    t.append(luecke("Um wie viel ist der Bruch größer als 1? Ergänze den Zähler. Der Nenner bleibt.", "\n".join(zeilen), A, wortbank=False,
                    tipp="Wie viele Teile hat ein Ganzes? Das sagt dir der Nenner.",
                    info=" ".join(f"{z}/{n}: Ein Ganzes sind {n}/{n}. {z} − {n} = {z - n}, also {z}/{n} = 1 + {z - n}/{n}." for z, n in items)))
    # A9 Bild: Pizzen ablesen
    z, n = 11, 6
    assert 6 + 5 == z
    falsch = ["11/12", "5/6", "6/11"]
    mc_falsch_pruefen(Fraction(z, n), falsch)
    g, r = zerlege(z, n)
    t.append(mc("Jeder Kreis ist eine ganze Pizza. Welcher Bruch gibt den gefärbten Anteil an?", f"{z}/{n}", falsch, A,
                bild=svg_kreise([(6, 6), (6, 5)]),
                bildAlt="Zwei gleich große Kreise, jeder in 6 gleich große Stücke geteilt. Wie viele Stücke gefärbt sind, siehst du im Bild.",
                tipp="In wie viele Stücke ist eine Pizza geteilt? Das ist der Nenner.",
                info=f"Jede Pizza hat 6 Stücke, also Sechstel. Gefärbt sind 6 + 5 = {z} Sechstel: {z}/{n} = {g} {r}/{n}. "
                     "11/12 ist falsch: Der Nenner zählt die Stücke von einer Pizza, nicht von beiden zusammen."))
    # A10 Bedeutung der gemischten Zahl
    w = 3 + Fraction(1, 5)
    assert len({w, 3 * Fraction(1, 5), Fraction(3, 5) + Fraction(1, 5)}) == 3
    t.append(mc("Was bedeutet die gemischte Zahl 3 1/5?", "3 + 1/5", ["3 · 1/5", "3/5 + 1/5"], A,
                info="3 1/5 liest man „drei ein Fünftel“. Es bedeutet 3 Ganze und dazu 1 Fünftel, also 3 + 1/5."))
    return t


# ---------------------------------------------------------------- Block B: Unechte Brüche umwandeln

def block_b():
    t = []
    # B1 mit Worten
    z, n = 17, 5
    g, r = zerlege(z, n)
    t.append(luecke(f"Wandle {z}/{n} in eine gemischte Zahl um. Ergänze.",
                    f"In {z} {WORT[n][1]} stecken {L(g)} Ganze.\nEs bleiben {L(r)} {WORT[n][0]} übrig.\nAlso ist {z}/{n} = {lz(z, n)}", B,
                    wortbank=False,
                    tipp=f"Ein Ganzes sind {n} {WORT[n][0]}.",
                    info=f"Ein Ganzes sind {n} {WORT[n][0]}. {g} Ganze sind {g * n} {WORT[n][0]}. {z} − {g * n} = {r} {WORT[n][0]} bleiben übrig. "
                         f"Also {z}/{n} = {g} {r}/{n}."))
    # B2 mit Rechnung
    z, n = 35, 4
    g, r = zerlege(z, n)
    t.append(luecke(f"Rechne mit Rest. Schreibe {z}/{n} dann als gemischte Zahl.",
                    f"{z} : {n} = {L(g)} Rest {L(r)}\n{z}/{n} = {lz(z, n)}", B, wortbank=False,
                    info=f"{g} · {n} = {g * n} und {z} − {g * n} = {r}. Also {z} : {n} = {g} Rest {r}. "
                         f"Das Ergebnis {g} sind die Ganzen, der Rest {r} ist der Zähler, der Nenner {n} bleibt: {z}/{n} = {g} {r}/{n}."))
    # B3 drei Brüche
    items = [(11, 3), (25, 6), (45, 8)]
    t.append(luecke("Schreibe als gemischte Zahl.", "\n".join(f"{abc(i)} {z}/{n} = {lz(z, n)}" for i, (z, n) in enumerate(items)), B,
                    wortbank=False, info="Zähler durch Nenner mit Rest. " + " ".join(rechnung(z, n) + "." for z, n in items)))
    # B4 Nenner 10
    items = [(53, 10), (89, 10), (121, 10)]
    t.append(luecke("Schreibe als gemischte Zahl.", "\n".join(f"{abc(i)} {z}/{n} = {lz(z, n)}" for i, (z, n) in enumerate(items)), B,
                    wortbank=False, tipp="Wie oft passt 10 in den Zähler?",
                    info=" ".join(rechnung(z, n) + "." for z, n in items) + " Beim Nenner 10 sind es so viele Ganze, wie der Zähler Zehner hat."))
    # B5 Nenner 12 und 100
    items = [(29, 12), (55, 12), (307, 100)]
    assert zerlege(307, 100) == (3, 7)
    t.append(luecke("Schreibe als gemischte Zahl.", "\n".join(f"{abc(i)} {z}/{n} = {lz(z, n)}" for i, (z, n) in enumerate(items)), B,
                    wortbank=False, tipp="Wie oft passt der Nenner in den Zähler? Denke an die Einmaleins-Reihe von 12.",
                    info=" ".join(rechnung(z, n) + "." for z, n in items)))
    # B6 wie viele Ganze
    z, n = 47, 6
    g, r = zerlege(z, n)
    t.append(kurz_zahl(f"Wie viele Ganze stecken in {z}/{n}?", g, B, einheit="Ganze",
                       info=f"{z} : {n} = {g} Rest {r}, denn {g} · {n} = {g * n}. In {z}/{n} stecken {g} Ganze: {z}/{n} = {g} {r}/{n}."))
    # B7 mc gemischte Zahl
    z, n = 31, 7
    g, r = zerlege(z, n)
    falsch = [GT(r, g, n), GT(g, r - 2, n), GT(g + 1, r, n)]
    mc_falsch_pruefen(Fraction(z, n), falsch)
    t.append(mc(f"Welche gemischte Zahl ist gleich {z}/{n}?", GT(g, r, n), falsch, B,
                info=f"{z} : {n} = {g} Rest {r}, denn {g} · {n} = {g * n} und {z} − {g * n} = {r}. Also {z}/{n} = {g} {r}/{n}. "
                     f"Bei {GT(r, g, n)} sind Ganze und Rest vertauscht. {g + 1} Ganze wären {(g + 1) * n}/{n}, das ist zu viel."))
    # B8 Reihenfolge
    z, n = 26, 7
    g, r = zerlege(z, n)
    t.append(reihenfolge(f"So wandelst du {z}/{n} in eine gemischte Zahl um. Bringe die Schritte in die richtige Reihenfolge.",
                         [f"{z} durch {n} teilen.", f"{z} : {n} = {g} Rest {r}", f"{g} Ganze, {r} {WORT[n][0]} bleiben übrig.",
                          f"Ergebnis: {z}/{n} = {g} {r}/{n}"], B,
                         info=f"Zuerst teilst du: {z} : {n} = {g} Rest {r}. Die {g} sind die Ganzen. Der Rest {r} ist der Zähler. "
                              f"Der Nenner {n} bleibt. Ergebnis: {g} {r}/{n}."))
    # B9 tf wahr: zwischen zwei Zahlen
    z, n = 17, 3
    g, r = zerlege(z, n)
    assert g < Fraction(z, n) < g + 1
    t.append(tf(f"{z}/{n} liegt zwischen {g} und {g + 1}.", True, B,
                info=f"Richtig. {rechnung(z, n)}. Das ist mehr als {g} und weniger als {g + 1}."))
    # B10 Bild ablesen
    z, n = 12, 5
    g, r = zerlege(z, n)
    assert 5 + 5 + 2 == z and (g, r) == (2, 2)
    t.append(luecke("Jeder Kreis ist ein Ganzes. Lies den gefärbten Anteil ab. Schreibe ihn als unechten Bruch und als gemischte Zahl.",
                    f"Als unechter Bruch: {L(z)}/{n}\nAls gemischte Zahl: {lz(z, n)}", B, wortbank=False,
                    bild=svg_kreise([(5, 5), (5, 5), (5, 2)]),
                    bildAlt="Drei gleich große Kreise, jeder in 5 gleich große Stücke geteilt. Wie viele Stücke gefärbt sind, siehst du im Bild.",
                    info=f"Jeder Kreis hat 5 Stücke, also Fünftel. Gefärbt sind 5 + 5 + 2 = {z} Fünftel: {z}/{n}. "
                         f"Zwei Kreise sind ganz voll, dazu {r} Fünftel: {g} {r}/{n}."))
    return t


# ---------------------------------------------------------------- Block C: Natürliche Zahlen und Zahlenstrahl

def block_c():
    t = []
    # C1 Bruch -> natürliche Zahl
    items = [(18, 3), (40, 8), (96, 12), (400, 100)]
    for z, n in items:
        assert z % n == 0
    t.append(luecke("Welche natürliche Zahl stellt der Bruch dar?", "\n".join(f"{abc(i)} {z}/{n} = {lz(z, n)}" for i, (z, n) in enumerate(items)),
                    C, wortbank=False, info="Die Division geht ohne Rest auf. " + " ".join(f"{z} : {n} = {z // n}." for z, n in items)))
    # C2 rückwärts: natürliche Zahl als Bruch
    items = [(2, 3), (4, 7), (1, 10), (5, 12)]
    t.append(luecke("Schreibe die natürliche Zahl als Bruch. Ergänze den Zähler.",
                    "\n".join(f"{abc(i)} {k} = {L(k * n)}/{n}" for i, (k, n) in enumerate(items)), C, wortbank=False,
                    tipp="Rechne Zahl mal Nenner.",
                    info="Zahl mal Nenner ergibt den Zähler. " + " ".join(f"{k} · {n} = {k * n}, also {k} = {k * n}/{n}." for k, n in items)))
    # C3 mc mehrere richtige
    richtig, falsch = ["24/6", "45/9", "64/8"], ["23/4", "30/7", "53/6"]
    assert all(int(x.split("/")[0]) % int(x.split("/")[1]) == 0 for x in richtig)
    assert all(int(x.split("/")[0]) % int(x.split("/")[1]) != 0 and ggt(*map(int, x.split("/"))) == 1 for x in falsch)
    t.append(mc("Welche Brüche stellen natürliche Zahlen dar? Kreuze alle richtigen an.", richtig, falsch, C,
                tipp="Geht die Division ohne Rest auf?",
                info="Ohne Rest: " + ", ".join(f"{x} = {int(x.split('/')[0]) // int(x.split('/')[1])}" for x in richtig) + ". "
                     "Mit Rest: " + ", ".join(f"{x} = {gm(*map(int, x.split('/')))}" for x in falsch) + "."))
    # C4 zuordnen: gemischte Zahl oder natürliche Zahl
    lefts = [(29, 9), (48, 8), (19, 4), (36, 12), (23, 6)]
    paare = [(f"{z}/{n}", gm(z, n)) for z, n in lefts]
    for z, n in lefts:
        assert ggt(z, n) == 1 or z % n == 0
    rechts = [b for _, b in paare]
    assert len({wert(b) for b in rechts}) == len(rechts)
    extra = ["4 1/4"]
    assert all(wert(x) != Fraction(z, n) for x in extra for z, n in lefts)
    t.append(zuordnen("Ordne jedem Bruch die passende gemischte Zahl oder natürliche Zahl zu.", paare, C, extra=extra,
                      tipp="Teile den Zähler durch den Nenner. Bleibt ein Rest?",
                      info=" ".join(rechnung(z, n) + "." for z, n in lefts) + " 4 1/4 passt zu keinem Bruch."))
    # C5 tf falsch: keine natürliche Zahl
    z, n = 30, 8
    g, r = zerlege(z, n)
    assert r != 0 and Fraction(r, n) == Fraction(3, 4)
    t.append(tf(f"Der Bruch {z}/{n} stellt eine natürliche Zahl dar.", False, C,
                info=f"Falsch. {z} : {n} = {g} Rest {r}. Es bleibt ein Rest. Also ist {z}/{n} = {g} {r}/{n}, gekürzt {g} 3/4. Das ist keine natürliche Zahl."))
    # C6 Zahlenstrahl: Bruch und gemischte Zahlen
    pa, pb, pc = Fraction(3, 4), Fraction(5, 4), Fraction(11, 4)
    t.append(luecke("Lies A, B und C am Zahlenstrahl ab. Nimm den Nenner 4. Schreibe A als Bruch, B und C als gemischte Zahlen.",
                    f"A = {L(3, 4)}\nB = {LW(pb)}\nC = {LW(pc)}", C, wortbank=False,
                    bild=svg_zahlenstrahl(3, 4, [(pa, "A"), (pb, "B"), (pc, "C")]),
                    bildAlt="Zahlenstrahl von 0 bis 3. Jedes Ganze ist in 4 gleich große Teile geteilt. Die Punkte A, B und C sind markiert. "
                            "Wo sie liegen, siehst du im Bild.",
                    tipp="Zähle die kleinen Abschnitte ab der letzten ganzen Zahl.",
                    info="Jeder kleine Abschnitt ist 1/4. A liegt 3 Viertel nach der 0: 3/4. "
                         f"B liegt 1 Viertel nach der 1: {T(pb)}. C liegt 3 Viertel nach der 2: {T(pc)}."))
    assert T(pb) == "1 1/4" and T(pc) == "2 3/4"
    # C7 Zahlenstrahl Fünftel: unechter Bruch und gemischte Zahl
    pa, pb = Fraction(7, 5), Fraction(13, 5)
    t.append(luecke("Lies A und B ab. Schreibe jede Zahl als Bruch mit dem Nenner 5 und als gemischte Zahl.",
                    f"A = {L(7)}/5 = {LW(pa)}\nB = {L(13)}/5 = {LW(pb)}", C, wortbank=False,
                    bild=svg_zahlenstrahl(3, 5, [(pa, "A"), (pb, "B")]),
                    bildAlt="Zahlenstrahl von 0 bis 3. Jedes Ganze ist in 5 gleich große Teile geteilt. Die Punkte A und B sind markiert. "
                            "Wo sie liegen, siehst du im Bild.",
                    info=f"Jeder kleine Abschnitt ist 1/5. A liegt 7 Fünftel nach der 0: 7/5 = {T(pa)}. "
                         f"B liegt 13 Fünftel nach der 0: 13/5 = {T(pb)}."))
    # C8 Welcher Buchstabe?
    punkte = {"A": Fraction(2, 3), "B": Fraction(4, 3), "C": Fraction(7, 3), "D": Fraction(8, 3)}
    ziel = Fraction(7, 3)
    los = [k for k, v in punkte.items() if v == ziel]
    assert los == ["C"]
    t.append(mc("Welcher Buchstabe markiert 7/3?", "C", ["A", "B", "D"], C,
                bild=svg_zahlenstrahl(3, 3, list((v, k) for k, v in punkte.items())),
                bildAlt="Zahlenstrahl von 0 bis 3. Jedes Ganze ist in 3 gleich große Teile geteilt. Die Punkte A, B, C und D sind markiert.",
                tipp="Wandle 7/3 zuerst in eine gemischte Zahl um.",
                info=f"{rechnung(7, 3)}. Von der 2 geht man ein Drittel weiter. Dort liegt C. "
                     + ", ".join(f"{k} = {T(v)}" for k, v in punkte.items() if k != "C") + "."))
    # C9 zwischen welchen natürlichen Zahlen
    items = [(38, 7), (41, 9)]
    zeilen = []
    for i, (z, n) in enumerate(items):
        g, r = zerlege(z, n)
        assert r != 0
        zeilen.append(f"{abc(i)} {z}/{n}: direkt davor {L(g)}, direkt danach {L(g + 1)}")
    t.append(luecke("Zwischen welchen natürlichen Zahlen liegt der Bruch? Schreibe die natürliche Zahl direkt davor und direkt danach.",
                    "\n".join(zeilen), C, wortbank=False,
                    tipp="Wandle zuerst in eine gemischte Zahl um.",
                    info=" ".join(rechnung(z, n) + "." for z, n in items)))
    # C10 tf wahr: natürliche Zahl
    z, n = 36, 9
    assert z % n == 0
    t.append(tf(f"Der Bruch {z}/{n} stellt die natürliche Zahl {z // n} dar.", True, C,
                info=f"Richtig. {z} : {n} = {z // n} ohne Rest. {z} {WORT[n][0]} sind genau {z // n} Ganze."))
    return t


# ---------------------------------------------------------------- Block D: Anwenden und Fehler finden

def block_d():
    t = []
    # D1 Fehler: Rest und Nenner vertauscht
    z, n = 22, 5
    g, r = zerlege(z, n)
    t.append(mc(f"Tim schreibt: {z}/{n} = {g} {n}/{r}. Was hat er falsch gemacht?",
                "Er hat Rest und Nenner vertauscht.",
                ["Er hat zu viele Ganze genommen.", f"Er hätte {z} · {n} rechnen müssen.", "Er hat alles richtig gemacht."], D,
                info=f"{z} : {n} = {g} Rest {r}. Der Rest {r} ist der Zähler, der Nenner {n} bleibt: {z}/{n} = {g} {r}/{n}."))
    # D2 Fehler: Rest falsch
    z, n = 47, 9
    g, r = zerlege(z, n)
    assert (g, r) == (5, 2) and ggt(r - 1, n) == 1
    t.append(mc(f"Mia schreibt: {z}/{n} = {g} {r - 1}/{n}. Wo steckt der Fehler?", "Der Rest ist falsch.",
                ["Die Ganzen sind falsch.", "Der Nenner ist falsch.", "Es ist alles richtig."], D,
                info=f"{g} · {n} = {g * n} und {z} − {g * n} = {r}. Der Rest ist {r}, also {z}/{n} = {g} {r}/{n}. "
                     f"Die {g} Ganzen und der Nenner {n} stimmen."))
    # D3 tf wahr
    t.append(tf("Lena sagt: „Jede gemischte Zahl ist größer als 1.“", True, D,
                info="Richtig. Eine gemischte Zahl hat mindestens 1 Ganzes und dazu noch einen Bruchteil. Beispiel: 1 1/2 ist größer als 1."))
    # D4 Saft
    z, n = 13, 4
    g, r = zerlege(z, n)
    assert r == 1
    t.append(luecke(f"Emma füllt Saft in kleine Flaschen. In jede Flasche passt 1/4 Liter. Sie füllt {z} Flaschen. "
                    f"Das sind {z}/{n} Liter. Schreibe als gemischte Zahl.",
                    f"{z}/{n} l = {lz(z, n)} l", D, wortbank=False,
                    info=f"{rechnung(z, n)}. Emma hat {g} ganze Liter und noch 1/4 Liter."))
    # D5 Runden
    z, n = 8, 3
    g, r = zerlege(z, n)
    t.append(luecke(f"Paul läuft im Park. Eine Runde ist 1/3 km lang. Er läuft {z} Runden. Das sind {z}/{n} km. Schreibe als gemischte Zahl.",
                    f"{z}/{n} km = {lz(z, n)} km", D, wortbank=False,
                    info=f"{rechnung(z, n)}. 3 Runden sind 1 km. Paul läuft {g} km und noch {r}/{n} km."))
    # D6 Muffins
    z, n = 41, 12
    g, r = zerlege(z, n)
    t.append(kurz_zahl(f"Sara backt {z} Muffins. Auf ein Blech passen {n} Muffins. Wie viele Bleche werden ganz voll?", g, D, einheit="Bleche",
                       info=f"{z} : {n} = {g} Rest {r}. {g} Bleche werden voll. {r} Muffins kommen auf ein weiteres Blech. "
                            f"Als Bruch: {z}/{n} Bleche = {g} {r}/{n} Bleche."))
    # D7 mehrere richtige: zwischen 2 und 3
    richtig, falsch = ["9/4", "7/3", "13/5"], ["17/5", "5/3", "13/4"]
    assert all(2 < wert(x) < 3 for x in richtig) and not any(2 < wert(x) < 3 for x in falsch)
    t.append(mc("Welche Zahlen liegen zwischen 2 und 3? Kreuze alle richtigen an.", richtig, falsch, D,
                tipp="Wandle jeden Bruch in eine gemischte Zahl um. Wie viele Ganze sind es?",
                info="Zwischen 2 und 3: " + ", ".join(f"{x} = {gm(*map(int, x.split('/')))}" for x in richtig) + ". "
                     "Nicht dazwischen: " + ", ".join(f"{x} = {gm(*map(int, x.split('/')))}" for x in falsch) + "."))
    # D8 frei: erklären
    z, n = 19, 4
    g, r = zerlege(z, n)
    t.append(frei(f"Erkläre, wie du {z}/{n} in eine gemischte Zahl umwandelst. Schreibe auch das Ergebnis auf.",
                  f"Ich teile den Zähler durch den Nenner: {z} : {n} = {g} Rest {r}. {g} Ganze sind {g * n} Viertel. "
                  f"Es bleiben {r} Viertel übrig. Der Rest {r} ist der Zähler, der Nenner {n} bleibt. Also {z}/{n} = {g} {r}/{n}.",
                  [f"Rechenweg: {z} : {n} = {g} Rest {r} (oder: {g * n} Viertel sind {g} Ganze, {r} Viertel bleiben übrig)",
                   f"Ergebnis: {z}/{n} = {g} {r}/{n}"],
                  2, D))
    # D9 frei: mal statt plus
    assert 2 * Fraction(1, 3) == Fraction(2, 3) < 1
    t.append(frei("Noah sagt: „2 1/3 bedeutet 2 · 1/3.“ Hat er recht? Begründe.",
                  "Nein, Noah hat nicht recht. 2 1/3 bedeutet 2 + 1/3. Das sind 2 Ganze und dazu 1 Drittel. "
                  "2 · 1/3 wäre nur 1/3 + 1/3 = 2/3. Das ist sogar weniger als 1.",
                  ["Antwort: Nein, Noah hat nicht recht.", "Begründung: 2 1/3 bedeutet 2 + 1/3 (2 Ganze und 1 Drittel)."],
                  2, D))
    return t


# ---------------------------------------------------------------- Block E: Klassenarbeits-Mix

def block_e():
    t = []
    # E1 umwandeln: gemischte oder natürliche Zahl
    items = [(38, 9), (54, 9), (61, 10)]
    t.append(luecke("Schreibe als gemischte Zahl oder als natürliche Zahl.",
                    "\n".join(f"{abc(i)} {z}/{n} = {lz(z, n)}" for i, (z, n) in enumerate(items)), E, wortbank=False,
                    info=" ".join(rechnung(z, n) + "." for z, n in items), lesen=[T_UMW, T_NAT]))
    # E2 Sortieren
    items = ["8/9", "12/5", "3 1/4", "1 5/6", "19/20", "25/12"]
    paare = [(x, sorte(x)) for x in items]
    gruppen = {s: [x for x, y in paare if y == s] for s in (ECHT, UNECHT, GEMISCHT)}
    assert all(len(v) == 2 for v in gruppen.values())
    t.append(zuordnen("Echter Bruch, unechter Bruch oder gemischte Zahl? Ordne zu.", paare, E,
                      info=f"Echte Brüche: {' und '.join(gruppen[ECHT])} (Zähler kleiner als Nenner). "
                           f"Unechte Brüche: {' und '.join(gruppen[UNECHT])} (Zähler größer als Nenner). "
                           f"Gemischte Zahlen: {' und '.join(gruppen[GEMISCHT])}.",
                      lesen=T_SORTEN))
    # E3 um wie viel größer als 1 bzw. 2
    (z1, n1), (z2, n2) = (9, 7), (14, 5)
    g2, r2 = zerlege(z2, n2)
    assert zerlege(z1, n1) == (1, 2) and g2 == 2
    t.append(luecke("Ergänze den Zähler. Der Nenner bleibt.",
                    f"a) Um wie viel ist {z1}/{n1} größer als 1?\n{z1}/{n1} = 1 + {L(z1 - n1)}/{n1}\n"
                    f"b) Um wie viel ist {z2}/{n2} größer als 2?\n{z2}/{n2} = 2 + {L(r2)}/{n2}", E, wortbank=False,
                    tipp="Wie viele Teile haben 1 Ganzes und 2 Ganze?",
                    info=f"a) 1 = {n1}/{n1}, und {z1} − {n1} = {z1 - n1}. Also {z1}/{n1} = 1 + {z1 - n1}/{n1}. "
                         f"b) 2 = {2 * n2}/{n2}, und {z2} − {2 * n2} = {r2}. Also {z2}/{n2} = 2 + {r2}/{n2}.",
                    lesen=T_SORTEN))
    # E4 Zahlenstrahl Drittel
    pa, pb, pc = Fraction(2, 3), Fraction(4, 3), Fraction(10, 3)
    t.append(luecke("Lies A, B und C am Zahlenstrahl ab. Schreibe jede Zahl als Bruch mit dem Nenner 3.",
                    f"A = {L(2)}/3\nB = {L(4)}/3\nC = {L(10)}/3", E, wortbank=False,
                    bild=svg_zahlenstrahl(4, 3, [(pa, "A"), (pb, "B"), (pc, "C")]),
                    bildAlt="Zahlenstrahl von 0 bis 4. Jedes Ganze ist in 3 gleich große Teile geteilt. Die Punkte A, B und C sind markiert. "
                            "Wo sie liegen, siehst du im Bild.",
                    info=f"Jeder kleine Abschnitt ist 1/3. Zähle die Drittel ab der 0: A = 2/3, B = 4/3 = {T(pb)}, C = 10/3 = {T(pc)}.",
                    lesen=T_SORTEN))
    # E5 zwischen 1 und 2
    falsch = ["11/5", "4/5", "10/5"]
    assert 1 < Fraction(9, 5) < 2 and not any(1 < wert(x) < 2 for x in falsch)
    t.append(mc("Welche Zahl ist größer als 1 und kleiner als 2?", "9/5", falsch, E,
                info="9/5 = 1 4/5, das liegt zwischen 1 und 2. 11/5 = 2 1/5 ist größer als 2. 4/5 ist kleiner als 1. 10/5 ist genau 2.",
                lesen=T_SORTEN))
    # E6 Begriff
    t.append(kurz("Eine Zahl wie 3 1/2 besteht aus einer natürlichen Zahl und einem echten Bruch. Wie heißt so eine Zahl?",
                  ["gemischte Zahl", "eine gemischte Zahl", "die gemischte Zahl", "gemischte Zahlen", "gemischte Schreibweise",
                   "die gemischte Schreibweise", "eine gemischte Schreibweise", "gemischte Zal", "gemischte Zahll", "gemischde Zahl",
                   "gemischte Schreibweiße"], E,
                  info="3 1/2 ist eine gemischte Zahl: 3 Ganze und dazu 1/2. Man sagt auch: gemischte Schreibweise.",
                  lesen=T_SORTEN))
    # E7 tf falsch: natürliche Zahl?
    z, n = 50, 8
    g, r = zerlege(z, n)
    assert r != 0 and Fraction(r, n) == Fraction(1, 4)
    t.append(tf(f"Der Bruch {z}/{n} stellt die natürliche Zahl {g} dar.", False, E,
                info=f"Falsch. {z} : {n} = {g} Rest {r}. Es bleibt ein Rest. {z}/{n} = {g} {r}/{n}, gekürzt {g} 1/4. "
                     f"Die natürliche Zahl {g} wäre {g * n}/{n}.",
                lesen=T_NAT))
    # E8 Sachaufgabe Viertelstunden
    z, n = 29, 4
    g, r = zerlege(z, n)
    assert r == 1
    t.append(luecke(f"Leonie übt Klavier. In einem Monat übt sie {z} Viertelstunden. Das sind {z}/{n} Stunden. Schreibe als gemischte Zahl.",
                    f"{z}/{n} h = {lz(z, n)} h", E, wortbank=False,
                    info=f"{rechnung(z, n)}. Leonie übt {g} ganze Stunden und noch eine Viertelstunde.",
                    lesen=T_UMW))
    # E9 frei: Unterschied
    t.append(frei("Erkläre den Unterschied zwischen einem echten und einem unechten Bruch. Gib zu jedem ein Beispiel.",
                  "Beim echten Bruch ist der Zähler kleiner als der Nenner. Er ist kleiner als 1, zum Beispiel 2/5. "
                  "Beim unechten Bruch ist der Zähler größer als der Nenner. Er ist größer als 1, zum Beispiel 7/5.",
                  ["echter Bruch: Zähler kleiner als Nenner (kleiner als 1)", "unechter Bruch: Zähler größer als Nenner (größer als 1)",
                   "je ein passendes Beispiel"],
                  3, E, lesen=T_SORTEN))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), aufgaben(), hinweis=HINWEIS, min_aufgaben=40)
    assert len(p["aufgaben"]) <= 48, len(p["aufgaben"])
    nachlesen(p, {A: T_SORTEN, B: T_UMW, C: [T_NAT, T_SORTEN], D: [T_UMW, T_FEHLER], E: [T_SORTEN, T_UMW, T_NAT]})
    for t in p["aufgaben"]:
        if t["abschnitt"] == E:
            assert t.get("lesen"), f"Mix-Aufgabe ohne lesen: {t['frage'][:50]}"
    pruefe_verwechslung(p)
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
        bl = {}
        for t in p["aufgaben"]:
            bl[t["abschnitt"]] = bl.get(t["abschnitt"], 0) + 1
        print("  Blöcke:", bl)
        tfs = [t["richtig"] for t in p["aufgaben"] if t["typ"] == "tf"]
        print("  tf wahr/falsch:", tfs.count(True), "/", tfs.count(False), " frei:", sum(t["typ"] == "frei" for t in p["aufgaben"]))
        print("  Wörter je Lernblatt-Abschnitt:", [woerter(s["text"]) for s in p["lernblatt"]])
