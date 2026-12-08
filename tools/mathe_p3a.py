"""Mathe Teil 3a: Brüche erweitern (Mathearbeit 15.12.2026). Erweitern mit vorgegebener Zahl, Erweiterungszahl und fehlende Zahlen
finden, auf einen bestimmten Nenner (auch 10, 100, 1000) erweitern, gemischte Zahlen erweitern, typische Fehler finden.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden. Keine Aufgabe aus dem alten Minitest (build_mathe_brueche.py)
übernommen: dessen Zahlen stehen in ALT_MINITEST und werden von erw() abgewiesen."""
from mathe_lib import *                                  # noqa: F401,F403
from mathe_lib import _sektor, _label, _svg              # für die eigene Zeichnung svg_gemischt_gleich

ID = "mathe-3a-erweitern"
TITEL = "Mathe Teil 3a: Brüche erweitern"
BESCHREIBUNG = ("Brüche erweitern: mit einer vorgegebenen Zahl, auf einen bestimmten Nenner (auch 10, 100 und 1000) "
                "und mit fehlenden Zahlen. Dazu gemischte Zahlen erweitern und typische Fehler finden.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder: "
           "Ganze, Zähler, Nenner. Alle Aufgaben und Namen sind selbst ausgedacht. "
           "Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_ERW = "Erweitern: Zähler und Nenner mal dieselbe Zahl"
T_FEHLT = "Fehlende Zahlen beim Erweitern ergänzen"
T_NENNER = "Auf einen bestimmten Nenner erweitern"
T_GEM = "Gemischte Zahlen erweitern"
T_FEHLER = "Typische Fehler beim Erweitern"

A = "A – Erweitern verstehen"
B = "B – Fehlende Zahlen ergänzen"
C = "C – Auf einen bestimmten Nenner erweitern"
D = "D – Gemischte Zahlen und Fehler finden"
E = "E – Klassenarbeits-Mix"


# ---------------------------------------------------------------- Helfer

# (Zähler, Nenner, Erweiterungszahl) aus dem alten Minitest vom 19.11.2026: kommen hier nicht noch einmal vor.
ALT_MINITEST = {(3, 4, 5), (2, 5, 3), (1, 3, 4), (5, 6, 2), (3, 7, 5), (3, 8, 7), (2, 3, 4), (5, 6, 4), (4, 9, 3),
                (3, 4, 3), (5, 8, 6), (5, 8, 7), (1, 2, 6), (1, 4, 3)}


def erw(z, n, k):
    """z/n mit k erweitern (Prüfung über erweitert); Zahlen aus dem alten Minitest sind nicht erlaubt."""
    assert (z, n, k) not in ALT_MINITEST, f"{z}/{n} mit {k} stand schon im Minitest"
    return erweitert(z, n, k)


def ezahl(alt, neu):
    """Erweiterungszahl neu : alt (muss glatt aufgehen und mindestens 2 sein)."""
    assert neu % alt == 0 and neu // alt >= 2, (alt, neu)
    return neu // alt


def auf_nenner(z, n, nn):
    """z/n auf den Nenner nn erweitern -> (neuer Zähler, Erweiterungszahl)."""
    k = ezahl(n, nn)
    z2, n2 = erw(z, n, k)
    assert n2 == nn
    return z2, k


def erw_gem(g, z, n, k):
    """Gemischte Zahl g z/n mit k erweitern: Die Ganzen bleiben, nur der Bruchteil wird erweitert."""
    z2, n2 = erw(z, n, k)
    assert g + Fraction(z, n) == g + Fraction(z2, n2) and 0 < z2 < n2
    return g, z2, n2


def zerlegung(n):
    """Nenner als Malaufgabe aus Primzahlen: 12 -> '2 · 2 · 3'."""
    f, p = [], 2
    while n > 1:
        while n % p == 0:
            f.append(p)
            n //= p
        p += 1
    return " · ".join(map(str, f))


def nur_2_und_5(n):
    while n % 2 == 0:
        n //= 2
    while n % 5 == 0:
        n //= 5
    return n == 1


def stufenzahl(z, n):
    """Kleinste Stufenzahl (10, 100, 1000), auf die man den vollständig gekürzten Bruch z/n erweitern kann, sonst None.
    Prüft dabei die Regel aus dem Lernblatt (nur die Faktoren 2 und 5 im Nenner)."""
    assert ist_voll(z, n), (z, n)
    for s in (10, 100, 1000):
        if s % n == 0:
            assert nur_2_und_5(n)
            return s
    assert not nur_2_und_5(n), f"Nenner {n} hat nur 2 und 5, passt aber nicht in 1000: hier nicht verwenden"
    return None


WORT_MIT = ["mit", "mal", "·"]   # kurz_zahl: auch „mit 40“, „mal 40“, „· 40“ gelten


def mc_buchstaben(frage, richtig, buchstaben, abschnitt, vorsatz="", **kw):
    """Auswahl zu einem Bild mit Teilen A, B, C …: Antworten in fester Reihenfolge, nicht gemischt
    (die App setzt eigene Buchstaben-Kästchen davor). richtig: Buchstabe oder Liste von Buchstaben."""
    rl = [richtig] if isinstance(richtig, str) else list(richtig)
    assert rl and all(x in buchstaben for x in rl)
    antworten = [vorsatz + b for b in buchstaben]
    falsch = [vorsatz + b for b in buchstaben if b not in rl]
    r = [vorsatz + x for x in rl]
    t = mc(frage, r[0] if len(r) == 1 else r, falsch, abschnitt, mischen=False, **kw)
    t["antworten"] = antworten
    t["richtig"] = buchstaben.index(rl[0]) if len(rl) == 1 else [buchstaben.index(x) for x in rl]
    return t


def abc(teile):
    """Mehrteilige Aufgabe: 'a) …\nb) …'."""
    return "\n".join(f"{'abcd'[i]}) {x}" for i, x in enumerate(teile))


def abc_info(teile):
    return " ".join(f"{'abcd'[i]}) {x}." for i, x in enumerate(teile))


def _kreis(cx, cy, r, n, k):
    return "".join(_sektor(cx, cy, r, 360 * j / n, 360 * (j + 1) / n, BLAU if j < k else "#ffffff") for j in range(n))


def svg_gemischt_gleich(g, a, b, r=60):
    """Eigene Zeichnung: g Ganze und Bruchteil a = g Ganze und Bruchteil b (zwei Gruppen von Kreisen mit „=“ dazwischen).
    a, b: (Zähler, Nenner). Die Ganzen sind in gleich viele Stücke geteilt wie der Bruchteil daneben. Unter jeder Gruppe die gemischte Zahl."""
    assert Fraction(*a) == Fraction(*b)
    abst = 2 * r + 16
    cy = r + 14
    teile, x = [], 10
    for i, (z, n) in enumerate((a, b)):
        x0 = x
        for j in range(g + 1):
            teile.append(_kreis(x + r + 8, cy, r, n, n if j < g else z))
            x += abst
        teile.append(_label((x0 + x) / 2, 2 * r + 58, f"{g} {z}/{n}", size=26, weight="bold"))
        if i == 0:
            teile.append(_label(x + 34, cy + 15, "=", size=46, weight="bold"))
            x += 68
    return _svg(x + 10, 2 * r + 74, "".join(teile))


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    e2, e3 = erw(3, 5, 2), erw(3, 5, 3)
    # Fehlende Zahl
    f_z, f_k = auf_nenner(4, 7, 35)
    f_kz = ezahl(5, 30)
    f_n = erw(5, 6, f_kz)[1]
    # Bestimmter Nenner
    h_z, h_k = auf_nenner(3, 4, 100)
    s1, s2, s3 = auf_nenner(1, 2, 10)[0], auf_nenner(7, 20, 100)[0], auf_nenner(3, 8, 1000)[0]
    zz_k = ezahl(2, 10)
    zz_n = erw(2, 9, zz_k)[1]
    assert stufenzahl(3, 40) == 1000 and stufenzahl(1, 12) is None and stufenzahl(1, 3) is None
    # Gemischte Zahlen
    _, g_z, g_n = erw_gem(1, 2, 3, 5)
    q_z, q_k = auf_nenner(1, 4, 20)
    # Typische Fehler
    t_z, t_n = erw(2, 7, 3)
    _, u_z, u_n = erw_gem(2, 1, 4, 2)
    v_k = ezahl(8, 40)
    assert Fraction(2 + 3, 7 + 3) != Fraction(2, 7) and Fraction(2, 21) != Fraction(2, 7)

    return [
        lb(T_ERW,
           "Ein Bruch hat einen **Zähler** (oben) und einen **Nenner** (unten). Dazwischen steht der **Bruchstrich**. "
           "3/5 liest man „drei Fünftel“.\n\n"
           "**Erweitern** heißt: Du nimmst **Zähler und Nenner mal dieselbe Zahl**. Diese Zahl heißt **Erweiterungszahl**.\n\n"
           f"Beispiel: Erweitere 3/5 mit 3. Rechne 3 · 3 = {e3[0]} und 5 · 3 = {e3[1]}. Also ist 3/5 = {bruch(*e3)}.\n\n"
           f"Was passiert dabei? Jedes Fünftel wird in 3 kleinere Stücke geteilt. Aus 5 Stücken werden {e3[1]} Stücke. "
           f"Aus 3 gefärbten Stücken werden {e3[0]}. Die Stücke sind kleiner, aber es sind mehr. "
           "Die gefärbte Fläche bleibt gleich groß. Darum hat der neue Bruch **denselben Wert**.\n\n"
           f"Brüche mit demselben Wert heißen **gleichwertig**: 3/5 = {bruch(*e2)} = {bruch(*e3)}. Das zeigt das Bild.\n\n"
           "Du darfst mit jeder natürlichen Zahl ab 2 erweitern. Mit 0 geht es nicht, denn der Nenner darf nie 0 sein.",
           merke="Erweitern heißt: Zähler und Nenner mit derselben Zahl malnehmen, dann bleibt der Wert gleich.",
           bild=svg_streifen([(3, 5), e2, e3]),
           bildAlt=f"Drei gleich lange Streifen: 3/5, {bruch(*e2)} und {bruch(*e3)}. Bei allen ist gleich viel gefärbt, nur die Stücke sind verschieden groß."),
        lb(T_FEHLT,
           "Manchmal fehlt eine Zahl, zum Beispiel bei 4/7 = ?/35. So gehst du vor:\n\n"
           "- Schau, welche Zahlen du schon kennst. Hier sind es die Nenner 7 und 35.\n"
           f"- Finde die Erweiterungszahl: 35 : 7 = {f_k}.\n"
           f"- Nimm den Zähler mit derselben Zahl mal: 4 · {f_k} = {f_z}.\n\n"
           f"Ergebnis: 4/7 = {f_z}/35.\n\n"
           "Fehlt der Nenner, geht es genauso. Beispiel: 5/6 = 30/?. Jetzt kennst du die beiden Zähler. "
           f"30 : 5 = {f_kz}. Also ist der Nenner 6 · {f_kz} = {f_n}. Ergebnis: 5/6 = 30/{f_n}.\n\n"
           "Fragt die Aufgabe nach der **Erweiterungszahl**, teilst du den neuen Nenner durch den alten Nenner. "
           "Du kannst auch den neuen Zähler durch den alten Zähler teilen. Beides gibt dieselbe Zahl.\n\n"
           "Probe: Teile den neuen Zähler und den neuen Nenner durch die Erweiterungszahl. "
           "Kommst du beim alten Bruch an, stimmt es.",
           merke="Erst die Erweiterungszahl finden, dann die fehlende Zahl mit ihr ausrechnen.",
           bild=svg_rechenweg(4, 7, "·", f_k),
           bildAlt=f"4/7 wird mit {f_k} erweitert: Zähler und Nenner mal {f_k}. Ergebnis {f_z}/35."),
        lb(T_NENNER,
           "Oft ist der neue Nenner vorgegeben. Dann fragst du: Wie oft passt der alte Nenner in den neuen Nenner?\n\n"
           f"Beispiel: Erweitere 3/4 auf den Nenner 100. Rechne 100 : 4 = {h_k}. Du erweiterst also mit {h_k}: "
           f"3 · {h_k} = {h_z}. Ergebnis: 3/4 = {h_z}/100.\n\n"
           f"Wichtig sind die **Stufenzahlen** 10, 100 und 1000. Beispiele: 1/2 = {s1}/10, 7/20 = {s2}/100 und 3/8 = {s3}/1000.\n\n"
           "Das klappt nicht bei jedem Bruch. Der Nenner muss genau in die Stufenzahl hineinpassen. "
           "So prüfst du es: Zerlege den Nenner in eine Malaufgabe mit möglichst kleinen Zahlen. "
           f"Kommen nur 2 und 5 vor, gibt es eine passende Stufenzahl (40 = {zerlegung(40)}, passt in 1000). "
           f"Kommt eine andere Zahl vor, zum Beispiel 3 oder 7, klappt es nie (12 = {zerlegung(12)}). "
           "Darum kann man 1/3 nicht auf 10, 100 oder 1000 erweitern. Das gilt für Brüche, die vollständig gekürzt sind.\n\n"
           f"Auch der neue **Zähler** kann vorgegeben sein. Beispiel: 2/9 = 10/?. Rechne 10 : 2 = {zz_k}. "
           f"Dann ist der Nenner 9 · {zz_k} = {zz_n}.",
           merke="Neuer Nenner geteilt durch alten Nenner ergibt die Erweiterungszahl.",
           bild=svg_rechenweg(3, 4, "·", h_k),
           bildAlt=f"3/4 wird mit {h_k} erweitert: Zähler und Nenner mal {h_k}. Ergebnis {h_z}/100."),
        lb(T_GEM,
           "Eine **gemischte Zahl** besteht aus Ganzen und einem Bruch. "
           "2 3/4 liest man „zwei drei Viertel“ und meint 2 + 3/4.\n\n"
           "Beim Erweitern einer gemischten Zahl bleiben die **Ganzen gleich**. Nur der **Bruchteil** wird erweitert.\n\n"
           f"Beispiel: Erweitere 1 2/3 mit 5. Die 1 bleibt stehen. Aus 2/3 wird {g_z}/{g_n}. Ergebnis: 1 2/3 = 1 {g_z}/{g_n}.\n\n"
           "Warum bleiben die Ganzen? Ein Ganzes bleibt ein Ganzes, auch wenn du es in kleinere Stücke schneidest. "
           f"Im Bild ist jedes Ganze erst in 3 und dann in {g_n} Stücke geteilt. Gefärbt ist beide Male gleich viel.\n\n"
           f"Auf einen bestimmten Nenner geht es genauso. Beispiel: 3 1/4 auf den Nenner 20. 20 : 4 = {q_k}, "
           f"also 1 · {q_k} = {q_z}. Ergebnis: 3 1/4 = 3 {q_z}/20.\n\n"
           f"Achtung: Nimm die Ganzen nicht mal! 1 2/3 mit 5 ist nicht 5 {g_z}/{g_n}. Das wäre viel zu viel.",
           merke="Bei gemischten Zahlen erweiterst du nur den Bruchteil, die Ganzen bleiben stehen.",
           bild=svg_gemischt_gleich(1, (2, 3), (g_z, g_n)),
           bildAlt=f"Links 1 2/3: ein ganzer Kreis in 3 Stücken und ein Kreis mit 2 von 3 Stücken gefärbt. "
                   f"Rechts 1 {g_z}/{g_n}: ein ganzer Kreis in {g_n} Stücken und ein Kreis mit {g_z} von {g_n} Stücken gefärbt. Beide Seiten zeigen gleich viel."),
        lb(T_FEHLER,
           "Diese Fehler passieren beim Erweitern oft. Wenn du sie kennst, kannst du sie vermeiden.\n\n"
           f"- Nur den Nenner malnehmen: 2/7 mit 3 ist nicht 2/{t_n}. Richtig ist {t_z}/{t_n}.\n"
           "- Plus statt mal: 2/7 mit 3 ist nicht 5/10. Erweitern heißt immer malnehmen.\n"
           f"- Die Ganzen mit malnehmen: 2 1/4 mit 2 ist nicht 4 {u_z}/{u_n}. Richtig ist 2 {u_z}/{u_n}.\n"
           f"- Falsche Erweiterungszahl: Bei 3/8 = ?/40 ist die Erweiterungszahl 40 : 8 = {v_k}. Sie ist nicht 40 − 8 = {40 - 8}.\n"
           f"- Denken, der Bruch wird größer: {t_z}/{t_n} sieht größer aus als 2/7. Beide haben aber denselben Wert.\n\n"
           "Mache am Ende die Probe. Teile den neuen Zähler und den neuen Nenner durch die Erweiterungszahl. "
           "Dann musst du wieder beim alten Bruch sein.",
           merke="Erweitern heißt immer: Zähler mal und Nenner mal, beide mit derselben Zahl."),
    ]


# ---------------------------------------------------------------- Aufgaben

def block_a():
    t = []
    # A1 Fachwörter (Wortbank)
    t.append(luecke("Ergänze die Fachwörter. Ziehe die Wörter in die Lücken.",
                    "Die Zahl über dem Bruchstrich heißt {{Zähler}}.\n"
                    "Die Zahl unter dem Bruchstrich heißt {{Nenner}}.\n"
                    "Beim {{Erweitern}} nimmst du beide Zahlen mal dieselbe Zahl.\n"
                    "Diese Zahl heißt {{Erweiterungszahl}}.\n"
                    "Der Wert des Bruchs {{bleibt gleich}}.",
                    A, extra=["Kürzen", "Kürzungszahl", "wird größer"],
                    info="Der Zähler steht oben, der Nenner unten. Erweitern heißt: Zähler und Nenner mal dieselbe Zahl. "
                         "Diese Zahl ist die Erweiterungszahl. Der Bruch sieht anders aus, sein Wert bleibt aber gleich."))
    # A2 mc: mit 3 erweitern
    z, n, k = 5, 7, 3
    z2, n2 = erw(z, n, k)
    falsch = [bruch(z + k, n + k), bruch(z, n2), bruch(z2, n)]
    mc_falsch_pruefen(Fraction(z, n), falsch)
    t.append(mc(f"Du erweiterst {bruch(z, n)} mit {k}. Welcher Bruch entsteht?", bruch(z2, n2), falsch, A,
                info=f"Zähler und Nenner mal {k}: {z} · {k} = {z2} und {n} · {k} = {n2}. "
                     f"{falsch[0]} entsteht, wenn man plus {k} rechnet. Bei {falsch[1]} und {falsch[2]} wurde nur eine Zahl malgenommen."))
    # A3 drei Brüche erweitern
    items = [(2, 9, 4), (7, 10, 3), (1, 6, 5)]
    teile, inf = [], []
    for z, n, k in items:
        z2, n2 = erw(z, n, k)
        teile.append(f"{bruch(z, n)} mit {k}: {bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{z} · {k} = {z2} und {n} · {k} = {n2}")
    t.append(luecke("Erweitere mit der angegebenen Zahl.", abc(teile), A, wortbank=False,
                    info="Zähler und Nenner mal dieselbe Zahl. " + abc_info(inf)))
    # A4 tf wahr
    z2, n2 = erw(1, 2, 4)
    t.append(tf("Beim Erweitern werden die Stücke kleiner. Dafür sind es mehr Stücke.", True, A,
                info=f"Beispiel: 1/2 mit 4 erweitert ist {bruch(z2, n2)}. Jede Hälfte wird in 4 kleine Stücke geteilt. "
                     f"Statt 1 von 2 Stücken sind jetzt {z2} von {n2} Stücken gefärbt. Die gefärbte Fläche bleibt gleich groß."))
    # A5 tf falsch
    z2, n2 = erw(3, 8, 2)
    t.append(tf("Erweitert man 3/8 mit 2, wird der Bruch doppelt so groß.", False, A,
                info=f"3/8 mit 2 erweitert ist {bruch(z2, n2)}. Die Stücke sind nur halb so groß, dafür sind es doppelt so viele. "
                     f"Der Wert bleibt gleich: 3/8 = {bruch(z2, n2)}."))
    # A6 Streifen ablesen
    z, n, k = 4, 5, 3
    z2, n2 = erw(z, n, k)
    t.append(luecke(f"Beide Streifen sind gleich lang. Oben siehst du {bruch(z, n)}. Der untere Streifen hat {n2} gleich große Teile. "
                    "Lies ab und ergänze.",
                    f"{bruch(z, n)} = {L(z2, n2)}\nErweiterungszahl: {L(k)}", A, wortbank=False,
                    bild=svg_streifen([(z, n), (z2, n2, None)]),
                    bildAlt=f"Zwei gleich lange Streifen. Oben: {n} Teile, {z} davon gefärbt. Unten: {n2} Teile. "
                            "Wie viele davon gefärbt sind, siehst du im Bild.",
                    tipp="Zähle unten die gefärbten Teile.",
                    info=f"Unten sind {z2} von {n2} Teilen gefärbt: {bruch(z2, n2)}. Jedes Fünftel ist in {k} Teile geteilt "
                         f"({n2} : {n} = {k}). Also wurde mit {k} erweitert: {z} · {k} = {z2}."))
    # A7 Streifen: welche zeigen denselben Anteil? (mehrere richtig)
    basis = (3, 4)
    reihen = {"A": erw(3, 4, 2), "B": (8, 10), "C": erw(3, 4, 4), "D": (5, 6)}
    gleich = [b for b, f in reihen.items() if Fraction(*f) == Fraction(*basis)]
    assert gleich == ["A", "C"] and all(Fraction(*reihen[b]) > Fraction(*basis) for b in "BD")
    t.append(mc_buchstaben("Oben siehst du 3/4. Welche Streifen zeigen denselben Anteil? Kreuze alle richtigen an.",
                gleich, list(reihen), A, vorsatz="Streifen ",
                bild=svg_streifen([basis] + [(f[0], f[1], b) for b, f in reihen.items()]),
                bildAlt="Fünf gleich lange Streifen. Oben 3/4. Darunter die Streifen A, B, C und D mit verschieden vielen Teilen. "
                        "Wie viel gefärbt ist, siehst du im Bild.",
                tipp="Schau, wo die Färbung endet. Endet sie an derselben Stelle wie oben?",
                info=f"A zeigt {bruch(*reihen['A'])}, das ist 3/4 mit 2 erweitert. C zeigt {bruch(*reihen['C'])}, das ist 3/4 mit 4 erweitert. "
                     f"B zeigt {bruch(*reihen['B'])} und D zeigt {bruch(*reihen['D'])}. Dort ist die gefärbte Fläche länger als oben. "
                     "Das sind andere Anteile."))
    # A8 zuordnen gleichwertig
    paare_z = [(1, 5, 4), (2, 9, 3), (3, 8, 5), (5, 12, 2), (4, 7, 2)]
    paare = [(bruch(z, n), bruch(*erw(z, n, k))) for z, n, k in paare_z]
    rechts = [wert(b) for _, b in paare]
    assert len(set(rechts)) == len(rechts)
    extra = "5/20"
    assert all(wert(extra) != wert(a) for a, _ in paare)
    t.append(zuordnen("Ordne jedem Bruch den gleichwertigen Bruch zu.", paare, A, extra=[extra],
                      tipp="Prüfe: Wurden Zähler und Nenner mit derselben Zahl malgenommen?",
                      info="; ".join(f"{a} = {b} (mit {k} erweitert)" for (a, b), (_, _, k) in zip(paare, paare_z)) +
                           f". {extra} passt zu keinem Bruch. Es hat denselben Wert wie 1/4."))
    assert wert(extra) == Fraction(1, 4)
    # A9 Pizzen ablesen
    z, n, k = 2, 3, 3
    z2, n2 = erw(z, n, k)
    t.append(luecke("Die Pizzen A und B sind gleich groß. Bei beiden ist gleich viel gefärbt. "
                    "Lies die Brüche ab. Gib dann die Erweiterungszahl an.",
                    f"Pizza A: {L(z, n)}\nPizza B: {L(z2, n2)}\nErweiterungszahl: {L(k)}", A, wortbank=False,
                    bild=svg_kreise([(n, z), (n2, z2)], beschriftung=["A", "B"]),
                    bildAlt="Zwei gleich große Pizzen A und B. Sie sind in verschieden viele gleich große Stücke geteilt. "
                            "Einige Stücke sind gefärbt. Wie viele, siehst du im Bild.",
                    info=f"A: {z} von {n} Stücken sind gefärbt, also {bruch(z, n)}. B: {z2} von {n2} Stücken, also {bruch(z2, n2)}. "
                         f"Jedes Stück von A ist bei B in {k} Stücke geteilt ({n2} : {n} = {k}). Die Erweiterungszahl ist {k}."))
    # A10 Fachwort
    z2, n2 = erw(4, 9, 2)
    t.append(kurz(f"4/9 und {bruch(z2, n2)} haben denselben Wert. Wie nennt man solche Brüche?",
                  ["gleichwertig", "gleichwertige", "gleichwertige Brüche", "gleichwertigen", "gleichwertigen Brüche",
                   "gleichwertige Brueche", "gleichwertigen Brueche",
                   "wertgleich", "wertgleiche", "wertgleiche Brüche", "wertgleichen Brüche",
                   "äquivalent", "äquivalente", "äquivalente Brüche", "äquivalenten Brüche",
                   "aequivalent", "aequivalente", "aequivalente Brüche",
                   # typische LRS-Schreibungen
                   "gleichwertich", "gleichwärtig", "gleichwerdig", "gleich wertig", "glechwertig", "gleichwertik",
                   "equivalent", "ekwivalent"], A,
                  info=f"Brüche mit demselben Wert heißen gleichwertig. {bruch(z2, n2)} ist 4/9 mit 2 erweitert."))
    return t


def block_b():
    t = []
    # B1 Zähler fehlt
    teile, inf = [], []
    for z, n, nn in [(3, 5, 20), (6, 11, 44), (7, 12, 60)]:
        z2, k = auf_nenner(z, n, nn)
        teile.append(f"{bruch(z, n)} = {L(z2)}/{nn}")
        inf.append(f"{nn} : {n} = {k}, also {z} · {k} = {z2}")
    t.append(luecke("Welche Zahl fehlt? Ergänze den Zähler.", abc(teile), B, wortbank=False,
                    tipp="Vergleiche zuerst die Nenner. Wie oft passt der alte Nenner in den neuen?",
                    info="Erst die Erweiterungszahl, dann der Zähler. " + abc_info(inf)))
    # B2 Nenner fehlt (Zähler vorgegeben)
    teile, inf = [], []
    for z, n, zz in [(2, 7, 10), (5, 9, 20), (3, 10, 9)]:
        k = ezahl(z, zz)
        n2 = erw(z, n, k)[1]
        teile.append(f"{bruch(z, n)} = {zz}/{L(n2)}")
        inf.append(f"{zz} : {z} = {k}, also {n} · {k} = {n2}")
    t.append(luecke("Welche Zahl fehlt? Ergänze den Nenner.", abc(teile), B, wortbank=False,
                    tipp="Hier kennst du beide Zähler. Vergleiche sie.",
                    info="Die Erweiterungszahl findest du über die Zähler. " + abc_info(inf)))
    # B3 erst Erweiterungszahl, dann Zähler
    z, n, nn = 5, 6, 42
    z2, k = auf_nenner(z, n, nn)
    t.append(luecke(f"{bruch(z, n)} soll den Nenner {nn} bekommen. Finde zuerst die Erweiterungszahl. Ergänze dann den Zähler.",
                    f"Erweiterungszahl: {L(k)}\n{bruch(z, n)} = {L(z2)}/{nn}", B, wortbank=False,
                    info=f"{nn} : {n} = {k}. Die Erweiterungszahl ist {k}. Dann {z} · {k} = {z2}. Also ist {bruch(z, n)} = {bruch(z2, nn)}."))
    # B4 mc mit typischen Fehlern
    z, n, nn = 7, 8, 40
    z2, k = auf_nenner(z, n, nn)
    plus = z + (nn - n)
    falsch = [str(plus), str(k), str(z * n)]
    assert len({str(z2), *falsch}) == 4
    t.append(mc(f"Welche Zahl fehlt? {bruch(z, n)} = ?/{nn}", str(z2), falsch, B,
                info=f"{nn} : {n} = {k}, also {z} · {k} = {z2}. {plus} entsteht, wenn man plus rechnet "
                     f"({nn} − {n} = {nn - n} und {z} + {nn - n} = {plus}). {k} ist nur die Erweiterungszahl. {z * n} ist {z} · {n}."))
    # B5 reihenfolge: Lösungsweg
    z, n, nn = 3, 7, 28
    z2, k = auf_nenner(z, n, nn)
    t.append(reihenfolge(f"Wie löst du {bruch(z, n)} = ?/{nn}? Bringe die Schritte in die richtige Reihenfolge.",
                         [f"Die Nenner {n} und {nn} vergleichen.",
                          f"Die Erweiterungszahl ausrechnen: {nn} : {n} = {k}.",
                          f"Den Zähler mal {k} nehmen: {z} · {k} = {z2}.",
                          f"Das Ergebnis aufschreiben: {bruch(z, n)} = {bruch(z2, nn)}.",
                          f"Die Probe machen: {z2} : {k} = {z} und {nn} : {k} = {n}."], B,
                         info="Erst die Nenner vergleichen. Dann die Erweiterungszahl ausrechnen und den Zähler damit malnehmen. "
                              "Zum Schluss das Ergebnis aufschreiben und die Probe machen."))
    # B6 tf wahr
    z2, n2 = erw(2, 3, 7)
    t.append(tf(f"Bei 2/3 = {z2}/? fehlt der Nenner {n2}.", True, B,
                info=f"{z2} : 2 = 7. Die Erweiterungszahl ist 7. Also 3 · 7 = {n2}. Es stimmt: 2/3 = {bruch(z2, n2)}."))
    # B7 tf falsch (plus statt mal)
    z, n, nn = 4, 5, 30
    z2, k = auf_nenner(z, n, nn)
    lea = z + (nn - n)
    assert Fraction(lea, nn) != Fraction(z, n)
    t.append(tf(f"Lea soll {bruch(z, n)} auf den Nenner {nn} erweitern. Sie schreibt {bruch(lea, nn)}. Das ist richtig.", False, B,
                info=f"Lea hat plus gerechnet: {nn} − {n} = {nn - n} und {z} + {nn - n} = {lea}. "
                     f"Richtig ist: {nn} : {n} = {k} und {z} · {k} = {z2}. Also {bruch(z, n)} = {bruch(z2, nn)}."))
    # B8 Kette
    z, n, ks = 2, 7, [2, 3, 4, 5]
    reihe = [erw(z, n, k) for k in ks]
    kette = [bruch(z, n)] + [f"{a}/{L(b)}" if i % 2 == 0 else f"{L(a)}/{b}" for i, (a, b) in enumerate(reihe)]
    t.append(luecke("Erweitere immer weiter. Ergänze die fehlenden Zahlen in der Kette.", " = ".join(kette), B, wortbank=False,
                    tipp="Schau auf die Zahl, die schon dasteht. Mit welcher Zahl wurde erweitert?",
                    info=f"Alle Brüche haben denselben Wert wie {bruch(z, n)}: " +
                         ", ".join(f"mit {k} erweitert {bruch(a, b)}" for k, (a, b) in zip(ks, reihe)) + "."))
    # B9 Sachaufgabe Schokolade
    z, n, k = 3, 5, 4
    assert n == 5
    z2, n2 = erw(z, n, k)
    t.append(kurz_zahl(f"Noah hat {bruch(z, n)} einer Tafel Schokolade. Er bricht jedes Fünftel in {k} gleich große Stückchen. "
                       "Wie viele Stückchen hat er jetzt?", z2, B, einheit="Stückchen",
                       tipp="Das ist Erweitern. Welche Zahl ist die Erweiterungszahl?",
                       info=f"Jedes Fünftel wird zu {k} Stückchen. Das ist Erweitern mit {k}: {bruch(z, n)} = {bruch(z2, n2)}. "
                            f"Noah hat {z} · {k} = {z2} Stückchen. Die ganze Tafel hätte {n2} Stückchen."))
    return t


def block_c():
    t = []
    # C1 auf Nenner 24
    nn = 24
    teile, inf = [], []
    for z, n in [(1, 3), (3, 4), (3, 8), (7, 12)]:
        z2, k = auf_nenner(z, n, nn)
        teile.append(f"{bruch(z, n)} = {L(z2)}/{nn}")
        inf.append(f"{nn} : {n} = {k}, {z} · {k} = {z2}")
    t.append(luecke(f"Erweitere auf den Nenner {nn}.", abc(teile), C, wortbank=False,
                    tipp="Rechne zuerst 24 : Nenner. So bekommst du die Erweiterungszahl.",
                    info=abc_info(inf)))
    # C2 auf Nenner 100
    nn = 100
    teile, inf = [], []
    for z, n in [(1, 4), (3, 20), (7, 25), (9, 50)]:
        z2, k = auf_nenner(z, n, nn)
        teile.append(f"{bruch(z, n)} = {L(z2)}/{nn}")
        inf.append(f"{nn} : {n} = {k}, {z} · {k} = {z2}")
    t.append(luecke(f"Erweitere auf den Nenner {nn}.", abc(teile), C, wortbank=False, info=abc_info(inf)))
    # C3 auf 10 und 1000
    teile, inf = [], []
    for z, n, nn in [(4, 5, 10), (1, 8, 1000), (7, 40, 1000)]:
        z2, k = auf_nenner(z, n, nn)
        teile.append(f"{bruch(z, n)} = {L(z2)}/{nn}")
        inf.append(f"{nn} : {n} = {k}, {z} · {k} = {z2}")
    t.append(luecke("Erweitere auf den angegebenen Nenner.", abc(teile), C, wortbank=False,
                    tipp="Die Erweiterungszahl ist neuer Nenner geteilt durch alten Nenner.",
                    info=abc_info(inf)))
    # C4 Erweiterungszahl für 1000
    z, n, nn = 11, 25, 1000
    z2, k = auf_nenner(z, n, nn)
    t.append(kurz_zahl(f"Mit welcher Zahl musst du {bruch(z, n)} erweitern, damit der Nenner {nn} wird?", k, C, wort=WORT_MIT,
                       tipp="Wie oft passt 25 in 100? Und wie oft dann in 1000?",
                       info=f"{nn} : {n} = {k}. Also ist {bruch(z, n)} = {bruch(z2, nn)}."))
    # C5 mc: Welche kann man auf 100 erweitern? (mehrere richtig)
    kand = ["1/2", "2/3", "9/20", "7/30", "4/25", "3/7"]
    ja = [b for b in kand if stufenzahl(*map(int, b.split("/"))) in (10, 100)]
    nein = [b for b in kand if b not in ja]
    assert ja == ["1/2", "9/20", "4/25"] and all(100 % wert(b).denominator for b in nein)
    t.append(mc("Welche Brüche kann man auf den Nenner 100 erweitern? Kreuze alle richtigen an.", ja, nein, C,
                tipp="Prüfe bei jedem Nenner: Geht 100 : Nenner glatt auf?",
                info=" ".join(f"{b} = {auf_nenner(*map(int, b.split('/')), 100)[0]}/100." for b in ja) +
                     f" Bei {nein[0]}, {nein[1]} und {nein[2]} geht 100 : Nenner nicht glatt auf. "
                     f"In 3 und in 7 steckt keine 2 und keine 5. 30 = {zerlegung(30)}, darin steckt eine 3."))
    assert [wert(b).denominator for b in nein] == [3, 30, 7] and zerlegung(30) == "2 · 3 · 5"
    # C6 tf falsch
    assert stufenzahl(5, 12) is None
    t.append(tf("Man kann 5/12 auf den Nenner 10, 100 oder 1000 erweitern.", False, C,
                info=f"12 = {zerlegung(12)}. In 12 steckt eine 3. Darum passt 12 in keine Stufenzahl: "
                     "100 : 12 und 1000 : 12 gehen nicht glatt auf."))
    # C7 tf wahr
    z2, k = auf_nenner(5, 8, 1000)
    assert stufenzahl(5, 8) == 1000
    t.append(tf("Man kann 5/8 auf den Nenner 1000 erweitern.", True, C,
                info=f"1000 : 8 = {k}. Also ist 5/8 = {z2}/1000. 8 = {zerlegung(8)}, im Nenner stecken nur Zweien."))
    # C8 zuordnen: kleinste Stufenzahl
    links = [(3, 5), (3, 25), (3, 40), (1, 6)]
    paare, inf = [], []
    for z, n in links:
        s = stufenzahl(z, n)
        paare.append((bruch(z, n), str(s) if s else "geht nicht"))
        if s:
            z2, k = auf_nenner(z, n, s)
            inf.append(f"{bruch(z, n)} = {z2}/{s} (mit {k})")
        else:
            inf.append(f"bei {bruch(z, n)} klappt es nie, denn {n} = {zerlegung(n)}")
    assert [b for _, b in paare] == ["10", "100", "1000", "geht nicht"]
    t.append(zuordnen("Auf welche Stufenzahl kannst du den Bruch erweitern? Ordne jedem Bruch die kleinste passende Stufenzahl zu.",
                      paare, C, tipp="Probiere zuerst 10, dann 100, dann 1000.",
                      info="; ".join(inf) + "."))
    # C9 frei: 1/3 auf 100?
    assert 100 % 3 != 0 and 3 * 33 == 99 and Fraction(33, 100) < Fraction(1, 3)
    t.append(frei("Tim sagt: „Ich erweitere 1/3 auf den Nenner 100. Das ergibt 33/100.“ Hat Tim recht? Begründe.",
                  "Nein, Tim hat nicht recht. Beim Erweitern braucht man eine Erweiterungszahl: 100 : 3 müsste glatt aufgehen. "
                  "Das geht aber nicht, denn 3 · 33 = 99 und 3 · 34 = 102. 33/100 ist nur ungefähr 1/3, ein kleines bisschen weniger. "
                  "1/3 kann man auf keine Stufenzahl erweitern.",
                  ["Antwort: Nein, Tim hat nicht recht.",
                   "Begründung: 100 : 3 geht nicht glatt auf (3 · 33 = 99), darum gibt es keine Erweiterungszahl."],
                  2, C))
    return t


def block_d():
    t = []
    # D1 gemischte Zahl erweitern
    g, z, n, k = 2, 1, 5, 3
    _, z2, n2 = erw_gem(g, z, n, k)
    t.append(luecke(f"Erweitere die gemischte Zahl {GT(g, z, n)} mit {k}. Tippe Ganze, Zähler und Nenner in die Felder.",
                    f"{GT(g, z, n)} = {L(g, z2, n2)}", D, wortbank=False, lesen=T_GEM,
                    tipp="Was passiert mit den Ganzen beim Erweitern?",
                    info=f"Die Ganzen bleiben: {g}. Nur der Bruchteil wird erweitert: {z} · {k} = {z2} und {n} · {k} = {n2}. "
                         f"Also ist {GT(g, z, n)} = {GT(g, z2, n2)}."))
    # D2 zwei gemischte Zahlen
    teile, inf = [], []
    for g, z, n, k in [(1, 3, 4, 6), (4, 2, 7, 2)]:
        _, z2, n2 = erw_gem(g, z, n, k)
        teile.append(f"{GT(g, z, n)} mit {k}: {GT(g, z, n)} = {L(g, z2, n2)}")
        inf.append(f"{g} bleibt, {bruch(z, n)} = {bruch(z2, n2)}, also {GT(g, z2, n2)}")
    t.append(luecke("Erweitere die gemischten Zahlen mit der angegebenen Zahl.", abc(teile), D, wortbank=False, lesen=T_GEM,
                    info="Die Ganzen bleiben, nur der Bruchteil wird erweitert. " + abc_info(inf)))
    # D3 mc: Ben
    g, z, n, k = 2, 3, 5, 4
    _, z2, n2 = erw_gem(g, z, n, k)
    richtig = GT(g, z2, n2)
    falsch = [GT(g * k, z2, n2), GT(g, z, n2), GT(g, z + k, n + k)]
    mc_falsch_pruefen(g + Fraction(z, n), falsch)
    t.append(mc(f"Ben soll {GT(g, z, n)} mit {k} erweitern. Welches Ergebnis ist richtig?", richtig, falsch, D, lesen=T_GEM,
                info=f"Die Ganzen bleiben {g}. Nur der Bruchteil wird erweitert: {bruch(z, n)} = {bruch(z2, n2)}. Also {GT(g, z, n)} = {richtig}. "
                     f"Bei {falsch[0]} wurden die Ganzen mit malgenommen. Bei {falsch[1]} nur der Nenner. Bei {falsch[2]} wurde plus gerechnet."))
    # D4 frei: Paul nimmt die Ganzen mal
    g, z, n, k = 3, 2, 9, 2
    _, z2, n2 = erw_gem(g, z, n, k)
    paul = GT(g * k, z2, n2)
    t.append(frei(f"Paul erweitert {GT(g, z, n)} mit {k}. Er schreibt: {paul}. Erkläre den Fehler. Schreibe das richtige Ergebnis auf.",
                  f"Paul hat auch die Ganzen mal {k} genommen. Das ist falsch. Beim Erweitern einer gemischten Zahl bleiben die Ganzen gleich. "
                  f"Nur der Bruchteil wird erweitert: {bruch(z, n)} = {bruch(z2, n2)}. Richtig ist {GT(g, z2, n2)}.",
                  [f"Fehler: Die Ganzen wurden mit {k} malgenommen. Sie müssen gleich bleiben.",
                   f"Richtiges Ergebnis: {GT(g, z2, n2)}."],
                  2, D, lesen=T_GEM))
    # D5 tf wahr
    _, z2, n2 = erw_gem(1, 1, 2, 3)
    t.append(tf(f"Erweitert man 1 1/2 mit 3, erhält man 1 {z2}/{n2}.", True, D, lesen=T_GEM,
                info=f"Die 1 bleibt stehen. 1/2 mit 3 erweitert ist {bruch(z2, n2)}. Also 1 1/2 = 1 {z2}/{n2}."))
    # D6 mc: Sara nimmt nur den Nenner mal
    z, n, k = 5, 8, 3
    z2, n2 = erw(z, n, k)
    t.append(mc(f"Sara soll {bruch(z, n)} mit {k} erweitern. Sie schreibt {bruch(z, n2)}. Was hat sie falsch gemacht?",
                f"Sie hat den Zähler nicht mal {k} genommen.",
                [f"Sie hätte durch {k} teilen müssen.", f"Sie hätte {k} zum Nenner addieren müssen.", "Sie hat alles richtig gemacht."],
                D, lesen=T_FEHLER,
                info=f"Beim Erweitern nimmst du Zähler und Nenner mal {k}: {z} · {k} = {z2} und {n} · {k} = {n2}. "
                     f"Richtig ist {bruch(z2, n2)}. {bruch(z, n2)} ist viel kleiner als {bruch(z, n)}."))
    assert Fraction(z, n2) < Fraction(z, n)
    # D7 tf falsch: plus statt mal
    z, n, k = 4, 7, 2
    z2, n2 = erw(z, n, k)
    assert Fraction(z + k, n + k) != Fraction(z, n)
    t.append(tf(f"Finn erweitert {bruch(z, n)} mit {k} und schreibt {bruch(z + k, n + k)}. Das ist richtig.", False, D, lesen=T_FEHLER,
                info=f"Finn hat {k} addiert. Erweitern heißt aber malnehmen: {z} · {k} = {z2} und {n} · {k} = {n2}. Richtig ist {bruch(z2, n2)}."))
    # D8 gemischte Zahlen auf einen bestimmten Nenner
    nn = 30
    teile, inf = [], []
    for g, z, n in [(1, 2, 5), (2, 5, 6)]:
        z2, k = auf_nenner(z, n, nn)
        teile.append(f"{GT(g, z, n)} = {L(g)} {L(z2)}/{nn}")
        inf.append(f"{nn} : {n} = {k}, {z} · {k} = {z2}, also {GT(g, z2, nn)}")
    t.append(luecke(f"Erweitere auf den Nenner {nn}. Die Ganzen bleiben stehen.", abc(teile), D, wortbank=False, lesen=T_GEM,
                    info=abc_info(inf)))
    # D9 mc: gleich große gemischte Zahlen (mehrere richtig)
    v = 3 + Fraction(2, 5)
    richtig = [GT(3, *erw(2, 5, 2)), GT(3, *erw(2, 5, 4))]
    falsch = [GT(6, 4, 10), GT(3, 4, 5), GT(3, 2, 10)]
    assert all(wert(r) == v for r in richtig)
    mc_falsch_pruefen(v, falsch)
    t.append(mc("Welche Zahlen sind genauso groß wie 3 2/5? Kreuze alle richtigen an.", richtig, falsch, D, lesen=T_GEM,
                info=f"{richtig[0]}: 2/5 mit 2 erweitert, die 3 bleibt. {richtig[1]}: 2/5 mit 4 erweitert, die 3 bleibt. "
                     f"Bei {falsch[0]} wurden die Ganzen mit malgenommen. Bei {falsch[1]} wurde nur der Zähler mal 2 genommen, bei {falsch[2]} nur der Nenner."))
    # D10 mc: Emma nimmt eine falsche Erweiterungszahl
    z, n, nn = 2, 9, 36
    z2, k = auf_nenner(z, n, nn)
    emma_k = nn - n
    falsch_bruch = "27/36"
    assert wert(falsch_bruch) != Fraction(z, n)
    t.append(mc(f"Emma soll {bruch(z, n)} auf den Nenner {nn} erweitern. Sie rechnet {nn} − {n} = {emma_k} "
                f"und {z} · {emma_k} = {z * emma_k}. Dann schreibt sie {z * emma_k}/{nn}. Was stimmt?",
                f"Falsch. Die Erweiterungszahl ist {nn} : {n} = {k}. Richtig ist {bruch(z2, nn)}.",
                ["Richtig. Emma hat alles richtig gemacht.",
                 f"Falsch. Richtig ist {falsch_bruch}, weil {nn} − {n} = {emma_k} ist.",
                 f"Man kann {bruch(z, n)} gar nicht auf den Nenner {nn} erweitern."],
                D, lesen=T_FEHLER,
                info=f"Die Erweiterungszahl bekommst du mit geteilt, nicht mit minus: {nn} : {n} = {k}. "
                     f"Dann {z} · {k} = {z2}. Also {bruch(z, n)} = {bruch(z2, nn)}."))
    return t


def block_e():
    t = []
    # E1 mit 6 erweitern
    k = 6
    teile, inf = [], []
    for z, n in [(2, 5), (1, 7), (5, 11)]:
        z2, n2 = erw(z, n, k)
        teile.append(f"{bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{z} · {k} = {z2}, {n} · {k} = {n2}")
    t.append(luecke(f"Erweitere mit {k}.", abc(teile), E, wortbank=False, lesen=T_ERW, info=abc_info(inf)))
    # E2 fehlende Zahlen
    z2a, ka = auf_nenner(5, 7, 28)
    kb = ezahl(9, 27)
    nb = erw(9, 4, kb)[1]
    z2c, kc = auf_nenner(8, 3, 15)
    t.append(luecke("Ergänze die fehlende Zahl.",
                    abc([f"5/7 = {L(z2a)}/28", f"9/4 = 27/{L(nb)}", f"8/3 = {L(z2c)}/15"]), E, wortbank=False, lesen=T_FEHLT,
                    tipp="Suche zuerst die Erweiterungszahl.",
                    info=abc_info([f"28 : 7 = {ka}, 5 · {ka} = {z2a}", f"27 : 9 = {kb}, 4 · {kb} = {nb}",
                                   f"15 : 3 = {kc}, 8 · {kc} = {z2c}"])))
    # E3 auf 1000
    teile, inf = [], []
    for z, n in [(3, 5), (9, 40)]:
        z2, k = auf_nenner(z, n, 1000)
        teile.append(f"{bruch(z, n)} = {L(z2)}/1000")
        inf.append(f"1000 : {n} = {k}, {z} · {k} = {z2}")
    t.append(luecke("Erweitere auf den Nenner 1000.", abc(teile), E, wortbank=False, lesen=T_NENNER, info=abc_info(inf)))
    # E4 auf Nenner mit Erweiterungszahl
    teile, inf = [], []
    for z, n, nn in [(7, 9, 36), (3, 10, 60)]:
        z2, k = auf_nenner(z, n, nn)
        teile.append(f"{bruch(z, n)} = {L(z2)}/{nn}, Erweiterungszahl {L(k)}")
        inf.append(f"{nn} : {n} = {k}, {z} · {k} = {z2}")
    t.append(luecke("Erweitere auf den angegebenen Nenner. Gib auch die Erweiterungszahl an.", abc(teile), E, wortbank=False,
                    lesen=T_NENNER, info=abc_info(inf)))
    # E5 mc gleichwertig zu 7/8 (mehrere richtig)
    richtig = [bruch(*erw(7, 8, k)) for k in (2, 3, 4)]
    falsch = ["9/10", "7/16", "21/32"]
    mc_falsch_pruefen(Fraction(7, 8), falsch)
    t.append(mc("Welche Brüche sind gleichwertig zu 7/8? Kreuze alle richtigen an.", richtig, falsch, E, lesen=T_ERW,
                info=f"7/8 mit 2 erweitert ist {richtig[0]}, mit 3 ist es {richtig[1]}, mit 4 ist es {richtig[2]}. "
                     "9/10 entsteht durch plus 2. Bei 7/16 wurde nur der Nenner verdoppelt. Bei 21/32 passen Zähler (mal 3) und Nenner (mal 4) nicht zusammen."))
    # E6 gemischte Zahl
    g, z, n, k = 5, 3, 8, 3
    _, z2, n2 = erw_gem(g, z, n, k)
    t.append(luecke(f"Erweitere {GT(g, z, n)} mit {k}.", f"{GT(g, z, n)} = {L(g, z2, n2)}", E, wortbank=False, lesen=T_GEM,
                    info=f"Die {g} Ganzen bleiben. {bruch(z, n)} mit {k} erweitert ist {bruch(z2, n2)}. Also {GT(g, z, n)} = {GT(g, z2, n2)}."))
    # E7 tf wahr
    z2, k = auf_nenner(3, 50, 1000)
    assert stufenzahl(3, 50) == 100
    t.append(tf("Man kann 3/50 auf den Nenner 1000 erweitern.", True, E, lesen=T_NENNER,
                info=f"1000 : 50 = {k}. Also ist 3/50 = {z2}/1000. Auf den Nenner 100 geht es übrigens auch: 3/50 = {auf_nenner(3, 50, 100)[0]}/100."))
    # E8 Erweiterungszahl
    z2, n2 = erw(4, 9, 9)
    t.append(kurz_zahl(f"Ein Bruch wurde erweitert: 4/9 = {bruch(z2, n2)}. Mit welcher Zahl wurde erweitert?", 9, E, lesen=T_FEHLT,
                       wort=WORT_MIT,
                       info=f"{n2} : 9 = 9 und {z2} : 4 = 9. Es wurde mit 9 erweitert."))
    # E9 frei: Warum bleibt der Wert gleich?
    t.append(frei("Erkläre, warum sich der Wert eines Bruchs beim Erweitern nicht ändert. Nutze ein Beispiel.",
                  f"Beim Erweitern wird jedes Stück in gleich viele kleinere Stücke geteilt. Beispiel: 1/2 mit 3 erweitern. "
                  f"Jede Hälfte wird in 3 Stücke geteilt. Dann gibt es {erw(1, 2, 3)[1]} Stücke, und {erw(1, 2, 3)[0]} davon sind gefärbt: "
                  f"{bruch(*erw(1, 2, 3))}. Die Stücke sind kleiner, aber es sind mehr. Die gefärbte Fläche bleibt gleich groß.",
                  ["Die Stücke werden kleiner, dafür sind es mehr. Die Fläche (der Anteil) bleibt gleich.",
                   "Ein richtiges Beispiel: Zähler und Nenner mit derselben Zahl malgenommen."],
                  2, E, lesen=T_ERW))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    auf = aufgaben()
    for blk in (A, B, C, D, E):
        n = sum(1 for x in auf if x["abschnitt"] == blk)
        assert 8 <= n <= 12, (blk, n)
    assert 40 <= len(auf) <= 48, len(auf)
    assert 2 <= sum(1 for x in auf if x["typ"] == "frei") <= 4
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), auf, hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: T_ERW, B: T_FEHLT, C: T_NENNER, D: [T_GEM, T_FEHLER], E: [T_ERW, T_FEHLT, T_NENNER, T_GEM]})
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
