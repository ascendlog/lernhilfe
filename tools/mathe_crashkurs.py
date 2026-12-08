"""Mathe Klasse 6: Crashkurs (das Wichtigste kurz gefasst) für die Mathearbeit am 15.12.2026 (Brüche).

Der letzte Blick am Tag vor der Arbeit: kurzes Lernblatt (kein neuer Stoff, nur Auswahl aus den Lernblättern der zwölf Übungspakete,
in eigenen Worten), Tipps, Checkliste und ein Blitz-Check mit neuen Kurzaufgaben. Anweisung: crashkurs-baustein.md im Projekt.
Alle Rechnungen werden hier mit assert geprüft. Beispiele selbst ausgedacht.
"""
import difflib
import re

from mathe_lib import *   # noqa: F401,F403

ID = "mathe-crashkurs"
S = "Blitz-Check"

T_NUTZEN = "So nutzt du den Crashkurs"
T_BEGR = "Grundbegriffe und Anteile"
T_TEIL = "Teil eines Ganzen"
T_SORT = "Echte und unechte Brüche, gemischte Zahlen"
T_ERW = "Erweitern und Kürzen"
T_VGL = "Brüche vergleichen"
T_ADD = "Brüche addieren"
T_SUB = "Brüche subtrahieren"
T_TIPPS = "Tipps für die Arbeit"
T_CHECK = "Checkliste für morgen"
THEMEN = [T_BEGR, T_TEIL, T_SORT, T_ERW, T_VGL, T_ADD, T_SUB]

# Fachwörter, die fett im Crashkurs stehen dürfen, ohne wörtlich so in einem Übungs-Lernblatt zu stehen (Zusammenfassungen)
EIGENE_FETT = {"Ganzes : Nenner · Zähler", "Ich kann:", "Typischer Fehler:"}


def pruef_beispiele():
    """Alle Zahlenbeispiele des Crashkurses, im Code nachgerechnet."""
    assert Fraction(3, 8) + Fraction(5, 8) == 1
    assert 2 + Fraction(3, 4) == Fraction(11, 4)
    assert Fraction(3, 4) * 20 == 15 and 20 // 4 == 5
    assert Fraction(3, 4) * 60 == 45 and Fraction(20, 60) == Fraction(1, 3)
    assert 1 - Fraction(3, 7) == Fraction(4, 7)
    assert gemischt(Fraction(17, 5)) == (3, 2, 5) and Fraction(12, 4) == 3 and 3 * 5 + 2 == 17
    assert 2 + Fraction(6, 8) == 2 + Fraction(3, 4) == Fraction(11, 4)
    assert erweitert(2, 3, 4) == (8, 12) and gekuerzt(18, 24, 6) == (3, 4) and erweitert(3, 5, 4) == (12, 20)
    assert erweitert(4, 7, 5) == (20, 35)
    assert Fraction(5, 9) > Fraction(4, 9) and Fraction(3, 5) > Fraction(3, 8)
    assert hauptnenner(4, 6) == 12 and erweitert(3, 4, 3) == (9, 12) and erweitert(5, 6, 2) == (10, 12)
    assert Fraction(2, 9) + Fraction(5, 9) == Fraction(7, 9)
    assert Fraction(1, 4) + Fraction(2, 5) == Fraction(13, 20) and erweitert(1, 4, 5) == (5, 20) and erweitert(2, 5, 4) == (8, 20)
    assert Fraction(5, 6) + Fraction(3, 6) == Fraction(4, 3) == 1 + Fraction(1, 3)
    assert wert("2 3/4") + wert("1 2/4") == 4 + Fraction(1, 4)
    assert Fraction(1, 2) + Fraction(1, 3) != Fraction(2, 5)
    assert Fraction(7, 8) - Fraction(3, 8) == Fraction(1, 2)
    assert Fraction(5, 6) - Fraction(3, 4) == Fraction(1, 12)
    assert 1 - Fraction(3, 8) == Fraction(5, 8)
    assert wert("5 1/4") - wert("2 3/4") == 2 + Fraction(1, 2)


def lernblatt():
    pruef_beispiele()
    return [
        lb(T_NUTZEN,
           "Das ist dein **letzter Blick** am Tag vor der Arbeit. Lies alles einmal in Ruhe (etwa 10 Minuten). "
           "Mach danach den **Blitz-Check** (etwa 5 Minuten). Hier steht nichts Neues. Bist du bei einem Thema unsicher, "
           "geh in das passende Übungspaket zurück und lies dort nach."),
        lb(T_BEGR,
           "- Der **Zähler** steht oben. Er zählt, wie viele Teile gemeint sind.\n"
           "- Der **Nenner** steht unten. Er nennt, in wie viele gleich große Teile das Ganze geteilt ist.\n"
           "- Der **Bruchstrich** trennt Zähler und Nenner.\n"
           "- Anteil ablesen: gefärbte Teile oben, alle Teile unten. Die Teile müssen gleich groß sein.\n"
           "- Was fehlt zum Ganzen? Nenner minus Zähler: Bei 3/8 fehlen 5/8.\n"
           "- Mehrere Ganze: 2 ganze Pizzen und 3/4 Pizza sind 2 3/4 Pizzen, als unechter Bruch 11/4.\n"
           "- **Typischer Fehler:** gefärbte Teile durch weiße Teile teilen. 3 blaue und 5 weiße Teile sind 3/8, nicht 3/5.",
           merke="Der Zähler zählt, der Nenner nennt."),
        lb(T_TEIL,
           "- Rechenweg: **Ganzes : Nenner · Zähler**. 3/4 von 20 €: 20 € : 4 = 5 €, dann 5 € · 3 = 15 €.\n"
           "- Im **Pfeilbild** steht oben „davon 3/4“, unten gehst du über den Zwischenwert: erst : 4, dann · 3.\n"
           "- Geht es nicht glatt auf? Erst in die kleinere Einheit umrechnen: 3/4 von 1 h = 3/4 von 60 min = 45 min.\n"
           "- 1 h = 60 min, 1 kg = 1000 g, 1 km = 1000 m, 1 € = 100 ct.\n"
           "- Rest: Sind 3/7 der Kinder Jungen, sind 4/7 Mädchen.\n"
           "- Anteil einer Stunde: Minuten über 60 schreiben und kürzen. 20 min = 20/60 h = 1/3 h.\n"
           "- **Typischer Fehler:** durch den Zähler teilen statt durch den Nenner.",
           merke="Erst durch den Nenner teilen, dann mit dem Zähler malnehmen.",
           bild=svg_pfeilbild("20 €", (3, 4), "15 €", "5 €"),
           bildAlt="Pfeilbild: 20 €, davon 3/4, sind 15 €. Unten: 20 € geteilt durch 4 sind 5 €, 5 € mal 3 sind 15 €."),
        lb(T_SORT,
           "- **echter Bruch**: Zähler kleiner als Nenner, kleiner als 1 (5/8).\n"
           "- **unechter Bruch**: Zähler größer als Nenner, größer als 1 (11/4).\n"
           "- **gemischte Zahl**: Ganze und ein echter Bruch. 2 3/4 bedeutet 2 + 3/4.\n"
           "- Unecht in gemischt: Zähler : Nenner. 17/5: 17 : 5 = 3 Rest 2, also 3 2/5. Ohne Rest ist es eine natürliche Zahl: 12/4 = 3.\n"
           "- Gemischt in unecht: Ganze · Nenner + Zähler. 3 2/5: 3 · 5 + 2 = 17, also 17/5.\n"
           "- Danach kürzen: 2 6/8 = 2 3/4 = 11/4.\n"
           "- **Typischer Fehler:** den Rest vergessen oder den Nenner verändern.",
           merke="Beim Umwandeln bleibt der Nenner gleich."),
        lb(T_ERW,
           "- **Erweitern**: Zähler und Nenner mal dieselbe Zahl. 2/3 = 8/12 (mal 4).\n"
           "- **Kürzen**: Zähler und Nenner durch dieselbe Zahl. 18/24 = 3/4 (durch 6).\n"
           "- Der Wert bleibt gleich. Nur die Stücke werden feiner oder gröber.\n"
           "- Fehlende Zahl: 3/5 = ?/20. Von 5 nach 20 ist mal 4, also 3 · 4 = 12.\n"
           "- **Vollständig gekürzt** heißt: Zähler und Nenner haben keinen gemeinsamen Teiler außer 1. Frag am Ende: Geht noch was?\n"
           "- Teilbarkeit hilft: durch 2 bei gerader Zahl, durch 3 bei Quersumme in der 3er-Reihe, durch 5 bei 0 oder 5 am Ende.\n"
           "- Bei gemischten Zahlen nur den Bruchteil verändern: 3 4/7 = 3 20/35.",
           merke="Was du oben machst, machst du auch unten."),
        lb(T_VGL,
           "- **Gleicher Nenner**: Der größere Zähler gewinnt. 5/9 > 4/9.\n"
           "- **Gleicher Zähler**: Der kleinere Nenner gewinnt. 3/5 > 3/8, denn Fünftel sind größer als Achtel.\n"
           "- Verschiedene Nenner: erst **gleichnamig** machen. Den **Hauptnenner** findest du in der Reihe des größeren Nenners: "
           "Bei 3/4 und 5/6 ist es 12. 3/4 = 9/12 und 5/6 = 10/12, also 3/4 < 5/6.\n"
           "- Unechte Brüche: erst in gemischte Zahlen umwandeln und die Ganzen vergleichen.\n"
           "- Ordnen: alle auf denselben Nenner bringen und die Zähler ordnen.\n"
           "- **Typischer Fehler:** Ein größerer Nenner macht den Bruch nicht größer.",
           merke="Am sichersten vergleichst du mit gleichem Nenner."),
        lb(T_ADD,
           "- Gleichnamig: Zähler addieren, der Nenner bleibt. 2/9 + 5/9 = 7/9.\n"
           "- Ungleichnamig: zuerst auf den Hauptnenner erweitern. 1/4 + 2/5 = 5/20 + 8/20 = 13/20.\n"
           "- Ergebnis vollständig kürzen. Ist es größer als 1, schreib eine gemischte Zahl: 5/6 + 3/6 = 8/6 = 4/3 = 1 1/3.\n"
           "- Gemischte Zahlen: Ganze plus Ganze, Brüche plus Brüche. Ist der Bruchteil 1 oder größer, wandert ein Ganzes hinüber: "
           "2 3/4 + 1 2/4 = 3 5/4 = 4 1/4.\n"
           "- Zweiter Weg: in unechte Brüche umwandeln, rechnen, zurück umwandeln.\n"
           "- **Typischer Fehler:** die Nenner addieren. 1/2 + 1/3 ist nicht 2/5.",
           merke="Nur gleichnamige Brüche addieren, der Nenner bleibt.",
           bild=svg_rechnung([[(1, 4), "+", (2, 5), "=", (5, 20), "+", (8, 20), "=", (13, 20)]]),
           bildAlt="Rechnung: 1/4 plus 2/5 gleich 5/20 plus 8/20 gleich 13/20."),
        lb(T_SUB,
           "- Gleichnamig: Zähler subtrahieren, der Nenner bleibt. 7/8 − 3/8 = 4/8 = 1/2.\n"
           "- Ungleichnamig: erst gleichnamig machen. 5/6 − 3/4 = 10/12 − 9/12 = 1/12.\n"
           "- Von 1 subtrahieren: 1 = 8/8, also 1 − 3/8 = 5/8.\n"
           "- Gemischte Zahlen: Ganze minus Ganze, Bruch minus Bruch. Reicht der Bruch nicht, ein Ganzes umwandeln: "
           "5 1/4 − 2 3/4 = 4 5/4 − 2 3/4 = 2 2/4 = 2 1/2.\n"
           "- Probe: Ergebnis plus abgezogene Zahl ergibt die Anfangszahl.\n"
           "- **Typischer Fehler:** Bei 5 1/4 − 2 3/4 einfach 3/4 − 1/4 rechnen. Richtig: erst ein Ganzes umwandeln.",
           merke="Reicht der Bruch nicht, mach aus einem Ganzen Bruchteile."),
        lb(T_TIPPS,
           "- Lies jede Aufgabe zweimal. Was ist gefragt: gekürzt, gemischte Zahl, Einheit?\n"
           "- Schreib Zwischenschritte auf das Schmierblatt: Hauptnenner, erweiterte Brüche.\n"
           "- Kürze am Ende immer vollständig.\n"
           "- Mach die Probe: beim Subtrahieren mit Plus, beim Kürzen mit Erweitern.\n"
           "- Vergiss die Einheiten nicht (€, min, km).\n"
           "- Bleibst du hängen, geh weiter und komm am Ende zurück."),
        lb(T_CHECK,
           "**Ich kann:**\n\n"
           "- Zähler, Nenner, Bruchstrich, erweitern, kürzen und gleichnamig erklären\n"
           "- einen Anteil aus einem Bild ablesen und sagen, was zum Ganzen fehlt\n"
           "- mehrere Ganze als gemischte Zahl und als unechten Bruch aufschreiben\n"
           "- einen Teil eines Ganzen berechnen, auch mit Einheiten\n"
           "- echte und unechte Brüche und gemischte Zahlen erkennen und umwandeln\n"
           "- erweitern, kürzen und fehlende Zahlen ergänzen\n"
           "- vollständig kürzen\n"
           "- Brüche vergleichen und ordnen\n"
           "- Brüche und gemischte Zahlen addieren und subtrahieren"),
    ]


def woerter(text):
    return len(re.findall(r"[A-Za-zÄÖÜäöüß0-9]+", re.sub(r"\*\*", "", text)))


def aufgaben():
    """Blitz-Check: neue Kurzaufgaben, jede mit lesen auf ihren Crashkurs-Abschnitt."""
    A = []
    A.append(tf("Bei dem Bruch 5/8 ist die 8 der Zähler.", False, S, lesen=T_BEGR,
                info="Die 8 steht unten, sie ist der Nenner. Der Zähler ist die 5."))
    rest = 1 - Fraction(3, 10)
    A.append(luecke("Von einer Pizza sind 3/10 gegessen. Welcher Anteil ist noch da?", f"{LW(rest)} der Pizza", S, wortbank=False, lesen=T_BEGR,
                    info="Nenner minus Zähler: 10 − 3 = 7, also sind noch 7/10 da."))
    teil = Fraction(5, 9) * 36
    assert teil == 20
    A.append(kurz_zahl("Berechne 5/9 von 36 kg.", int(teil), S, einheit="kg", lesen=T_TEIL,
                       info="36 kg : 9 = 4 kg, dann 4 kg · 5 = 20 kg."))
    w = Fraction(37, 8)
    assert gemischt(w) == (4, 5, 8)
    A.append(luecke("Schreibe 37/8 als gemischte Zahl.", f"37/8 = {LW(w)}", S, wortbank=False, lesen=T_SORT,
                    info="37 : 8 = 4 Rest 5, also 4 5/8."))
    w = wert("5 2/9")
    assert w == Fraction(47, 9)
    A.append(luecke("Schreibe 5 2/9 als unechten Bruch.", f"5 2/9 = {LW(w, 'bruch')}", S, wortbank=False, lesen=T_SORT,
                    info="5 · 9 + 2 = 47, der Nenner bleibt 9: 47/9."))
    assert erweitert(5, 8, 6) == (30, 48)
    A.append(luecke("Ergänze die fehlende Zahl.", f"5/8 = {L(30)}/48", S, wortbank=False, lesen=T_ERW,
                    info="8 · 6 = 48, also auch 5 · 6 = 30."))
    z, n = gekuerzt(24, 36, 12)
    assert (z, n) == (2, 3)
    A.append(luecke("Kürze 24/36 vollständig.", f"24/36 = {L(z, n)}", S, wortbank=False, lesen=T_ERW,
                    info="24 und 36 sind beide durch 12 teilbar: 24/36 = 2/3. Schrittweise geht es auch: durch 2, durch 2, durch 3."))
    paare = [("5/12", "3/4"), ("4/9", "4/11")]
    zz = [zeichen(a, b) for a, b in paare]
    assert zz == ["<", ">"]
    A.append(luecke("Setze < oder > ein.", "\n".join(f"{'ab'[i]}) {a} {{{{{c}}}}} {b}" for i, ((a, b), c) in enumerate(zip(paare, zz))),
                    S, extra=["="], lesen=T_VGL,
                    info="a) 3/4 = 9/12, und 5/12 < 9/12. b) gleicher Zähler: Neuntel sind größer als Elftel."))
    r = Fraction(1, 3) + Fraction(1, 5)
    assert r == Fraction(8, 15)
    falsch = ["2/8", "2/15", "1/15"]
    mc_falsch_pruefen(r, falsch)
    A.append(mc("Was ist 1/3 + 1/5?", T(r), falsch, S, lesen=T_ADD,
                info="Hauptnenner 15: 5/15 + 3/15 = 8/15. Die Nenner werden nicht addiert."))
    A.append(reihenfolge("In welcher Reihenfolge addierst du zwei ungleichnamige Brüche?",
                         ["Hauptnenner suchen", "beide Brüche auf den Hauptnenner erweitern", "die Zähler addieren", "das Ergebnis vollständig kürzen"],
                         S, lesen=T_ADD,
                         info="Erst gleichnamig machen (Hauptnenner, erweitern), dann die Zähler addieren und am Ende kürzen."))
    d = wert("4 1/3") - wert("1 2/3")
    assert d == 2 + Fraction(2, 3)
    A.append(luecke("Berechne. Schreibe das Ergebnis als gemischte Zahl.", f"4 1/3 − 1 2/3 = {LW(d)}", S, wortbank=False, lesen=T_SUB,
                    tipp="1/3 reicht nicht für 2/3.",
                    info="Ein Ganzes umwandeln: 3 4/3 − 1 2/3 = 2 2/3."))
    return A


def pruefe_lernblatt(LB):
    je = []
    for s in LB:
        if s["titel"] in THEMEN:
            assert s.get("merke"), s["titel"]
            w = woerter(s["text"] + " " + s["merke"])
            assert 60 <= w <= 120, (s["titel"], w)
            je.append((s["titel"], w))
    summe = sum(woerter(s["text"] + " " + s.get("merke", "")) for s in LB)
    assert 800 <= summe <= 1050, summe
    chk = [s for s in LB if s["titel"] == T_CHECK][0]["text"]
    assert chk.startswith("**Ich kann:**\n\n"), chk[:30]
    return je, summe


def pruefe_fakten(LB, pakete):
    """Jedes fett gedruckte Fachwort steht auch in den Lernblättern der Übungspakete."""
    quelle = "\n".join(s["titel"] + "\n" + s["text"] + "\n" + (s.get("merke") or "")
                       for p in pakete if p["id"] not in (ID,) for s in p.get("lernblatt", [])).lower()
    fehlt = []
    for s in LB:
        for fett in re.findall(r"\*\*(.+?)\*\*", s["text"]):
            f = fett.strip()
            if f in EIGENE_FETT or s["titel"] in (T_NUTZEN, T_CHECK):
                continue
            if f.lower() not in quelle:
                fehlt.append((f, s["titel"]))
    assert not fehlt, f"Fachwörter nicht in den Lernblättern der Übungspakete: {fehlt}"


def pruefe_aufgaben(A, pakete):
    assert 8 <= len(A) <= 12, len(A)
    assert not any(t["typ"] == "frei" for t in A)
    for t in A:
        assert t["lesen"] in THEMEN, t["lesen"]
    if pakete:
        andere = [p for p in pakete if p["id"] != ID]
        doppelt = gleiche_rechnungen(A, andere)
        assert not doppelt, "Blitz-Check wiederholt Rechnungen:\n" + "\n".join(map(str, doppelt))
        alt = [(p["id"], t["frage"] + " " + t.get("text", "")) for p in pakete if p["id"] != ID for t in p["aufgaben"]]
        for t in A:
            neu = t["frage"] + " " + t.get("text", "")
            for pid, x in alt:
                r = difflib.SequenceMatcher(None, neu, x).ratio()
                assert r < 0.85, f"Blitz-Check zu ähnlich ({r:.2f}) zu {pid}: {x}\n   neu: {neu}"


def build(pakete=None):
    LB = lernblatt()
    A = aufgaben()
    je, summe = pruefe_lernblatt(LB)
    if pakete:
        pruefe_fakten(LB, pakete)
    pruefe_aufgaben(A, pakete)
    p = pack_arbeit(ID, "Mathe Klasse 6: Crashkurs (das Wichtigste kurz gefasst)",
                    f"Das Wichtigste kurz gefasst, für den letzten Blick vor der Arbeit: Lernblatt, Tipps, Checkliste und ein Blitz-Check mit {len(A)} Kurzaufgaben.",
                    LB, A,
                    hinweis="Kein neuer Stoff: Alles steht auch in den Lernblättern der Übungspakete. Die Beispiele sind selbst ausgedacht, nicht aus dem Schulbuch.")
    nachlesen(p, {S: THEMEN})
    print(f"Crashkurs: {len(LB)} Abschnitte, {summe} Wörter, {len(A)} Blitz-Check-Aufgaben")
    for titel, w in je:
        print(f"   {w:4d}  {titel}")
    return p


if __name__ == "__main__":
    build()

