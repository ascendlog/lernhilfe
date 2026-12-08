"""Mathe Teil 3b: Brüche kürzen (Mathearbeit 15.12.2026). Kürzen mit gemeinsamer Zahl, Kürzungszahl und fehlende Zahlen finden,
Teilbarkeitsregeln (2, 3, 4, 5, 9, 10), vollständig kürzen (auch schrittweise), größte Kürzungszahl (ggT), gemischte Zahlen kürzen,
Anteile in Rastern gekürzt angeben, typische Fehler. Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden.
Keine Aufgabe aus dem alten Minitest (build_mathe_brueche.py) übernommen: dessen Brüche stehen in ALT_MINITEST und werden abgewiesen."""
from mathe_lib import *                                  # noqa: F401,F403
from mathe_lib import _bruch_svg, _bogen, _label, _svg   # für die eigene Zeichnung svg_kette

ID = "mathe-3b-kuerzen"
TITEL = "Mathe Teil 3b: Brüche kürzen"
BESCHREIBUNG = ("Brüche kürzen: mit einer gemeinsamen Zahl, mit Hilfe der Teilbarkeitsregeln, vollständig und in einem Schritt "
                "mit der größten Kürzungszahl. Dazu gemischte Zahlen kürzen, Anteile gekürzt angeben und typische Fehler finden.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder: "
           "Ganze, Zähler, Nenner. Alle Aufgaben und Namen sind selbst ausgedacht. "
           "Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_KUE = "Kürzen: Zähler und Nenner durch dieselbe Zahl"
T_TEIL = "Teilbarkeitsregeln helfen beim Kürzen"
T_VOLL = "Vollständig kürzen"
T_GGT = "Die größte Kürzungszahl finden"
T_FEHLER = "Typische Fehler beim Kürzen"

A = "A – Kürzen verstehen"
B = "B – Teilbarkeitsregeln"
C = "C – Vollständig kürzen und größte Kürzungszahl"
D = "D – Raster, gemischte Zahlen und Fehler"
E = "E – Klassenarbeits-Mix"


# ---------------------------------------------------------------- Helfer

# Brüche, die im alten Minitest vom 19.11.2026 gekürzt wurden oder als Antwort vorkamen: kommen hier nicht noch einmal vor.
ALT_MINITEST = {(12, 18), (15, 20), (8, 12), (18, 30), (20, 32), (35, 45), (21, 28), (18, 24), (36, 48), (35, 56), (18, 27),
                (48, 72), (9, 12), (10, 15), (14, 21), (6, 9), (4, 6), (24, 36), (30, 50)}


def kue(z, n, k):
    """z/n durch k kürzen (Prüfung über gekuerzt); Brüche aus dem alten Minitest sind nicht erlaubt."""
    assert (z, n) not in ALT_MINITEST, f"{z}/{n} stand schon im Minitest"
    return gekuerzt(z, n, k)


def voll(z, n):
    """Vollständig kürzen -> (Zähler, Nenner, größte Kürzungszahl). Der Bruch muss kürzbar sein."""
    assert (z, n) not in ALT_MINITEST, f"{z}/{n} stand schon im Minitest"
    g = ggt(z, n)
    assert g >= 2, (z, n)
    z2, n2 = z // g, n // g
    assert ist_voll(z2, n2) and Fraction(z2, n2) == Fraction(z, n)
    return z2, n2, g


def kuerzungszahl(alt, neu):
    """Kürzungszahl alt : neu (muss glatt aufgehen und mindestens 2 sein)."""
    assert alt % neu == 0 and alt // neu >= 2, (alt, neu)
    return alt // neu


def quersumme(x):
    return sum(int(c) for c in str(x))


def regel(x, d):
    """Teilbarkeit nach der Regel aus dem Lernblatt; wird gegen x % d geprüft."""
    s = str(x)
    r = {2: s[-1] in "02468", 3: quersumme(x) % 3 == 0, 4: int(s[-2:]) % 4 == 0,
         5: s[-1] in "05", 9: quersumme(x) % 9 == 0, 10: s[-1] == "0"}[d]
    assert r == (x % d == 0), (x, d)
    return r


def teiler(x):
    return [d for d in range(1, x + 1) if x % d == 0]


def kette(z, n, ks):
    """Schrittweise kürzen: Liste der Brüche [(z, n), ...] nach jedem Schritt; am Ende vollständig gekürzt."""
    r = [(z, n)]
    for k in ks:
        r.append(kue(*r[-1], k) if len(r) == 1 else gekuerzt(*r[-1], k))
    assert ist_voll(*r[-1]) and Fraction(*r[-1]) == Fraction(z, n)
    return r


def gem_kuerzen(g, z, n):
    """Gemischte Zahl g z/n vollständig kürzen: Die Ganzen bleiben, nur der Bruchteil wird gekürzt -> (g, z2, n2, Kürzungszahl)."""
    z2, n2, k = voll(z, n)
    assert g + Fraction(z, n) == g + Fraction(z2, n2) and 0 < z2 < n2
    return g, z2, n2, k


WORT_DURCH = ["durch", ":"]   # kurz_zahl: auch „durch 8“, „: 8“, „:8“ gelten


def abc(teile):
    return "\n".join(f"{'abcd'[i]}) {x}" for i, x in enumerate(teile))


def abc_info(teile):
    return " ".join(f"{'abcd'[i]}) {x}." for i, x in enumerate(teile))


def svg_kette(brueche, ks):
    """Eigene Zeichnung: Brüche in einer Reihe mit „=“ dazwischen, oben je ein Bogen mit „: k“ (schrittweise kürzen)."""
    assert len(ks) == len(brueche) - 1
    for (z, n), k, (z2, n2) in zip(brueche, ks, brueche[1:]):
        assert z % k == 0 and n % k == 0 and (z // k, n // k) == (z2, n2)
    abst, x0, y = 160, 70, 128
    g = []
    for i, (z, n) in enumerate(brueche):
        x = x0 + i * abst
        g.append(_bruch_svg(x, y, z, n, size=32))
        if i:
            g.append(_label(x - abst / 2, y + 12, "=", size=36, weight="bold"))
            g.append(_bogen(x - abst + 34, y - 46, x - 34, y - 46, 34))
            g.append(_label(x - abst / 2, y - 80, f": {ks[i - 1]}", size=24, weight="bold", fill=ORANGE))
    return _svg(x0 * 2 + abst * (len(brueche) - 1), 180, "".join(g))


# ---------------------------------------------------------------- Lernblatt

def lernblatt():
    a = kue(10, 16, 2)
    f_k = kuerzungszahl(20, 5)
    f_n = gekuerzt(20, 28, f_k)[1]
    # Teilbarkeit
    for x, d in [(58, 2), (51, 3), (132, 4), (45, 5), (378, 9), (90, 10), (45, 9), (72, 9)]:
        assert regel(x, d)
    t_z, t_n = kue(45, 72, 9)
    assert ggt(45, 72) == 9 and kue(40, 70, 10) == (4, 7)
    # Vollständig kürzen
    v = kette(40, 56, [2, 2, 2])
    assert ggt(40, 56) == 8
    g6 = gem_kuerzen(2, 6, 8)
    # größte Kürzungszahl
    tl = teiler(24)
    gg = ggt(24, 60)
    assert max(d for d in tl if 60 % d == 0) == gg and 60 % 24 != 0
    s1 = kue(24, 60, 2)
    s2 = gekuerzt(*s1, 6)
    assert s2 == (24 // gg, 60 // gg) and 2 * 6 == gg
    # Typische Fehler
    f1 = kue(14, 35, 7)
    f2 = kue(10, 14, 2)
    assert Fraction(10 - 2, 14 - 2) != Fraction(10, 14)
    f3 = kue(24, 40, 2)
    f3b = gekuerzt(*f3, 4)
    assert ist_voll(*f3b) and not ist_voll(*f3)
    f4 = kue(12, 42, 6)
    assert Fraction(1, 4) != Fraction(12, 42) and ist_voll(*f4)
    f5 = gem_kuerzen(6, 4, 10)
    assert ist_voll(15, 22) and 22 % 5 != 0

    return [
        lb(T_KUE,
           "**Kürzen** ist das Gegenteil von **Erweitern**. Du teilst **Zähler und Nenner durch dieselbe Zahl**. "
           "Diese Zahl heißt **Kürzungszahl**.\n\n"
           "Die Kürzungszahl muss in beide Zahlen genau hineinpassen. Sie ist ein **gemeinsamer Teiler** von Zähler und Nenner.\n\n"
           f"Beispiel: Kürze 10/16 durch 2. Rechne 10 : 2 = {a[0]} und 16 : 2 = {a[1]}. Also ist 10/16 = {bruch(*a)}.\n\n"
           f"Was passiert dabei? Immer 2 kleine Stücke werden zu einem großen Stück. Aus 16 Stücken werden {a[1]}. "
           f"Aus 10 gefärbten Stücken werden {a[0]}. Die gefärbte Fläche bleibt gleich groß. Der **Wert** des Bruchs ändert sich nicht.\n\n"
           f"Fehlt eine Zahl, suchst du zuerst die Kürzungszahl. Beispiel: 20/28 = 5/?. Von 20 zu 5 rechnet man : {f_k}. "
           f"Also rechnest du 28 : {f_k} = {f_n}. Ergebnis: 20/28 = 5/{f_n}.\n\n"
           "Probe: Erweitere das Ergebnis mit der Kürzungszahl. Dann kommst du wieder beim Anfangsbruch an.",
           merke="Kürzen heißt: Zähler und Nenner durch dieselbe Zahl teilen, dann bleibt der Wert gleich.",
           bild=svg_streifen([(10, 16), a]),
           bildAlt=f"Zwei gleich lange Streifen: oben 10/16, unten {bruch(*a)}. Bei beiden ist gleich viel gefärbt. Unten sind die Stücke doppelt so groß."),
        lb(T_TEIL,
           "Zum Kürzen brauchst du einen gemeinsamen Teiler. Die **Teilbarkeitsregeln** helfen dir beim Suchen. "
           f"Die **Quersumme** ist die Summe aller Ziffern einer Zahl. Die Quersumme von 51 ist 5 + 1 = {quersumme(51)}.\n\n"
           "Eine Zahl ist teilbar …\n\n"
           "- durch 2, wenn die letzte Ziffer 0, 2, 4, 6 oder 8 ist (58).\n"
           f"- durch 3, wenn die Quersumme durch 3 teilbar ist (51).\n"
           "- durch 4, wenn die Zahl aus den letzten beiden Ziffern durch 4 teilbar ist (132, denn 32 ist durch 4 teilbar).\n"
           "- durch 5, wenn die letzte Ziffer 0 oder 5 ist (45).\n"
           f"- durch 9, wenn die Quersumme durch 9 teilbar ist (378, denn 3 + 7 + 8 = {quersumme(378)}).\n"
           "- durch 10, wenn die letzte Ziffer 0 ist (90).\n\n"
           "Wichtig: **Zähler und Nenner** müssen beide teilbar sein. Prüfe also beide Zahlen mit derselben Regel.\n\n"
           f"Beispiel: 45/72. Die Quersumme von 45 ist {quersumme(45)}. Die Quersumme von 72 ist auch {quersumme(72)}. "
           f"Beide Zahlen sind durch 9 teilbar. 45 : 9 = {t_z} und 72 : 9 = {t_n}. Also ist 45/72 = {bruch(t_z, t_n)}.\n\n"
           "Enden beide Zahlen auf 0, kürzt du durch 10. Du streichst bei beiden eine Null: 40/70 = 4/7.",
           merke="Eine Kürzungszahl muss Zähler und Nenner teilen, darum prüfst du immer beide Zahlen.",
           bild=svg_rechenweg(45, 72, ":", 9),
           bildAlt=f"45/72 wird durch 9 gekürzt: Zähler und Nenner geteilt durch 9. Ergebnis {bruch(t_z, t_n)}."),
        lb(T_VOLL,
           "Ein Bruch ist **vollständig gekürzt** (so weit wie möglich gekürzt), wenn Zähler und Nenner keinen gemeinsamen Teiler mehr haben. "
           "Nur die 1 teilt dann noch beide. Beispiele: 3/4, 5/9 und 7/12.\n\n"
           "Oft musst du mehrmals kürzen. Das ist erlaubt. So gehst du vor:\n\n"
           "- Suche einen gemeinsamen Teiler. Die Teilbarkeitsregeln helfen.\n"
           "- Kürze durch diese Zahl.\n"
           "- Frage dich: Geht noch etwas?\n"
           "- Wenn ja, kürze weiter. Wenn nein, bist du fertig.\n\n"
           f"Beispiel: 40/56. Durch 2 ergibt {bruch(*v[1])}. Noch einmal durch 2 ergibt {bruch(*v[2])}. "
           f"Noch einmal durch 2 ergibt {bruch(*v[3])}. {v[3][0]} und {v[3][1]} haben keinen gemeinsamen Teiler mehr. "
           f"Also ist 40/56 = {bruch(*v[3])}.\n\n"
           "Bei einer **gemischten Zahl** bleiben die Ganzen stehen. Nur der Bruchteil wird gekürzt. "
           f"2 6/8 liest man „zwei sechs Achtel“ und meint 2 + 6/8. Es gilt 6/8 = {g6[1]}/{g6[2]}, also ist 2 6/8 = {GT(*g6[:3])}.",
           merke="Kürze so lange, bis nur noch die 1 Zähler und Nenner teilt.",
           bild=svg_kette(v, [2, 2, 2]),
           bildAlt=f"40/56 wird dreimal durch 2 gekürzt: 40/56 = {bruch(*v[1])} = {bruch(*v[2])} = {bruch(*v[3])}."),
        lb(T_GGT,
           "Du kannst auch **in einem Schritt** vollständig kürzen. Dazu brauchst du die **größte Kürzungszahl**. "
           "Das ist der **größte gemeinsame Teiler** von Zähler und Nenner, kurz **ggT**.\n\n"
           "So findest du ihn: Schreibe alle Teiler der kleineren Zahl auf. "
           "Prüfe dann von groß nach klein: Welcher Teiler passt auch in die größere Zahl?\n\n"
           f"Beispiel: 24/60. Die Teiler von 24 sind {', '.join(map(str, tl[:-1]))} und {tl[-1]}. Die 24 passt nicht in 60. "
           f"Die {gg} passt in 60, denn 60 : {gg} = {60 // gg}. Also ist {gg} die größte Kürzungszahl. "
           f"24 : {gg} = {24 // gg} und 60 : {gg} = {60 // gg}. Ergebnis: 24/60 = {bruch(24 // gg, 60 // gg)}.\n\n"
           f"Schrittweise geht es auch: 24/60 durch 2 ergibt {bruch(*s1)}. Dann durch 6 ergibt {bruch(*s2)}. "
           f"Wenn du bis zum Ende kürzt, ergeben die Kürzungszahlen malgenommen die größte Kürzungszahl: 2 · 6 = {2 * 6}.\n\n"
           "Kürzt du mit der größten Kürzungszahl, bist du sofort fertig. Kürzt du mit einer kleineren Zahl, musst du weiterkürzen.",
           merke="Mit der größten Kürzungszahl (dem ggT) kürzt du in einem Schritt vollständig.",
           bild=svg_rechenweg(24, 60, ":", gg),
           bildAlt=f"24/60 wird durch {gg} gekürzt: Zähler und Nenner geteilt durch {gg}. Ergebnis {bruch(24 // gg, 60 // gg)}."),
        lb(T_FEHLER,
           "Diese Fehler passieren beim Kürzen oft. Wenn du sie kennst, kannst du sie vermeiden.\n\n"
           f"- Nur eine Zahl teilen. Falsch: 14/35 = 2/35. Richtig: 14/35 = {bruch(*f1)}, beide durch 7.\n"
           f"- Minus statt geteilt. Falsch: 10/14 = 8/12, weil bei beiden 2 abgezogen wurde. Richtig: 10/14 = {bruch(*f2)}.\n"
           f"- Zu früh aufhören. 24/40 durch 2 ergibt {bruch(*f3)}. Das geht noch weiter: {bruch(*f3)} = {bruch(*f3b)}.\n"
           f"- Ziffern wegstreichen. Bei 12/42 darf man nicht die 2 streichen. 1/4 ist falsch. Richtig: 12/42 = {bruch(*f4)}, beide durch 6.\n"
           f"- Die Ganzen mitkürzen. Falsch: 6 4/10 = 3 2/5. Richtig: 6 4/10 = {GT(*f5[:3])}.\n"
           "- Durch eine Zahl kürzen, die nicht in beide passt. 15/22 kann man nicht durch 5 kürzen, denn 22 : 5 geht nicht auf. "
           "15/22 ist schon vollständig gekürzt.\n\n"
           "Mache zum Schluss die Probe: Erweitere dein Ergebnis mit der Kürzungszahl. Dann musst du beim Anfangsbruch ankommen.",
           merke="Teile immer Zähler und Nenner durch dieselbe Zahl und lass die Ganzen stehen."),
    ]


# ---------------------------------------------------------------- Aufgaben

def block_a():
    t = []
    # A1 Fachwörter (Wortbank)
    t.append(luecke("Ergänze die Fachwörter. Ziehe die Wörter in die Lücken.",
                    "Beim {{Kürzen}} teilst du Zähler und Nenner durch dieselbe Zahl.\n"
                    "Diese Zahl heißt {{Kürzungszahl}}.\n"
                    "Sie muss ein gemeinsamer {{Teiler}} von Zähler und Nenner sein.\n"
                    "Geht es nicht mehr weiter, ist der Bruch {{vollständig}} gekürzt.\n"
                    "Der Wert des Bruchs {{bleibt gleich}}.",
                    A, extra=["Erweitern", "Vielfaches", "wird kleiner"],
                    info="Kürzen heißt: Zähler und Nenner durch dieselbe Zahl teilen. Diese Zahl ist die Kürzungszahl. "
                         "Sie muss in beide Zahlen passen, also ein gemeinsamer Teiler sein. Geht nichts mehr, ist der Bruch vollständig gekürzt. "
                         "Der Wert bleibt immer gleich."))
    # A2 mc: durch 7 kürzen
    z, n, k = 21, 35, 7
    z2, n2 = kue(z, n, k)
    falsch = [bruch(z2, n), bruch(z, n2), bruch(z - k, n - k)]
    mc_falsch_pruefen(Fraction(z, n), falsch)
    t.append(mc(f"Du kürzt {bruch(z, n)} durch {k}. Welcher Bruch entsteht?", bruch(z2, n2), falsch, A,
                info=f"Zähler und Nenner durch {k}: {z} : {k} = {z2} und {n} : {k} = {n2}. "
                     f"Bei {falsch[0]} und {falsch[1]} wurde nur eine Zahl geteilt. {falsch[2]} entsteht, wenn man minus {k} rechnet."))
    # A3 drei Brüche kürzen
    teile, inf = [], []
    for z, n, k in [(14, 16, 2), (25, 40, 5), (27, 33, 3)]:
        z2, n2 = kue(z, n, k)
        teile.append(f"{bruch(z, n)} durch {k}: {bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{z} : {k} = {z2} und {n} : {k} = {n2}")
    t.append(luecke("Kürze durch die angegebene Zahl.", abc(teile), A, wortbank=False,
                    info="Zähler und Nenner durch dieselbe Zahl teilen. " + abc_info(inf)))
    # A4 Kürzungszahl angeben
    z, n = 32, 40
    z2, n2, k = voll(z, n)
    assert kuerzungszahl(n, n2) == k
    t.append(kurz_zahl(f"Durch welche Zahl wurde gekürzt? {bruch(z, n)} = {bruch(z2, n2)}", k, A, wort=WORT_DURCH,
                       tipp="Vergleiche die beiden Nenner. Wie oft passt der neue Nenner in den alten?",
                       info=f"{n} : {n2} = {k} und {z} : {z2} = {k}. Es wurde durch {k} gekürzt."))
    # A5 tf wahr
    z2, n2 = kue(6, 8, 2)
    t.append(tf("Beim Kürzen werden die Stücke größer. Dafür sind es weniger Stücke.", True, A,
                info=f"Beispiel: 6/8 durch 2 gekürzt ist {bruch(z2, n2)}. Immer 2 Achtel werden zu einem Viertel. "
                     f"Statt 6 kleinen Stücken sind es {z2} große Stücke. Die gefärbte Fläche bleibt gleich groß."))
    # A6 tf falsch
    z2, n2 = kue(6, 10, 2)
    t.append(tf("Kürzt man 6/10 durch 2, wird der Bruch halb so groß.", False, A,
                info=f"6/10 durch 2 gekürzt ist {bruch(z2, n2)}. Die Stücke sind doppelt so groß, dafür sind es halb so viele. "
                     f"Der Wert bleibt gleich: 6/10 = {bruch(z2, n2)}."))
    # A7 Streifen ablesen
    z, n, k = 6, 15, 3
    z2, n2 = kue(z, n, k)
    t.append(luecke(f"Beide Streifen sind gleich lang. Oben siehst du {bruch(z, n)}. Der untere Streifen hat {n2} gleich große Teile. "
                    "Lies ab und ergänze.",
                    f"{bruch(z, n)} = {L(z2, n2)}\nKürzungszahl: {L(k)}", A, wortbank=False,
                    bild=svg_streifen([(z, n), (z2, n2, None)]),
                    bildAlt=f"Zwei gleich lange Streifen. Oben: {n} Teile, {z} davon gefärbt. Unten: {n2} Teile. "
                            "Wie viele davon gefärbt sind, siehst du im Bild.",
                    tipp="Zähle unten die gefärbten Teile.",
                    info=f"Unten sind {z2} von {n2} Teilen gefärbt: {bruch(z2, n2)}. Immer {k} kleine Teile oben sind ein großes Teil unten "
                         f"({n} : {n2} = {k}). Also wurde durch {k} gekürzt: {z} : {k} = {z2}."))
    # A8 fehlende Zahlen
    teile, inf = [], []
    for z, n, z2, n2, fehlt in [(15, 27, 5, 9, "z"), (18, 42, 3, 7, "n"), (30, 45, 2, 3, "z")]:
        assert Fraction(z, n) == Fraction(z2, n2)
        if fehlt == "z":
            k = kuerzungszahl(n, n2)
            teile.append(f"{bruch(z, n)} = {L(z2)}/{n2}")
            inf.append(f"{n} : {n2} = {k}, also {z} : {k} = {z2}")
        else:
            k = kuerzungszahl(z, z2)
            teile.append(f"{bruch(z, n)} = {z2}/{L(n2)}")
            inf.append(f"{z} : {z2} = {k}, also {n} : {k} = {n2}")
        assert kue(z, n, k) == (z2, n2)
    t.append(luecke("Welche Zahl fehlt? Ergänze.", abc(teile), A, wortbank=False,
                    tipp="Finde zuerst die Kürzungszahl. Schau dazu auf die zwei Zahlen, die schon dastehen.",
                    info="Erst die Kürzungszahl, dann die fehlende Zahl. " + abc_info(inf)))
    # A9 zuordnen: vollständig gekürzt
    links = [(4, 10), (6, 14), (10, 12), (8, 18), (15, 25)]
    paare, inf = [], []
    for z, n in links:
        z2, n2, k = voll(z, n)
        paare.append((bruch(z, n), bruch(z2, n2)))
        inf.append(f"{bruch(z, n)} = {bruch(z2, n2)} (durch {k})")
    assert len({wert(b) for _, b in paare}) == len(paare)
    extra = "4/5"
    assert all(wert(extra) != wert(a) for a, _ in paare)
    t.append(zuordnen("Ordne jedem Bruch den vollständig gekürzten Bruch zu.", paare, A, extra=[extra],
                      info="; ".join(inf) + f". {extra} passt zu keinem Bruch."))
    # A10 Pizza
    n, z, k = 8, 6, 2
    z2, n2 = kue(z, n, k)
    falsch = [bruch(z2, n), bruch(z, n2), "2/4"]
    mc_falsch_pruefen(Fraction(z, n), falsch)
    t.append(mc(f"Die Pizza hat {n} gleich große Stücke. Immer {k} Stücke werden zu einem großen Stück. "
                "Welcher Bruch beschreibt dann den gefärbten Teil?", bruch(z2, n2), falsch, A,
                bild=svg_kreise([(n, z)]),
                bildAlt=f"Eine runde Pizza in {n} gleich großen Stücken. Einige Stücke sind gefärbt. Wie viele, siehst du im Bild.",
                info=f"{z} von {n} Stücken sind gefärbt: {bruch(z, n)}. Immer {k} Stücke werden zu einem: {z} : {k} = {z2} und {n} : {k} = {n2}. "
                     f"Also sind es {bruch(z2, n2)}."))
    return t


def block_b():
    t = []
    # B1 zuordnen: Regel -> Teiler
    paare = [("Die letzte Ziffer ist gerade.", "durch 2"),
             ("Die Quersumme steht in der 3er-Reihe.", "durch 3"),
             ("Die Zahl aus den letzten zwei Ziffern ist durch 4 teilbar.", "durch 4"),
             ("Die letzte Ziffer ist 0 oder 5.", "durch 5"),
             ("Die Quersumme steht in der 9er-Reihe.", "durch 9"),
             ("Die letzte Ziffer ist 0.", "durch 10")]
    for x, d in [(74, 2), (114, 3), (316, 4), (85, 5), (567, 9), (230, 10)]:
        assert regel(x, d)
    t.append(zuordnen("Für welche Zahl ist das die Teilbarkeitsregel? Ordne zu. Eine Zahl bleibt übrig.", paare, B,
                      extra=["durch 6"],
                      tipp="Bei 2, 5 und 10 schaust du auf die letzte Ziffer. Bei 3 und 9 schaust du auf die Quersumme.",
                      info="Gerade letzte Ziffer: Regel für 2. Quersumme in der 3er-Reihe: Regel für 3. Zahl aus den letzten zwei Ziffern durch 4 teilbar: Regel für 4. "
                           "Letzte Ziffer 0 oder 5: Regel für 5. Quersumme in der 9er-Reihe: Regel für 9. Letzte Ziffer 0: Regel für 10. "
                           "Eine Zahl mit 0 am Ende ist zwar auch durch 2 und 5 teilbar. Die Regel nur mit der 0 ist aber die Regel für 10. "
                           "Für 6 steht hier keine Regel."))
    assert regel(230, 2) and regel(230, 5) and regel(567, 3)   # deshalb „die Regel für …“ statt „passt zu …“
    # B2 mc: durch 3 teilbar (mehrere richtig)
    zahlen = [84, 94, 111, 121, 156, 208]
    ja = [str(x) for x in zahlen if regel(x, 3)]
    nein = [str(x) for x in zahlen if not regel(x, 3)]
    assert ja == ["84", "111", "156"]
    t.append(mc("Welche Zahlen sind durch 3 teilbar? Nutze die Quersumme. Kreuze alle richtigen an.", ja, nein, B,
                info="Quersummen: " + ", ".join(f"{x}: {quersumme(x)}" for x in zahlen) +
                     ". Durch 3 teilbar sind die Zahlen, deren Quersumme in der 3er-Reihe steht: " + ", ".join(ja) + "."))
    # B3 mc: durch 4 teilbar (mehrere richtig)
    zahlen = [64, 74, 116, 130, 212, 318]
    ja = [str(x) for x in zahlen if regel(x, 4)]
    nein = [str(x) for x in zahlen if not regel(x, 4)]
    assert ja == ["64", "116", "212"]
    t.append(mc("Welche Zahlen sind durch 4 teilbar? Kreuze alle richtigen an.", ja, nein, B,
                tipp="Schau nur auf die letzten zwei Ziffern.",
                info="Letzte zwei Ziffern: " + ", ".join(f"{x}: {str(x)[-2:]}" for x in zahlen) + ". " +
                     ", ".join(f"{int(str(x)[-2:])} = 4 · {int(str(x)[-2:]) // 4}" for x in map(int, ja)) +
                     ". Also sind " + ", ".join(ja) + " durch 4 teilbar. Bei " +
                     ", ".join(str(int(str(x)[-2:])) for x in map(int, nein)) + " geht : 4 nicht glatt auf."))
    # B4 tf wahr
    assert regel(738, 9)
    t.append(tf("Die Zahl 738 ist durch 9 teilbar.", True, B,
                info=f"Quersumme: 7 + 3 + 8 = {quersumme(738)}. {quersumme(738)} steht in der 9er-Reihe. Also ist 738 durch 9 teilbar (738 : 9 = {738 // 9})."))
    # B5 tf falsch
    assert not regel(1234, 3)
    t.append(tf("Die Zahl 1234 ist durch 3 teilbar.", False, B,
                info=f"Quersumme: 1 + 2 + 3 + 4 = {quersumme(1234)}. {quersumme(1234)} steht nicht in der 3er-Reihe. Also ist 1234 nicht durch 3 teilbar."))
    # B6 Fachwort
    t.append(kurz("Wie heißt die Summe aller Ziffern einer Zahl?", ["Quersumme", "die Quersumme"], B,
                  info=f"Das ist die Quersumme. Beispiel: Die Quersumme von 246 ist 2 + 4 + 6 = {quersumme(246)}."))
    # B7 mc: Durch welche Zahlen kann man 27/45 kürzen? (mehrere richtig)
    z, n = 27, 45
    opts = [2, 3, 5, 9, 10]
    ja = [str(d) for d in opts if regel(z, d) and regel(n, d)]
    nein = [str(d) for d in opts if str(d) not in ja]
    assert ja == ["3", "9"]
    t.append(mc(f"Durch welche Zahlen kann man {bruch(z, n)} kürzen? Kreuze alle richtigen an.", ja, nein, B,
                tipp="Prüfe Zähler und Nenner mit derselben Regel.",
                info=f"Quersumme von {z}: {quersumme(z)}, von {n}: {quersumme(n)}. Beide sind durch 3 und durch 9 teilbar. "
                     f"Durch 2 und 10 geht es nicht, denn {z} und {n} sind ungerade. Durch 5 geht es nicht, denn {z} endet auf 7. "
                     f"Durch 9 gekürzt: {bruch(*kue(z, n, 9))}."))
    # B8 kürzen mit Regel
    teile, inf = [], []
    for z, n, k in [(35, 55, 5), (18, 81, 9), (28, 52, 4)]:
        assert regel(z, k) and regel(n, k)
        z2, n2 = kue(z, n, k)
        teile.append(f"{bruch(z, n)} durch {k}: {bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{z} : {k} = {z2} und {n} : {k} = {n2}")
    t.append(luecke("Kürze durch die angegebene Zahl. Prüfe vorher mit der Teilbarkeitsregel, ob es geht.", abc(teile), B, wortbank=False,
                    info="Die Regeln zeigen: Es geht bei allen. Bei 35 und 55 ist die letzte Ziffer 5. "
                         f"Bei 18 und 81 ist die Quersumme 9. Es gilt 28 = 4 · {28 // 4} und 52 = 4 · {52 // 4}. " + abc_info(inf)))
    # B9 tf falsch
    assert regel(35, 5) and not regel(49, 5)
    t.append(tf("Man kann 35/49 durch 5 kürzen.", False, B,
                info=f"35 ist durch 5 teilbar, 49 aber nicht (letzte Ziffer 9). Beide Zahlen müssen teilbar sein. "
                     f"Kürzen kann man 35/49 aber durch 7: {bruch(*kue(35, 49, 7))}."))
    return t


def block_c():
    t = []
    # C1 vollständig kürzen
    teile, inf = [], []
    for z, n in [(16, 20), (21, 49), (33, 55)]:
        z2, n2, k = voll(z, n)
        teile.append(f"{bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{bruch(z, n)} durch {k} = {bruch(z2, n2)}")
    t.append(luecke("Kürze vollständig.", abc(teile), C, wortbank=False, lesen=T_VOLL,
                    info="Teile durch den größten gemeinsamen Teiler. " + abc_info(inf)))
    # C2 vollständig kürzen, größere Zahlen
    teile, inf = [], []
    for z, n in [(42, 56), (50, 75), (63, 81)]:
        z2, n2, k = voll(z, n)
        teile.append(f"{bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{bruch(z, n)} durch {k} = {bruch(z2, n2)}")
    t.append(luecke("Kürze vollständig. Du darfst in mehreren Schritten kürzen.", abc(teile), C, wortbank=False, lesen=T_VOLL,
                    tipp="Nutze die Teilbarkeitsregeln. Frage dich nach jedem Schritt: Geht noch etwas?",
                    info=abc_info(inf) + " In Schritten geht es auch, zum Beispiel 42/56 erst durch 2, dann durch 7."))
    assert kette(42, 56, [2, 7])[-1] == (3, 4)
    # C3 größte Kürzungszahl
    z, n = 28, 42
    z2, n2, k = voll(z, n)
    tz = teiler(z)
    t.append(kurz_zahl(f"Wie heißt die größte Kürzungszahl von {bruch(z, n)}?", k, C, lesen=T_GGT, wort=WORT_DURCH,
                       tipp="Schreibe die Teiler von 28 auf. Welcher passt auch in 42?",
                       info=f"Teiler von {z}: {', '.join(map(str, tz))}. Der größte, der auch {n} teilt, ist {k}. "
                            f"{bruch(z, n)} durch {k} ergibt {bruch(z2, n2)}."))
    # C4 in einem Schritt + Kürzungszahl
    teile, inf = [], []
    for z, n in [(32, 48), (45, 75)]:
        z2, n2, k = voll(z, n)
        teile.append(f"{bruch(z, n)} = {L(z2, n2)}, Kürzungszahl {L(k)}")
        inf.append(f"Der ggT von {z} und {n} ist {k}. {z} : {k} = {z2}, {n} : {k} = {n2}")
    t.append(luecke("Kürze in einem Schritt vollständig. Gib die Kürzungszahl an, mit der das geht.", abc(teile), C, wortbank=False,
                    lesen=T_GGT, tipp="Gesucht ist die größte Kürzungszahl.", info=abc_info(inf)))
    # C5 mc: Welche sind vollständig gekürzt? (mehrere richtig)
    kand = ["8/15", "21/24", "9/20", "11/33", "13/27", "12/26"]
    ja = [b for b in kand if ist_voll(*map(int, b.split("/")))]
    nein = [b for b in kand if b not in ja]
    assert ja == ["8/15", "9/20", "13/27"]
    t.append(mc("Welche Brüche sind schon vollständig gekürzt? Kreuze alle richtigen an.", ja, nein, C, lesen=T_VOLL,
                info=f"{', '.join(ja)}: Zähler und Nenner haben nur den Teiler 1 gemeinsam. " +
                     " ".join(f"{b} kann man durch {ggt(*map(int, b.split('/')))} kürzen." for b in nein)))
    # C6 reihenfolge: Lösungsweg schrittweise
    z, n = 72, 90
    v = kette(z, n, [2, 9])
    assert ggt(z, n) == 18 and quersumme(v[1][0]) == 9 and quersumme(v[1][1]) == 9
    t.append(reihenfolge(f"Kürze {bruch(z, n)} vollständig. Bringe die Schritte in die richtige Reihenfolge.",
                         [f"{bruch(z, n)}: Beide Zahlen sind gerade. Durch 2 kürzen ergibt {bruch(*v[1])}.",
                          f"{bruch(*v[1])}: Beide Quersummen sind 9. Durch 9 kürzen ergibt {bruch(*v[2])}.",
                          f"{bruch(*v[2])}: {v[2][0]} und {v[2][1]} haben keinen gemeinsamen Teiler mehr.",
                          f"Ergebnis: {bruch(z, n)} = {bruch(*v[2])}. Die größte Kürzungszahl ist 2 · 9 = 18."], C, lesen=T_VOLL,
                         info=f"Du kürzt Schritt für Schritt: erst durch 2, dann durch 9. Dann prüfst du, ob noch etwas geht. "
                              f"In einem Schritt geht es mit der größten Kürzungszahl 18: {z} : 18 = {z // 18}, {n} : 18 = {n // 18}."))
    # C7 tf falsch: zu früh aufgehört
    z2, n2 = kue(20, 36, 2)
    assert not ist_voll(z2, n2)
    zv, nv, _ = voll(20, 36)
    t.append(tf(f"Mia kürzt 20/36 durch 2 und erhält {bruch(z2, n2)}. Damit ist der Bruch vollständig gekürzt.", False, C, lesen=T_VOLL,
                info=f"{z2} und {n2} kann man noch durch 2 teilen: {bruch(z2, n2)} = {bruch(zv, nv)}. "
                     f"Mit der größten Kürzungszahl {ggt(20, 36)} geht es in einem Schritt: 20/36 = {bruch(zv, nv)}."))
    # C8 tf wahr: größte Kürzungszahl
    z2, n2, k = voll(18, 45)
    assert k == 9
    t.append(tf("Die größte Kürzungszahl von 18/45 ist 9.", True, C, lesen=T_GGT,
                info=f"Teiler von 18: {', '.join(map(str, teiler(18)))}. Die 18 passt nicht in 45, die 9 schon (45 : 9 = 5). "
                     f"Also ist 9 die größte Kürzungszahl: 18/45 = {bruch(z2, n2)}."))
    # C9 schrittweise mit Lücken, dann die größte Kürzungszahl
    z, n = 60, 84
    v = kette(z, n, [2, 2, 3])
    gg = ggt(z, n)
    assert gg == 2 * 2 * 3
    t.append(luecke("Kürze Schritt für Schritt. Ergänze die fehlenden Zahlen. Gib dann die größte Kürzungszahl an.",
                    f"{bruch(*v[0])} = {L(v[1][0])}/{v[1][1]} (durch 2)\n"
                    f"{bruch(*v[1])} = {L(v[2][0])}/{v[2][1]} (durch 2)\n"
                    f"{bruch(*v[2])} = {L(*v[3])} (durch 3)\n"
                    f"Größte Kürzungszahl: {L(gg)}", C, wortbank=False, lesen=T_GGT,
                    tipp="Die Kürzungszahlen der Schritte kannst du malnehmen.",
                    info=f"{z} : 2 = {v[1][0]}, {v[1][0]} : 2 = {v[2][0]}, dann {bruch(*v[2])} durch 3 = {bruch(*v[3])}. "
                         f"Die größte Kürzungszahl ist 2 · 2 · 3 = {gg}. Probe: {z} : {gg} = {v[3][0]} und {n} : {gg} = {v[3][1]}."))
    return t


def block_d():
    t = []
    # D1 Raster: Anteil erst ungekürzt, dann vollständig gekürzt
    zeilen, spalten, k = 4, 6, 8
    ges = zeilen * spalten
    z2, n2, g = voll(k, ges)
    t.append(luecke("Welcher Anteil des Rechtecks ist gefärbt? Schreibe zuerst den Bruch mit allen Kästchen. Kürze ihn dann vollständig.",
                    f"{L(k, ges)} = {L(z2, n2)}", D, wortbank=False, lesen=T_VOLL,
                    bild=svg_raster(zeilen, spalten, k),
                    bildAlt="Ein Rechteck aus gleich großen Kästchen. Einige Kästchen sind blau gefärbt. "
                            "Wie viele Kästchen es sind und wie viele gefärbt sind, siehst du im Bild.",
                    tipp="Zähle alle Kästchen. Das ist der Nenner.",
                    info=f"Das Rechteck hat {zeilen} · {spalten} = {ges} Kästchen. {k} davon sind gefärbt: {bruch(k, ges)}. "
                         f"Durch {g} gekürzt: {bruch(z2, n2)}."))
    # D2 Raster: weißer Anteil
    zeilen, spalten, k = 4, 5, 12
    ges = zeilen * spalten
    weiss = ges - k
    z2, n2, g = voll(weiss, ges)
    t.append(luecke("Welcher Anteil des Rechtecks ist weiß? Gib den Bruch vollständig gekürzt an.",
                    f"{L(z2, n2)} des Rechtecks sind weiß.", D, wortbank=False, lesen=T_VOLL,
                    bild=svg_raster(zeilen, spalten, k),
                    bildAlt="Ein Rechteck aus gleich großen Kästchen. Einige sind blau gefärbt, die anderen sind weiß. "
                            "Wie viele es sind, siehst du im Bild.",
                    tipp="Zähle zuerst alle Kästchen, dann die weißen.",
                    info=f"Das Rechteck hat {zeilen} · {spalten} = {ges} Kästchen. {k} sind blau, also sind {ges} − {k} = {weiss} weiß: "
                         f"{bruch(weiss, ges)}. Durch {g} gekürzt: {bruch(z2, n2)}."))
    # D3 mc: Nenner 24, nicht kürzbar (mehrere richtig)
    kand = [5, 9, 11, 14, 19, 21]
    ja = [f"{x}/24" for x in kand if ist_voll(x, 24)]
    nein = [f"{x}/24" for x in kand if not ist_voll(x, 24)]
    assert ja == ["5/24", "11/24", "19/24"]
    t.append(mc("Diese Brüche haben alle den Nenner 24. Welche kann man nicht kürzen? Kreuze alle richtigen an.", ja, nein, D, lesen=T_VOLL,
                tipp="24 = 2 · 2 · 2 · 3. Ist der Zähler durch 2 oder durch 3 teilbar?",
                info=f"24 hat die Teiler {', '.join(map(str, teiler(24)))}. Ist der Zähler gerade oder durch 3 teilbar, kann man kürzen. " +
                     " ".join(f"{b} durch {ggt(int(b.split('/')[0]), 24)}." for b in nein) +
                     f" {', '.join(ja)} sind schon vollständig gekürzt."))
    # D4 gemischte Zahlen kürzen
    teile, inf = [], []
    for g, z, n in [(3, 4, 14), (1, 12, 16), (4, 10, 25)]:
        _, z2, n2, k = gem_kuerzen(g, z, n)
        teile.append(f"{GT(g, z, n)} = {L(g, z2, n2)}")
        inf.append(f"{g} bleibt, {bruch(z, n)} durch {k} = {bruch(z2, n2)}")
    t.append(luecke("Kürze vollständig.", abc(teile), D, wortbank=False, lesen=T_VOLL,
                    tipp="Was passiert mit den Ganzen beim Kürzen?",
                    info="Die Ganzen bleiben, nur der Bruchteil wird gekürzt. " + abc_info(inf)))
    # D5 mc: Leo kürzt die Ganzen mit
    g, z, n = 4, 6, 10
    _, z2, n2, k = gem_kuerzen(g, z, n)
    richtig = GT(g, z2, n2)
    falsch = [GT(g // k, z2, n2), GT(g, z2, n), GT(g // k, z2, n)]
    mc_falsch_pruefen(g + Fraction(z, n), falsch)
    t.append(mc(f"Max soll {GT(g, z, n)} vollständig kürzen. Welches Ergebnis ist richtig?", richtig, falsch, D, lesen=T_FEHLER,
                info=f"Die {g} Ganzen bleiben. Nur der Bruchteil wird gekürzt: {bruch(z, n)} = {bruch(z2, n2)}. Also {GT(g, z, n)} = {richtig}. "
                     f"Bei {falsch[0]} wurden die Ganzen mitgekürzt. Bei {falsch[1]} wurde nur der Zähler geteilt. Bei {falsch[2]} passiert beides."))
    # D6 frei: Ziffern streichen
    z, n = 13, 39
    z2, n2, k = voll(z, n)
    assert Fraction(1, 9) != Fraction(z, n) and k == 13
    t.append(frei(f"Jonas kürzt {bruch(z, n)}. Er streicht oben und unten die 3 weg und schreibt 1/9. "
                  "Erkläre den Fehler. Gib das richtige Ergebnis an.",
                  f"Man darf keine Ziffern wegstreichen. Beim Kürzen teilt man Zähler und Nenner durch dieselbe Zahl. "
                  f"{z} und {n} sind beide durch {k} teilbar: {z} : {k} = {z2} und {n} : {k} = {n2}. Richtig ist {bruch(z2, n2)}.",
                  ["Fehler: Ziffern wegstreichen ist kein Kürzen. Man muss Zähler und Nenner durch dieselbe Zahl teilen.",
                   f"Richtiges Ergebnis: {bruch(z, n)} = {bruch(z2, n2)} (durch {k} gekürzt)."],
                  2, D, lesen=T_FEHLER))
    # D7 tf wahr: gemischte Zahl
    g, z2, n2, k = gem_kuerzen(2, 10, 12)
    t.append(tf(f"Kürzt man 2 10/12 vollständig, erhält man {GT(g, z2, n2)}.", True, D, lesen=T_VOLL,
                info=f"Die 2 bleibt. 10/12 durch {k} ergibt {bruch(z2, n2)}. Also 2 10/12 = {GT(g, z2, n2)}."))
    # D8 mc: Lena zieht ab statt zu teilen
    z, n, k = 9, 15, 3
    z2, n2 = kue(z, n, k)
    assert Fraction(z - k, n - k) != Fraction(z, n)
    t.append(mc(f"Lena kürzt {bruch(z, n)} und schreibt {bruch(z - k, n - k)}. Was hat sie falsch gemacht?",
                f"Sie hat {k} abgezogen, statt durch {k} zu teilen.",
                [f"Sie hätte mit {k} erweitern müssen.", f"Man kann {bruch(z, n)} gar nicht kürzen.", f"Nichts, {bruch(z - k, n - k)} ist richtig."],
                D, lesen=T_FEHLER,
                info=f"Kürzen heißt teilen: {z} : {k} = {z2} und {n} : {k} = {n2}. Richtig ist {bruch(z2, n2)}. "
                     f"{bruch(z - k, n - k)} hat einen anderen Wert."))
    # D9 Sachaufgabe
    ges, blau = 32, 24
    z2, n2, k = voll(blau, ges)
    t.append(luecke(f"Emma hat {ges} Murmeln. {blau} davon sind blau. Welcher Anteil der Murmeln ist blau? Kürze vollständig.",
                    f"{L(z2, n2)} der Murmeln sind blau.", D, wortbank=False, lesen=T_VOLL,
                    info=f"{blau} von {ges} Murmeln: {bruch(blau, ges)}. Die größte Kürzungszahl ist {k}: "
                         f"{blau} : {k} = {z2} und {ges} : {k} = {n2}. Also sind {bruch(z2, n2)} der Murmeln blau."))
    return t


def block_e():
    t = []
    # E1 vollständig kürzen
    teile, inf = [], []
    for z, n in [(35, 42), (26, 39), (56, 63)]:
        z2, n2, k = voll(z, n)
        teile.append(f"{bruch(z, n)} = {L(z2, n2)}")
        inf.append(f"{bruch(z, n)} durch {k} = {bruch(z2, n2)}")
    t.append(luecke("Kürze vollständig.", abc(teile), E, wortbank=False, lesen=T_VOLL, info=abc_info(inf)))
    # E2 fehlende Zahlen
    teile, inf = [], []
    for z, n, z2, n2, fehlt in [(28, 32, 7, 8, "n"), (45, 54, 5, 6, "z"), (60, 100, 3, 5, "n")]:
        assert Fraction(z, n) == Fraction(z2, n2)
        if fehlt == "z":
            k = kuerzungszahl(n, n2)
            teile.append(f"{bruch(z, n)} = {L(z2)}/{n2}")
            inf.append(f"{n} : {n2} = {k}, also {z} : {k} = {z2}")
        else:
            k = kuerzungszahl(z, z2)
            teile.append(f"{bruch(z, n)} = {z2}/{L(n2)}")
            inf.append(f"{z} : {z2} = {k}, also {n} : {k} = {n2}")
        assert kue(z, n, k) == (z2, n2)
    t.append(luecke("Ergänze die fehlende Zahl.", abc(teile), E, wortbank=False, lesen=T_KUE,
                    tipp="Suche zuerst die Kürzungszahl.", info=abc_info(inf)))
    # E3 so weit wie möglich kürzen, Kürzungszahl für einen Schritt angeben
    teile, inf = [], []
    for z, n in [(36, 90), (48, 64)]:
        z2, n2, k = voll(z, n)
        teile.append(f"{bruch(z, n)} = {L(z2, n2)}, Kürzungszahl {L(k)}")
        inf.append(f"ggT von {z} und {n} ist {k}: {z} : {k} = {z2}, {n} : {k} = {n2}")
    t.append(luecke("Kürze so weit wie möglich. Gib die Kürzungszahl an, mit der man in einem Schritt kürzen kann.",
                    abc(teile), E, wortbank=False, lesen=T_GGT, info=abc_info(inf)))
    # E4 mc: gleichwertig zu 2/3 (mehrere richtig)
    ja = ["16/24", "20/30", "22/33"]
    nein = ["12/16", "20/25", "14/18"]
    assert all(wert(b) == Fraction(2, 3) for b in ja)
    mc_falsch_pruefen(Fraction(2, 3), nein)
    t.append(mc("Welche Brüche haben denselben Wert wie 2/3? Kürze zuerst. Kreuze alle richtigen an.", ja, nein, E, lesen=T_VOLL,
                info=" ".join(f"{b} = {T(wert(b))}." for b in ja + nein) + " Nur die ersten drei ergeben 2/3."))
    # E5 tf falsch: 17/51
    assert ggt(17, 51) == 17 and regel(51, 3) and not regel(17, 3)
    t.append(tf("Der Bruch 17/51 ist vollständig gekürzt.", False, E, lesen=[T_VOLL, T_TEIL],
                info=f"51 : 17 = {51 // 17}. Also kann man durch 17 kürzen: 17/51 = {bruch(*kue(17, 51, 17))}. "
                     f"Ein Hinweis: Die Quersumme von 51 ist {quersumme(51)}. Also ist 51 durch 3 teilbar: 51 = 3 · 17. Darum passt die 17 in 51."))
    # E6 gemischte Zahl
    g, z, n = 3, 28, 40
    _, z2, n2, k = gem_kuerzen(g, z, n)
    t.append(luecke(f"Kürze {GT(g, z, n)} vollständig.", f"{GT(g, z, n)} = {L(g, z2, n2)}", E, wortbank=False, lesen=T_VOLL,
                    info=f"Die {g} Ganzen bleiben. {bruch(z, n)} durch {k} ergibt {bruch(z2, n2)}. Also {GT(g, z, n)} = {GT(g, z2, n2)}."))
    # E7 größte Kürzungszahl
    z, n = 54, 90
    z2, n2, k = voll(z, n)
    t.append(kurz_zahl(f"Wie heißt die größte Kürzungszahl von {bruch(z, n)}?", k, E, lesen=T_GGT, wort=WORT_DURCH,
                       tipp="Beide Quersummen sind 9. Geht noch mehr als 9?",
                       info=f"Teiler von {z}: {', '.join(map(str, teiler(z)))}. Der größte, der auch {n} teilt, ist {k}. "
                            f"{z} : {k} = {z2} und {n} : {k} = {n2}. Also {bruch(z, n)} = {bruch(z2, n2)}."))
    # E8 Sachaufgabe Fußball
    ges, gespielt = 90, 75
    z2, n2, k = voll(gespielt, ges)
    t.append(luecke(f"Ein Fußballspiel dauert {ges} Minuten. Tim spielt {gespielt} Minuten mit. "
                    "Welchen Anteil des Spiels spielt er mit? Kürze vollständig.",
                    f"Tim spielt {L(z2, n2)} des Spiels mit.", E, wortbank=False, lesen=T_VOLL,
                    info=f"{gespielt} von {ges} Minuten: {bruch(gespielt, ges)}. Die größte Kürzungszahl ist {k}: "
                         f"{gespielt} : {k} = {z2} und {ges} : {k} = {n2}. Tim spielt {bruch(z2, n2)} des Spiels mit."))
    # E9 frei: Woran erkennt man vollständig gekürzt?
    z, n = 9, 16
    assert ist_voll(z, n)
    t.append(frei(f"Erkläre, woran man erkennt, dass ein Bruch vollständig gekürzt ist. Zeige es an {bruch(z, n)}.",
                  f"Ein Bruch ist vollständig gekürzt, wenn Zähler und Nenner keinen gemeinsamen Teiler außer 1 haben. "
                  f"{z} hat die Teiler {', '.join(map(str, teiler(z)))}. {n} hat die Teiler {', '.join(map(str, teiler(n)))}. "
                  f"Gemeinsam ist nur die 1. Also ist {bruch(z, n)} vollständig gekürzt.",
                  ["Regel: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1.",
                   f"Beispiel richtig geprüft: Teiler von {z} und {n} verglichen, gemeinsam ist nur die 1."],
                  2, E, lesen=T_VOLL))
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
    nachlesen(p, {A: T_KUE, B: T_TEIL, C: [T_VOLL, T_GGT], D: [T_VOLL, T_FEHLER], E: [T_KUE, T_TEIL, T_VOLL, T_GGT]})
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
