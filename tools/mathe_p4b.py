"""Mathe Teil 4b: Ungleichnamige Brüche vergleichen und ordnen (Mathearbeit 15.12.2026).

Hauptnenner finden, auf den Hauptnenner erweitern, ungleichnamige Brüche mit <, > und = vergleichen, gleichnamig durch Kürzen,
mehrere Brüche ordnen, größter und kleinster Bruch, Sachaufgaben (Trefferquote, Regentage, Pizza-Reste) und Fehler finden.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden. Andere Zahlen als im Minitest-Paket (build_mathe_brueche.py).
"""
from mathe_lib import *

ID = "mathe-4b-vergleichen-ungleichnamig"
TITEL = "Mathe Teil 4b: Ungleichnamige Brüche vergleichen und ordnen"
BESCHREIBUNG = ("Brüche mit verschiedenen Nennern gleichnamig machen (Hauptnenner), vergleichen und der Größe nach ordnen, "
                "auch in Sachaufgaben wie Trefferquote oder Regentage. Mit Lernblatt und Übungsaufgaben.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Steht der Nenner schon da, tippst du nur den Zähler. "
           "Die Zeichen <, > und = ziehst du in die Lücken oder tippst sie an. "
           "Alle Aufgaben und Namen sind selbst ausgedacht. Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_HN = "Gleichnamig machen mit dem Hauptnenner"
T_VGL = "Ungleichnamige Brüche vergleichen"
T_ORDNEN = "Mehrere Brüche ordnen"
T_SACH = "Vergleichen in Sachaufgaben"
T_FEHLER = "Typische Fehler beim Vergleichen"

A = "A – Hauptnenner finden und gleichnamig machen"
B = "B – Ungleichnamige Brüche vergleichen"
C = "C – Mehrere Brüche ordnen"
D = "D – Sachaufgaben und Fehler finden"
E = "E – Klassenarbeits-Mix"

ABC = "abcdef"


# ------------------------------------------------------------------ eigene Helfer (nur in diesem Modul)

def zn(s):
    """'z/n' -> (z, n) wie geschrieben (ohne Kürzen)."""
    z, n = s.split("/")
    return int(z), int(n)


def auf(s, N):
    """Zähler von s nach dem Erweitern auf den Nenner N (mit Prüfung)."""
    z, n = zn(s)
    assert N % n == 0, (s, N)
    k = N // n
    assert Fraction(z * k, N) == Fraction(z, n)
    return z * k


def hn(*brueche):
    return hauptnenner(*[zn(s)[1] for s in brueche])


def gl(s, N):
    """Text '3/8 = 9/24' (oder nur '7/24', wenn der Nenner schon passt)."""
    z, n = zn(s)
    return s if n == N else f"{s} = {auf(s, N)}/{N}"


def hn_vgl(a, b):
    """Erklärung über den Hauptnenner: 'Hauptnenner 24: 5/8 = 15/24 und 7/12 = 14/24. 15/24 > 14/24, also 5/8 > 7/12'."""
    (za, na), (zb, nb) = zn(a), zn(b)
    assert na != nb, (a, b)
    N = hn(a, b)
    ea, eb = auf(a, N), auf(b, N)
    c = zeichen(a, b)
    assert ("<" if ea < eb else (">" if ea > eb else "=")) == c
    if c == "=":
        return f"Hauptnenner {N}: {gl(a, N)} und {gl(b, N)}. Beide sind {ea}/{N}, also {a} = {b}"
    return f"Hauptnenner {N}: {gl(a, N)} und {gl(b, N)}. {ea}/{N} {c} {eb}/{N}, also {a} {c} {b}"


def kurz_vgl(s, ref):
    """Kurze Erklärung für Auswahl-Listen: '2/3 > 3/5, denn 10/15 > 9/15'."""
    (z1, n1), (z2, n2) = zn(s), zn(ref)
    c = zeichen(s, ref)
    if c == "=":
        return f"{s} = {ref} (gleich groß)"
    if n1 == n2:
        return f"{s} {c} {ref} (gleicher Nenner)"
    N = hn(s, ref)
    return f"{s} {c} {ref}, denn {auf(s, N)}/{N} {c} {auf(ref, N)}/{N}"


def voll(s):
    """Vollständig kürzen: ('2/3', '10/15 = 2/3 (durch 5)')."""
    z, n = zn(s)
    g = ggt(z, n)
    assert g > 1, s
    r = f"{z // g}/{n // g}"
    assert wert(r) == wert(s) and ist_voll(z // g, n // g)
    return r, f"{s} = {r} (durch {g})"


def zeichen_luecke(frage, paare, abschnitt, info, **k):
    """Lückentext mit Vergleichszeichen (Wortbank <, >, = immer in derselben Reihenfolge, damit die Reihenfolge nichts verrät)."""
    zeilen, used = [], set()
    for i, (a, b) in enumerate(paare):
        c = zeichen(a, b)
        used.add(c)
        zeilen.append(f"{ABC[i]}) {a} {{{{{c}}}}} {b}")
    extra = [c for c in "<>=" if c not in used]
    t = luecke(frage, "\n".join(zeilen), abschnitt, extra=extra, info=info, **k)
    assert set(t["wortbank"]) == {"<", ">", "="}
    t["wortbank"] = ["<", ">", "="]
    return t


def ordnen_info(folge, absteigend=False):
    """'Hauptnenner 12: 1/4 = 3/12, ... Also 1/4 < 7/12 < ...' für eine geordnete Liste."""
    N = hn(*folge)
    assert sorted(folge, key=wert, reverse=absteigend) == folge and len({wert(x) for x in folge}) == len(folge)
    zeichen_ = " > " if absteigend else " < "
    return f"Hauptnenner {N}: " + ", ".join(gl(x, N) for x in folge) + ". Also " + zeichen_.join(folge) + "."


# ------------------------------------------------------------------ Lernblatt

def lernblatt():
    # U1: 5/6 und 7/8
    assert hauptnenner(6, 8) == 24 and [x for x in (8, 16, 24) if x % 6 == 0] == [24]
    assert auf("5/6", 24) == 20 and auf("7/8", 24) == 21
    assert hauptnenner(5, 10) == 10
    # U2: 4/9 und 5/12, Kürzen 8/12 und 10/15
    assert hauptnenner(9, 12) == 36 and auf("4/9", 36) == 16 and auf("5/12", 36) == 15
    assert voll("8/12")[0] == voll("10/15")[0] == "2/3"
    # U3: ordnen
    folge = ["1/2", "5/8", "11/16", "3/4"]
    assert hn(*folge) == 16 and [auf(x, 16) for x in ["3/4", "5/8", "1/2", "11/16"]] == [12, 10, 8, 11]
    assert sorted(folge, key=wert) == folge
    # U4: Trefferquote
    ben, sara = "8/10", "9/12"
    assert voll(ben)[0] == "4/5" and voll(sara)[0] == "3/4" and auf("4/5", 20) == 16 and auf("3/4", 20) == 15 and wert(ben) > wert(sara)
    assert voll("4/14")[0] == "2/7"
    # U5: Fehler
    assert Fraction(1, 9) < Fraction(1, 4) and Fraction(5, 12) < Fraction(2, 3) == Fraction(8, 12)
    assert Fraction(3, 4) == Fraction(9, 12) != Fraction(3, 12) and Fraction(2, 3) == Fraction(4, 6) < Fraction(5, 6)

    return [
        lb(T_HN,
           "Brüche mit verschiedenen Nennern heißen **ungleichnamig**. Ihre Stücke sind verschieden groß. Darum kannst du sie nicht sofort vergleichen.\n\n"
           "Du machst sie **gleichnamig**: Du erweiterst beide Brüche so, dass sie denselben Nenner bekommen. "
           "Am besten nimmst du den **Hauptnenner**. Das ist die kleinste Zahl, in die beide Nenner passen "
           "(das **kleinste gemeinsame Vielfache** der Nenner).\n\n"
           "**So findest du den Hauptnenner:** Schreibe die Vielfachen des größeren Nenners auf. Prüfe bei jedem, ob der kleinere Nenner hineinpasst. "
           "Beispiel: 5/6 und 7/8. Vielfache von 8: 8, 16, 24. Die 6 passt nicht in 8 und nicht in 16, aber in 24. Der Hauptnenner ist 24.\n\n"
           "**Erweitern:** 5/6 = 20/24 (mal 4) und 7/8 = 21/24 (mal 3).\n\n"
           "Passt der kleinere Nenner schon in den größeren, ist der größere Nenner der Hauptnenner. Bei 2/5 und 7/10 ist es 10.\n\n"
           "Findest du den Hauptnenner nicht, multipliziere die Nenner: 6 · 8 = 48. Das ist auch ein gemeinsamer Nenner. Die Zahlen werden nur größer.",
           merke="Der Hauptnenner ist die kleinste Zahl, in die alle Nenner passen.",
           bild=svg_rechnung([[(5, 6), "=", (20, 24), "(· 4)"], [(7, 8), "=", (21, 24), "(· 3)"]], breite=420),
           bildAlt="Rechnung: 5/6 = 20/24, erweitert mit 4. Darunter 7/8 = 21/24, erweitert mit 3."),
        lb(T_VGL,
           "So vergleichst du zwei Brüche mit verschiedenen Nennern:\n"
           "- Hauptnenner suchen.\n"
           "- Beide Brüche auf den Hauptnenner erweitern.\n"
           "- Jetzt sind die Nenner gleich. Vergleiche die Zähler.\n"
           "- Das Zeichen gilt auch für die Brüche vom Anfang.\n\n"
           "Beispiel: 4/9 und 5/12. Vielfache von 12: 12, 24, 36. Die 9 passt in 36. "
           "Also 4/9 = 16/36 und 5/12 = 15/36. Weil 16 > 15 ist, gilt 4/9 > 5/12.\n\n"
           "**Gleichnamig durch Kürzen:** Manchmal geht es schneller, wenn du kürzt. Beispiel: 8/12 und 10/15. "
           "8/12 = 2/3 (durch 4) und 10/15 = 2/3 (durch 5). Beide sind gleich groß: 8/12 = 10/15.\n\n"
           "**Abkürzungen**, wenn sie passen:\n"
           "- Gleicher Zähler: Der kleinere Nenner gibt den größeren Bruch.\n"
           "- Liegt ein Bruch unter 1/2 und der andere darüber, bist du schon fertig.",
           merke="Erst gleichnamig machen, dann die Zähler vergleichen.",
           bild=svg_streifen([(4, 9), (5, 12)]),
           bildAlt="Zwei gleich lange Streifen. Oben 4/9, unten 5/12. Der obere Streifen ist ein kleines Stück weiter gefärbt."),
        lb(T_ORDNEN,
           "Bei drei oder mehr Brüchen gehst du genauso vor:\n"
           "- Hauptnenner für alle Nenner suchen.\n"
           "- Alle Brüche auf den Hauptnenner erweitern.\n"
           "- Die Zähler der Größe nach ordnen.\n"
           "- Die Brüche vom Anfang in dieser Reihenfolge aufschreiben.\n\n"
           "Beispiel: Ordne 3/4, 5/8, 1/2 und 11/16. Der Hauptnenner ist 16. "
           "3/4 = 12/16, 5/8 = 10/16, 1/2 = 8/16, und 11/16 bleibt. Die Zähler: 8 < 10 < 11 < 12. "
           "Also 1/2 < 5/8 < 11/16 < 3/4.\n\n"
           "**Tipp:** Sortiere vorher grob. Brüche unter 1/2 kommen nach vorne. Brüche über 1 kommen nach hinten.\n\n"
           "Suchst du nur den **größten** oder den **kleinsten** Bruch, machst du auch alle gleichnamig. "
           "Dann suchst du den größten oder kleinsten Zähler.",
           merke="Alle Brüche auf einen Nenner bringen, dann nach den Zählern ordnen.",
           bild=svg_zahlenstrahl(1, 16, [(wert(x), None) for x in folge]),
           bildAlt="Zahlenstrahl von 0 bis 1 in Sechzehnteln. Markiert sind 1/2, 5/8, 11/16 und 3/4, von links nach rechts."),
        lb(T_SACH,
           "In Sachaufgaben musst du zuerst herausfinden, welche **Anteile** du vergleichst. Ein Anteil ist ein Bruch: Teil durch Ganzes.\n\n"
           "**Trefferquote:** Ben wirft 10-mal auf den Korb und trifft 8-mal. Seine Trefferquote ist 8/10, also Treffer durch Würfe. "
           "Sara wirft 12-mal und trifft 9-mal: 9/12. Wer wirft besser? "
           "8/10 = 4/5 und 9/12 = 3/4. Hauptnenner 20: 4/5 = 16/20 und 3/4 = 15/20. Ben hat die bessere Trefferquote.\n\n"
           "Wichtig: Sara hat mehr Treffer (9), aber sie hat auch öfter geworfen. Bei der Trefferquote zählt der **Anteil**, nicht die Anzahl.\n\n"
           "**Regentage:** Im Urlaub regnete es an 4 von 14 Tagen. Der Anteil der Regentage ist 4/14 = 2/7.\n\n"
           "**Wer hat mehr?** Bei Pizzen, Strecken oder Büchern klappt der Vergleich nur, wenn das Ganze gleich groß ist. "
           "3/4 einer kleinen Pizza kann weniger sein als 1/2 einer großen Pizza.\n\n"
           "Schreibe am Ende einen **Antwortsatz**.",
           merke="Erst die Anteile als Brüche aufschreiben, dann gleichnamig machen und vergleichen."),
        lb(T_FEHLER,
           "Diese Fehler passieren oft:\n"
           "- **Größerer Nenner heißt größerer Bruch.** Falsch! 1/9 ist kleiner als 1/4, denn Neuntel sind kleinere Stücke.\n"
           "- **Nur die Zähler vergleichen**, obwohl die Nenner verschieden sind. Bei 5/12 und 2/3 ist 5 > 2. Aber 2/3 = 8/12, also 5/12 < 2/3.\n"
           "- **Beim Erweitern nur den Nenner ändern.** 3/4 = 3/12 ist falsch. Richtig ist 3/4 = 9/12.\n"
           "- **Nur auf den Abstand schauen.** 2/3 und 5/6 haben beide den Abstand 1 zwischen Zähler und Nenner. "
           "Trotzdem sind sie nicht gleich: 2/3 = 4/6 < 5/6.\n\n"
           "Mache am Ende eine **Probe**: Passt das Ergebnis zum Vergleich mit 1/2 oder mit 1?",
           merke="Sind die Nenner verschieden und die Zähler auch, mache zuerst gleichnamig."),
    ]


# ------------------------------------------------------------------ Block A: Hauptnenner und gleichnamig machen

def block_a():
    t = []
    # A1: Hauptnenner kurz
    N = hn("1/4", "1/6")
    assert N == 12
    t.append(kurz_zahl("Wie heißt der Hauptnenner von 1/4 und 1/6?", N, A,
                       tipp="Schreibe die Vielfachen von 6 auf. Wann passt die 4 hinein?",
                       info="Vielfache von 6: 6, 12, 18 … Die 4 passt nicht in 6, aber in 12. Der Hauptnenner ist 12."))
    # A2: Hauptnenner, drei Paare
    paare = [("1/3", "4/5"), ("3/8", "1/6"), ("1/10", "3/4")]
    hns = [hn(a, b) for a, b in paare]
    assert hns == [15, 24, 20]
    t.append(luecke("Bestimme den Hauptnenner.", "\n".join(f"{ABC[i]}) {a} und {b}: Hauptnenner {L(h)}" for i, ((a, b), h) in enumerate(zip(paare, hns))),
                    A, wortbank=False,
                    tipp="Gehe die Vielfachen des größeren Nenners durch.",
                    info="a) Vielfache von 5: 5, 10, 15. Die 3 passt in 15. b) Vielfache von 8: 8, 16, 24. Die 6 passt erst in 24. "
                         "c) Vielfache von 10: 10, 20. Die 4 passt in 20, aber nicht in 10."))
    # A3: gemeinsame Nenner (mehrere richtige)
    richtig, falsch = ["12", "24", "36"], ["10", "18", "30"]
    assert all(int(x) % 4 == 0 and int(x) % 6 == 0 for x in richtig) and all(int(x) % 4 or int(x) % 6 for x in falsch)
    t.append(mc("Welche Zahlen sind gemeinsame Nenner von 3/4 und 5/6? Es gibt mehrere richtige Antworten.", richtig, falsch, A,
                info="Ein gemeinsamer Nenner muss durch 4 und durch 6 teilbar sein. Das sind 12, 24 und 36. "
                     "10 ist nicht durch 4 und nicht durch 6 teilbar. 18 und 30 sind nicht durch 4 teilbar. Der kleinste gemeinsame Nenner, 12, ist der Hauptnenner."))
    # A4: auf vorgegebenen Hauptnenner erweitern
    a1, b1, a2, b2 = "1/8", "11/12", "2/3", "4/7"
    N1, N2 = hn(a1, b1), hn(a2, b2)
    assert (N1, N2) == (24, 21)

    def schritt(s, N):
        z, n = zn(s)
        return f"{n} · {N // n} = {N}, also {z} · {N // n} = {auf(s, N)}"
    t.append(luecke("Erweitere beide Brüche auf den Hauptnenner. Er steht schon da.",
                    f"a) Hauptnenner {N1}: {a1} = {L(auf(a1, N1))}/{N1} und {b1} = {L(auf(b1, N1))}/{N1}\n"
                    f"b) Hauptnenner {N2}: {a2} = {L(auf(a2, N2))}/{N2} und {b2} = {L(auf(b2, N2))}/{N2}", A, wortbank=False,
                    tipp="Mit welcher Zahl kommst du vom alten Nenner zum Hauptnenner? Mit derselben Zahl nimmst du den Zähler mal.",
                    info=f"a) {schritt(a1, N1)}. {schritt(b1, N1)}. b) {schritt(a2, N2)}. {schritt(b2, N2)}."))
    # A5: Hauptnenner selbst finden und erweitern
    a, b = "3/7", "1/4"
    N = hn(a, b)
    assert N == 28
    t.append(luecke(f"Mache {a} und {b} gleichnamig. Nimm den Hauptnenner. Schreibe Zähler und Nenner in die Felder.",
                    f"{a} = {L(auf(a, N), N)} und {b} = {L(auf(b, N), N)}", A, wortbank=False,
                    info=f"Der Hauptnenner von 7 und 4 ist {N}. {a} = {auf(a, N)}/{N} (mal {N // 7}) und {b} = {auf(b, N)}/{N} (mal {N // 4})."))
    # A6: zuordnen Bruchpaar -> Hauptnenner
    paare = [("1/3 und 1/4", "12"), ("1/6 und 1/9", "18"), ("9/10 und 1/4", "20"), ("1/5 und 2/3", "15"), ("5/8 und 1/12", "24")]
    for l, r in paare:
        x, y = l.split(" und ")
        assert hn(x, y) == int(r), (l, r)
    assert len({r for _, r in paare}) == len(paare)
    extra = "36"
    assert all(hn(*l.split(" und ")) != int(extra) for l, _ in paare)
    nenner = [tuple(zn(x)[1] for x in l.split(" und ")) for l, _ in paare]
    passt36 = [f"{x} und {y}" for x, y in nenner if int(extra) % x == 0 and int(extra) % y == 0]
    assert passt36 == ["3 und 4", "6 und 9"], passt36
    t.append(zuordnen("Ordne jedem Bruchpaar seinen Hauptnenner zu.", paare, A, extra=[extra],
                      info="Der Hauptnenner ist das kleinste gemeinsame Vielfache der Nenner: "
                           + "; ".join(f"{x} und {y} → {r}" for (x, y), (_, r) in zip(nenner, paare)) + ". "
                           f"{extra} ist zwar ein gemeinsamer Nenner für {passt36[0]} und auch für {passt36[1]}, aber nicht der kleinste."))
    # A7: Fehler: Nenner multipliziert
    a, b = "1/6", "7/10"
    prod, N, summe = 6 * 10, hn(a, b), 6 + 10
    assert prod == 60 and N == 30 and prod % 6 == 0 and prod % 10 == 0 and summe % 6 != 0
    t.append(mc(f"Tim will {a} und {b} gleichnamig machen. Er nimmt die Nenner mal: 6 · 10 = {prod}. Was stimmt?",
                f"{prod} geht, aber der Hauptnenner ist {N}.",
                [f"{prod} ist der Hauptnenner.", f"{prod} geht nicht als Nenner.", f"Der Hauptnenner ist {summe}, denn 6 + 10 = {summe}."], A,
                info=f"{prod} ist durch 6 und durch 10 teilbar. Also ist {prod} ein gemeinsamer Nenner, Tims Weg klappt. "
                     f"Der kleinste gemeinsame Nenner ist aber {N} (Vielfache von 10: 10, 20, 30). Mit {N} werden die Zahlen kleiner. "
                     f"{summe} geht nicht, weil 6 nicht in {summe} passt."))
    # A8: tf wahr
    assert hn("4/5", "11/15") == 15 and auf("4/5", 15) == 12
    t.append(tf("Der Hauptnenner von 4/5 und 11/15 ist 15.", True, A,
                info="Das stimmt. Die 5 passt in die 15 (5 · 3 = 15). Darum ist der größere Nenner schon der Hauptnenner. 4/5 = 12/15."))
    # A9: tf falsch
    assert hn("1/4", "1/8") == 8
    t.append(tf("Der Hauptnenner von 1/4 und 1/8 ist 32.", False, A,
                info="Das stimmt nicht. 32 ist zwar ein gemeinsamer Nenner (4 · 8 = 32), aber nicht der kleinste. "
                     "Die 4 passt schon in die 8. Der Hauptnenner ist 8: 1/4 = 2/8."))
    # A10: Streifen ablesen
    z1, z2 = auf("1/2", 10), auf("3/5", 10)
    assert (z1, z2) == (5, 6)
    t.append(luecke("Alle Streifen sind gleich lang. Unter 1/2 und unter 3/5 steht je ein Streifen in Zehnteln. "
                    "Er zeigt denselben Anteil. Lies ab und ergänze.",
                    f"1/2 = {L(z1)}/10 und 3/5 = {L(z2)}/10", A, wortbank=False,
                    bild=svg_streifen([(1, 2), (z1, 10, None), (3, 5), (z2, 10, None)]),
                    bildAlt="Vier gleich lange Streifen. Oben 1/2, darunter ein Streifen in 10 Teilen. Dann 3/5, darunter wieder ein Streifen in 10 Teilen. "
                            "Wie viele Zehntel gefärbt sind, siehst du im Bild.",
                    info=f"Unter 1/2 sind {z1} von 10 Teilen gefärbt: 1/2 = {z1}/10 (mal 5). Unter 3/5 sind {z2} von 10 Teilen gefärbt: 3/5 = {z2}/10 (mal 2). "
                         f"Jetzt sind beide gleichnamig: {z1}/10 < {z2}/10, also 1/2 < 3/5."))
    return t


# ------------------------------------------------------------------ Block B: ungleichnamig vergleichen

def block_b():
    t = []
    # B1: ein Nenner passt in den anderen
    paare = [("3/5", "7/10"), ("5/6", "11/12"), ("5/8", "9/16"), ("4/7", "8/14")]
    for x, y in paare:
        assert zn(y)[1] % zn(x)[1] == 0
    assert [zeichen(x, y) for x, y in paare] == ["<", "<", ">", "="]
    t.append(zeichen_luecke("Setze <, > oder = ein. Ein Nenner passt in den anderen.", paare, B,
                            tipp="Erweitere den Bruch mit dem kleineren Nenner auf den größeren Nenner.",
                            info="; ".join(f"{ABC[i]}) {hn_vgl(x, y)}" for i, (x, y) in enumerate(paare)) + "."))
    # B2: Hauptnenner nötig
    paare = [("2/3", "4/5"), ("5/8", "7/12"), ("3/10", "1/4")]
    assert [zeichen(x, y) for x, y in paare] == ["<", ">", ">"]
    t.append(zeichen_luecke("Mache zuerst gleichnamig. Setze dann <, > oder = ein.", paare, B,
                            tipp="Suche für jedes Paar zuerst den Hauptnenner.",
                            info="; ".join(f"{ABC[i]}) {hn_vgl(x, y)}" for i, (x, y) in enumerate(paare)) + "."))
    # B3: gemischt
    paare = [("4/9", "1/3"), ("5/6", "8/9"), ("2/9", "1/4"), ("6/10", "9/15")]
    assert [zeichen(x, y) for x, y in paare] == [">", "<", "<", "="]
    assert voll("6/10")[0] == voll("9/15")[0] == "3/5"
    t.append(zeichen_luecke("Setze <, > oder = ein.", paare, B,
                            info="; ".join(f"{ABC[i]}) {hn_vgl(x, y)}" for i, (x, y) in enumerate(paare))
                                 + ". Bei d) geht es auch durch Kürzen: 6/10 = 3/5 und 9/15 = 3/5."))
    # B4: Streifenbild ablesen und vergleichen
    a, b = "3/4", "5/7"
    assert zeichen(a, b) == ">"
    t.append(mc("Die Streifen A und B sind gleich lang. Lies ab, welche Brüche sie zeigen. Welche Aussage stimmt?",
                f"{a} > {b}", [f"{a} < {b}", f"{a} = {b}"], B,
                bild=svg_streifen([(3, 4, "A"), (5, 7, "B")]),
                bildAlt="Zwei gleich lange Streifen. A ist in 4 gleiche Teile geteilt, B in 7 gleiche Teile. Wie viele Teile gefärbt sind, siehst du im Bild.",
                info=f"A zeigt {a}, B zeigt {b}. {hn_vgl(a, b)}. Im Bild ist A ein kleines Stück weiter gefärbt."))
    # B5: größerer Bruch
    a, b = "5/9", "7/12"
    assert wert(b) > wert(a)
    t.append(mc(f"Welcher Bruch ist größer: {a} oder {b}?", b, [a, "Beide sind gleich groß."], B,
                tipp="Vielfache von 12: 12, 24, 36 …",
                info=f"{hn_vgl(a, b)}. Der Unterschied ist nur 1/36."))
    # B6: gleichnamig durch Kürzen
    paare = [("12/18", "14/21"), ("10/12", "27/30"), ("20/25", "14/20")]
    assert [zeichen(x, y) for x, y in paare] == ["=", "<", ">"]
    gk = [(voll(x), voll(y)) for x, y in paare]
    assert gk[0][0][0] == gk[0][1][0] == "2/3" and (gk[1][0][0], gk[1][1][0]) == ("5/6", "9/10") and (gk[2][0][0], gk[2][1][0]) == ("4/5", "7/10")
    teile = []
    for i, ((x, y), ((rx, tx), (ry, ty))) in enumerate(zip(paare, gk)):
        c = zeichen(x, y)
        mitte = f"Beide sind {rx}" if c == "=" else kurz_vgl(rx, ry)
        teile.append(f"{ABC[i]}) {tx} und {ty}. {mitte}, also {x} {c} {y}.")
    t.append(zeichen_luecke("Kürze zuerst beide Brüche vollständig. Setze dann <, > oder = ein.", paare, B,
                            tipp="Suche für Zähler und Nenner den größten gemeinsamen Teiler.",
                            info=" ".join(teile)))
    # B7: Kürzen macht gleichnamig
    x, y = "14/16", "15/24"
    (rx, tx), (ry, ty) = voll(x), voll(y)
    assert (rx, ry) == ("7/8", "5/8")
    t.append(luecke(f"Kürze {x} und {y} vollständig. Dann haben beide denselben Nenner.",
                    f"a) {x} = {L(*zn(rx))}\nb) {y} = {L(*zn(ry))}", B, wortbank=False,
                    info=f"a) {tx}. b) {ty}. Jetzt sind beide Achtel: 7/8 > 5/8. Also {x} > {y}."))
    # B8: größer als 3/5 (mehrere richtige)
    ref = "3/5"
    richtig, falsch = ["9/10", "4/5", "2/3"], ["6/10", "7/12", "4/9"]
    assert all(wert(s) > wert(ref) for s in richtig) and all(wert(s) <= wert(ref) for s in falsch)
    t.append(mc(f"Welche Brüche sind größer als {ref}? Es gibt mehrere richtige Antworten.", richtig, falsch, B,
                tipp=f"Mache jeden Bruch mit {ref} gleichnamig.",
                info=f"Jeden Bruch mit {ref} gleichnamig machen: " + "; ".join(kurz_vgl(s, ref) for s in richtig + falsch)
                     + f". Größer als {ref} sind also {', '.join(richtig[:-1])} und {richtig[-1]}."))
    # B9: tf wahr
    assert wert("5/7") > wert("2/3")
    t.append(tf("5/7 ist größer als 2/3.", True, B, info=f"Das stimmt. {hn_vgl('5/7', '2/3')}."))
    # B10: tf falsch (nur Zähler verglichen)
    assert wert("3/8") < wert("2/5")
    t.append(tf("3/8 ist größer als 2/5, weil 3 größer ist als 2.", False, B,
                info=f"Das stimmt nicht. Die Nenner sind verschieden, also darf man nicht nur die Zähler vergleichen. {hn_vgl('3/8', '2/5')}."))
    return t


# ------------------------------------------------------------------ Block C: mehrere Brüche ordnen

def block_c():
    t = []
    # C1: ordnen mit Hauptnenner 12
    folge = ["1/12", "1/3", "1/2", "7/12", "3/4"]
    assert hn(*folge) == 12
    t.append(reihenfolge("Ordne die Brüche vom kleinsten zum größten. Der Hauptnenner ist 12.", folge, C,
                         info=ordnen_info(folge)))
    # C2: welche Reihenfolge stimmt (mc)
    a, b, c = "4/15", "3/10", "1/3"
    assert wert(a) < wert(b) < wert(c) and hn(a, b, c) == 30
    richtig = f"{a} < {b} < {c}"
    falsch = [f"{b} < {a} < {c}", f"{c} < {b} < {a}", f"{a} < {c} < {b}"]
    t.append(mc("Welche Reihenfolge ist richtig?", richtig, falsch, C,
                tipp="Der Hauptnenner von 15, 10 und 3 ist 30.",
                info=ordnen_info([a, b, c])))
    # C3: kleinster Bruch
    opts = ["3/8", "9/20", "7/20", "17/40"]
    klein = min(opts, key=wert)
    assert klein == "7/20" and sum(1 for x in opts if wert(x) == wert(klein)) == 1 and hn(*opts) == 40
    mc_falsch_pruefen(wert(klein), [x for x in opts if x != klein])
    t.append(mc("Welcher Bruch ist der kleinste?", klein, [x for x in opts if x != klein], C,
                tipp="Der Hauptnenner ist 40.",
                info="Hauptnenner 40: " + ", ".join(gl(x, 40) for x in opts) + f". Der kleinste Zähler ist {auf(klein, 40)}, also ist {klein} am kleinsten."))
    # C4: größter Bruch
    opts = ["13/15", "4/5", "11/12", "9/10"]
    gross = max(opts, key=wert)
    assert gross == "11/12" and hn(*opts) == 60
    mc_falsch_pruefen(wert(gross), [x for x in opts if x != gross])
    t.append(mc("Welcher Bruch ist der größte?", gross, [x for x in opts if x != gross], C,
                tipp="Der Hauptnenner ist 60.",
                info="Hauptnenner 60: " + ", ".join(gl(x, 60) for x in opts) + f". Der größte Zähler ist {auf(gross, 60)}, also ist {gross} am größten."))
    # C5: auf Hauptnenner 18 bringen
    br = ["1/2", "2/3", "5/6", "4/9"]
    assert hn(*br) == 18
    t.append(luecke("Bringe alle Brüche auf den Hauptnenner 18.",
                    "\n".join(f"{ABC[i]}) {x} = {L(auf(x, 18))}/18" for i, x in enumerate(br)), C, wortbank=False,
                    info="Von 2 nach 18 ist es mal 9, von 3 nach 18 mal 6, von 6 nach 18 mal 3, von 9 nach 18 mal 2. "
                         + ", ".join(gl(x, 18) for x in br) + "."))
    # C6: dieselben Brüche und 13/18 ordnen
    folge = ["4/9", "1/2", "2/3", "13/18", "5/6"]
    assert set(folge) == set(br) | {"13/18"} and hn(*folge) == 18
    t.append(reihenfolge("Ordne 4/9, 5/6, 1/2, 13/18 und 2/3. Beginne mit dem kleinsten Bruch.", folge, C,
                         tipp="Der Hauptnenner ist 18.",
                         info=ordnen_info(folge)))
    # C7: tf wahr
    br = ["2/9", "5/18", "1/6"]
    klein = min(br, key=wert)
    N = hn(*br)
    assert klein == "1/6" and N == 18
    t.append(tf(f"Von {br[0]}, {br[1]} und {br[2]} ist {klein} der kleinste Bruch.", True, C,
                info=f"Das stimmt. Hauptnenner {N}: " + ", ".join(gl(x, N) for x in br) + f". Der kleinste Zähler ist {auf(klein, N)}."))
    # C8: mittlerer Bruch
    br = ["7/8", "3/4", "13/16"]
    geordnet = sorted(br, key=wert)
    mitte = geordnet[1]
    assert mitte == "13/16" and hn(*br) == 16
    t.append(luecke(f"Ordne {br[0]}, {br[1]} und {br[2]} der Größe nach. Welcher Bruch steht in der Mitte? "
                    "Schreibe ihn so, wie er in der Aufgabe steht.",
                    f"Der Bruch in der Mitte ist {L(*zn(mitte))}.", C, wortbank=False,
                    tipp="Der Hauptnenner ist 16.",
                    info=ordnen_info(geordnet) + f" In der Mitte steht {mitte}."))
    # C9: frei
    gegeben = ["5/6", "7/10", "11/15"]
    folge = sorted(gegeben, key=wert)
    N = hn(*gegeben)
    zs = [auf(x, N) for x in gegeben]
    assert N == 30 and zs == [25, 21, 22] and folge == ["7/10", "11/15", "5/6"]
    kette = " < ".join(folge)
    t.append(frei(f"Ordne {gegeben[0]}, {gegeben[1]} und {gegeben[2]} vom kleinsten zum größten. Schreibe deinen Rechenweg auf.",
                  f"Der Hauptnenner von 6, 10 und 15 ist {N}. " + ", ".join(gl(x, N) for x in gegeben) + ". "
                  f"Die Zähler der Größe nach: " + " < ".join(str(z) for z in sorted(zs)) + f". Also {kette}.",
                  [f"Hauptnenner {N} gefunden.",
                   "Alle drei Brüche richtig erweitert: " + ", ".join(f"{z}/{N}" for z in zs) + ".",
                   f"Richtige Reihenfolge: {kette}."],
                  3, C))
    return t


# ------------------------------------------------------------------ Block D: Sachaufgaben und Fehler finden

def block_d():
    t = []
    # D1: Trefferquote
    leonie, max_ = "9/15", "5/8"
    lk, lt = voll(leonie)
    assert lk == "3/5" and wert(max_) > wert(leonie) and hn(lk, max_) == 40
    t.append(mc("Beim Basketball wirft Leonie 15-mal und trifft 9-mal. Max wirft 8-mal und trifft 5-mal. Wer hat die bessere Trefferquote?",
                "Max", ["Leonie", "Beide gleich gut"], D,
                tipp="Trefferquote = Treffer durch Würfe. Kürze zuerst 9/15.",
                info=f"Leonie: {leonie}, Max: {max_}. {lt}. {hn_vgl(lk, max_)}. "
                     "Max hat die bessere Trefferquote, obwohl Leonie mehr Treffer hat."))
    # D2: Pizza-Reste mit Bild
    salami, pilz = "3/8", "1/3"
    assert wert(salami) > wert(pilz)
    t.append(mc(f"Zwei gleich große Pizzen. Von der Salami-Pizza ist noch {salami} übrig. Von der Pilz-Pizza ist noch {pilz} übrig. "
                "Von welcher Pizza ist mehr übrig?",
                "Salami-Pizza", ["Pilz-Pizza", "Von beiden gleich viel"], D,
                bild=svg_kreise([(8, 3), (3, 1)], beschriftung=["Salami", "Pilz"]),
                bildAlt="Zwei gleich große Pizzen. Die Salami-Pizza ist in 8 Stücke geteilt, 3 sind gefärbt. Die Pilz-Pizza ist in 3 Stücke geteilt, 1 ist gefärbt.",
                info=f"{hn_vgl(salami, pilz)}. Von der Salami-Pizza ist ein kleines bisschen mehr übrig."))
    # D3: tf falsch (Strecke)
    paul, lea = "4/5", "17/20"
    assert wert(paul) < wert(lea)
    t.append(tf(f"Paul läuft {paul} km. Lea läuft {lea} km. Paul läuft weiter als Lea.", False, D,
                info=f"Das stimmt nicht. {hn_vgl(paul, lea)}. Lea läuft weiter."))
    # D4: Fehler finden: größerer Nenner
    assert wert("4/9") < wert("2/3") and auf("2/3", 9) == 6
    t.append(mc("Jonas sagt: „4/9 ist größer als 2/3, denn 9 ist größer als 3.“ Was stimmt?",
                "Jonas irrt sich: 2/3 = 6/9, also 4/9 < 2/3.",
                ["Jonas hat recht: Der größere Nenner macht den Bruch größer.",
                 "Jonas hat recht, denn auch 4 ist größer als 2.",
                 "Die beiden Brüche sind gleich groß."], D,
                info="Ein größerer Nenner macht die Stücke kleiner, nicht größer. Mache gleichnamig: 2/3 = 6/9. "
                     "Weil 4/9 < 6/9 ist, gilt 4/9 < 2/3. Jonas hat sich geirrt."))
    # D5: tf wahr (richtige Rechnung prüfen)
    assert auf("5/12", 24) == 10 and auf("3/8", 24) == 9 and wert("5/12") > wert("3/8")
    t.append(tf("Mia vergleicht 5/12 und 3/8. Sie schreibt: 5/12 = 10/24 und 3/8 = 9/24, also 5/12 > 3/8. Mia hat richtig gerechnet.", True, D,
                info=f"Das stimmt. {hn_vgl('5/12', '3/8')}. Mia hat richtig erweitert und die Zähler verglichen."))
    # D6: frei (Fehler erklären)
    assert auf("2/5", 10) == 4 and wert("3/10") < wert("2/5")
    t.append(frei("Noah vergleicht 3/10 und 2/5. Er sagt: „3/10 ist größer, weil 3 größer ist als 2.“ Erkläre den Fehler. Vergleiche richtig.",
                  "Noah vergleicht nur die Zähler. Die Nenner sind aber verschieden, die Stücke sind also verschieden groß. "
                  "Man muss erst gleichnamig machen: 2/5 = 4/10. Dann gilt 3/10 < 4/10, also 3/10 < 2/5.",
                  ["Fehler erkannt: Noah vergleicht nur die Zähler, obwohl die Nenner verschieden sind.",
                   "Gleichnamig gemacht: 2/5 = 4/10.",
                   "Richtiges Ergebnis: 3/10 < 2/5."],
                  3, D))
    # D7: wer hat am meisten gelesen (ordnen)
    leser = [("Anna", "2/3"), ("Tim", "11/18"), ("Lena", "5/9")]
    folge = sorted(leser, key=lambda x: wert(x[1]), reverse=True)
    N = hn(*[b for _, b in leser])
    assert [n for n, _ in folge] == ["Anna", "Tim", "Lena"] and N == 18
    t.append(reihenfolge(f"Anna hat {leser[0][1]} ihres Buches gelesen. Tim hat {leser[1][1]} seines Buches gelesen. Lena hat {leser[2][1]} ihres Buches gelesen. "
                         "Die Bücher sind gleich dick. Ordne die Kinder. Wer am meisten gelesen hat, kommt zuerst.",
                         [f"{n} ({b})" for n, b in folge], D,
                         tipp=f"Der Hauptnenner von 3, 18 und 9 ist {N}.",
                         info=f"Hauptnenner {N}: " + ", ".join(f"{n}: {gl(b, N)}" for n, b in folge) + ". Also hat Anna am meisten gelesen, dann Tim, dann Lena."))
    # D8: Torwand, Quoten mit Nenner 12
    finn, sara = "4/6", "7/12"
    assert auf(finn, 12) == 8 and wert(finn) > wert(sara)
    t.append(luecke("Beim Torwandschießen trifft Finn 4 von 6 Schüssen. Sara trifft 7 von 12 Schüssen. Schreibe beide Trefferquoten mit dem Nenner 12.",
                    f"Finn: {L(auf(finn, 12))}/12\nSara: {L(7)}/12", D, wortbank=False,
                    info=f"Finn: 4/6 = {auf(finn, 12)}/12 (mal 2). Sara: 7/12. Weil 8/12 > 7/12 ist, hat Finn die bessere Trefferquote."))
    # D9: Regentage
    meer, berge = "4/10", "5/15"
    (mk, mt), (bk, bt) = voll(meer), voll(berge)
    assert (mk, bk) == ("2/5", "1/3") and wert(meer) > wert(berge)
    t.append(mc("Lena war 10 Tage am Meer. Es regnete an 4 Tagen. Paul war 15 Tage in den Bergen. Es regnete an 5 Tagen. "
                "Wo war der Anteil der Regentage größer?",
                "am Meer", ["in den Bergen", "an beiden Orten gleich"], D,
                tipp="Schreibe die Anteile als Brüche und kürze sie.",
                info=f"Meer: {meer}, Berge: {berge}. {mt}. {bt}. {hn_vgl(mk, bk)}. "
                     "Am Meer war der Anteil der Regentage größer, obwohl es in den Bergen an mehr Tagen regnete."))
    return t


# ------------------------------------------------------------------ Block E: Klassenarbeits-Mix

def block_e():
    t = []
    # E1: Hauptnenner
    N = hn("5/12", "7/18")
    assert N == 36 and 18 % 12 != 0
    t.append(kurz_zahl("Bestimme den Hauptnenner von 5/12 und 7/18.", N, E,
                       info=f"Vielfache von 18: 18, 36. Die 12 passt nicht in 18, aber in 36. Der Hauptnenner ist {N}.",
                       lesen=T_HN))
    # E2: gleichnamig machen
    a, b = "7/10", "2/3"
    N = hn(a, b)
    assert N == 30
    t.append(luecke(f"Mache {a} und {b} gleichnamig. Nimm den Hauptnenner. Schreibe Zähler und Nenner in die Felder.",
                    f"{a} = {L(auf(a, N), N)} und {b} = {L(auf(b, N), N)}", E, wortbank=False,
                    info=f"Hauptnenner von 10 und 3 ist {N}. {a} = {auf(a, N)}/{N} (mal 3) und {b} = {auf(b, N)}/{N} (mal 10). "
                         f"Also {a} > {b}.",
                    lesen=T_HN))
    assert wert(a) > wert(b)
    # E3: Zeichen
    paare = [("5/7", "4/5"), ("11/12", "8/9"), ("8/10", "12/15")]
    assert [zeichen(x, y) for x, y in paare] == ["<", ">", "="]
    t.append(zeichen_luecke("Setze <, > oder = ein.", paare, E,
                            info="; ".join(f"{ABC[i]}) {hn_vgl(x, y)}" for i, (x, y) in enumerate(paare)) + ". Bei c) geht es auch durch Kürzen: 8/10 = 4/5 und 12/15 = 4/5.",
                            lesen=T_VGL))
    assert voll("8/10")[0] == voll("12/15")[0] == "4/5"
    # E4: ordnen
    folge = ["1/6", "5/24", "1/4", "7/24", "1/3"]
    assert hn(*folge) == 24
    t.append(reihenfolge("Ordne die Brüche der Größe nach. Fange mit dem kleinsten an.", folge, E,
                         tipp="Der Hauptnenner ist 24.",
                         info=ordnen_info(folge),
                         lesen=T_ORDNEN))
    # E5: kleiner als 5/9 (mehrere richtige)
    ref = "5/9"
    richtig, falsch = ["1/2", "7/18", "8/15"], ["3/4", "10/18", "3/5"]
    assert all(wert(s) < wert(ref) for s in richtig) and all(wert(s) >= wert(ref) for s in falsch)
    t.append(mc(f"Welche Brüche sind kleiner als {ref}? Es gibt mehrere richtige Antworten.", richtig, falsch, E,
                info=f"Jeden Bruch mit {ref} gleichnamig machen: " + "; ".join(kurz_vgl(s, ref) for s in richtig + falsch)
                     + f". Kleiner als {ref} sind also {', '.join(richtig[:-1])} und {richtig[-1]}.",
                lesen=T_VGL))
    # E6: Trefferquote
    elias, marie = "7/8", "9/10"
    assert wert(marie) > wert(elias)
    t.append(mc("Im Fußballtraining schießt Elias 8-mal aufs Tor und trifft 7-mal. Marie schießt 10-mal und trifft 9-mal. Wer hat die bessere Trefferquote?",
                "Marie", ["Elias", "Beide gleich gut"], E,
                info=f"Elias: {elias}, Marie: {marie}. {hn_vgl(elias, marie)}. Marie hat die bessere Trefferquote.",
                lesen=T_SACH))
    # E7: tf falsch
    assert wert("2/7") < wert("1/3")
    t.append(tf("2/7 ist größer als 1/3.", False, E,
                info=f"Das stimmt nicht. {hn_vgl('2/7', '1/3')}.",
                lesen=T_VGL))
    # E8: Zahl einsetzen, eindeutig
    kette = [("1/10", 20, "1/5"), ("3/8", 16, "1/2")]
    loes = []
    for lo, N, hi in kette:
        m = [x for x in range(1, 3 * N) if wert(lo) < Fraction(x, N) < wert(hi)]
        assert len(m) == 1
        loes.append(m[0])
    assert loes == [3, 7]
    t.append(luecke("Welcher Zähler passt? Es gibt jeweils nur eine Lösung.",
                    "\n".join(f"{ABC[i]}) {lo} < {L(x)}/{N} < {hi}" for i, ((lo, N, hi), x) in enumerate(zip(kette, loes))), E, wortbank=False,
                    tipp="Erweitere zuerst die beiden äußeren Brüche auf den Nenner in der Mitte.",
                    info=" ".join(f"{ABC[i]}) {lo} = {auf(lo, N)}/{N} und {hi} = {auf(hi, N)}/{N}. "
                                  f"Zwischen {auf(lo, N)} und {auf(hi, N)} liegt nur die {x}."
                                  for i, ((lo, N, hi), x) in enumerate(zip(kette, loes))),
                    lesen=[T_HN, T_VGL]))
    # E9: frei
    assert hn("5/8", "7/10") == 40 and auf("5/8", 40) == 25 and auf("7/10", 40) == 28
    t.append(frei("Emma sagt: „5/8 und 7/10 kann man nicht vergleichen, weil die Nenner verschieden sind.“ Hat sie recht? Zeige, wie man vergleicht.",
                  "Nein, Emma hat nicht recht. Man macht die Brüche gleichnamig. Der Hauptnenner ist 40. "
                  "5/8 = 25/40 und 7/10 = 28/40. Weil 25 < 28 ist, gilt 5/8 < 7/10.",
                  ["Antwort: Nein, man kann vergleichen, wenn man gleichnamig macht.",
                   "Gleichnamig gemacht, z. B. mit Hauptnenner 40: 5/8 = 25/40 und 7/10 = 28/40.",
                   "Ergebnis: 5/8 < 7/10."],
                  3, E, lesen=[T_HN, T_VGL]))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    auf_ = aufgaben()
    for bl, n in ((A, (8, 12)), (B, (8, 12)), (C, (8, 12)), (D, (8, 12)), (E, (8, 10))):
        k = sum(1 for x in auf_ if x["abschnitt"] == bl)
        assert n[0] <= k <= n[1], (bl, k)
    assert 40 <= len(auf_) <= 48, len(auf_)
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), auf_, hinweis=HINWEIS, min_aufgaben=40)
    nachlesen(p, {A: T_HN, B: [T_HN, T_VGL], C: T_ORDNEN, D: [T_SACH, T_FEHLER], E: [T_HN, T_VGL, T_ORDNEN, T_SACH]})
    for x in p["aufgaben"]:
        if x["abschnitt"] == E:
            assert x.get("lesen"), x["frage"]
    return [p]


if __name__ == "__main__":
    for p in build():
        print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
