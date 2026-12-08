"""Mathe Klasse 6: eigene Probearbeit für die Mathearbeit am 15.12.2026 (Brüche). Dauer, Aufbau und Punkte der echten Arbeit sind unbekannt.

Sechs Teile nach dem Lernzettel der Lehrerin („Vermischte Übungen 2. Klassenarbeit“): A Grundbegriffe und Anteile, B Teil eines Ganzen,
C Bruchsorten und Umwandeln, D Erweitern und Kürzen, E Vergleichen, F Addieren und Subtrahieren. Etwa 45 Minuten, ohne Hilfsmittel.
Alle Aufgaben sind neu (eigene Zahlen, nicht aus Buch oder Übungspaketen); jede Rechnung wird hier mit assert geprüft.
Das Paket hat kein Lernblatt; jede Aufgabe verweist mit „lesen“ auf den passenden Lernblatt-Abschnitt eines Übungspakets.
Namen sind erfunden.
"""
from mathe_lib import *   # noqa: F401,F403

ID = "mathe-probearbeit"

P1A = "mathe-1a-grundbegriffe-anteile"
P1B = "mathe-1b-teil-eines-ganzen"
P2A = "mathe-2a-bruchsorten-umwandeln"
P2B = "mathe-2b-gemischte-zahlen-umwandeln"
P3A = "mathe-3a-erweitern"
P3B = "mathe-3b-kuerzen"
P4A = "mathe-4a-vergleichen-gleichnamig"
P4B = "mathe-4b-vergleichen-ungleichnamig"
P5A = "mathe-5a-addieren"
P5B = "mathe-5b-gemischte-zahlen-addieren"
P6A = "mathe-6a-subtrahieren"
P6B = "mathe-6b-gemischte-zahlen-subtrahieren"


def ref(paket, titel):
    return {"paket": paket, "titel": titel}


TEILE = {
    "A": ("Grundbegriffe und Anteile", 10),
    "B": ("Teil eines Ganzen", 6),
    "C": ("Echte und unechte Brüche, gemischte Zahlen", 8),
    "D": ("Erweitern und Kürzen", 8),
    "E": ("Brüche vergleichen", 7),
    "F": ("Addieren und Subtrahieren", 16),
}
GESAMT = 55
DAUER = 45


def abschnitt(k):
    name, pt = TEILE[k]
    return f"Teil {k} – {name} ({pt} Punkte)"


def mit_punkten(t, n):
    t["punkte"] = n
    return t


# ------------------------------------------------------------------ Teil A: Grundbegriffe und Anteile

def teil_a():
    s = abschnitt("A")
    out = []
    # A1 Fachbegriffe
    out.append(("A", [ref(P1A, "Was ist ein Bruch? Zähler, Nenner, Bruchstrich"), ref(P1A, "Die wichtigsten Fachbegriffe")],
                zuordnen("Ordne jedem Fachbegriff die passende Erklärung zu.",
                         [("Nenner", "sagt, in wie viele gleich große Teile das Ganze geteilt ist"),
                          ("erweitern", "Zähler und Nenner mit derselben Zahl multiplizieren"),
                          ("gleichnamig", "Die Brüche haben denselben Nenner.")],
                         s, extra=["Zähler und Nenner durch dieselbe Zahl dividieren", "steht über dem Bruchstrich"],
                         info="Der Nenner steht unten und nennt die Art der Teile (Viertel, Achtel …). Erweitern heißt: Zähler und Nenner mal dieselbe Zahl. "
                              "Gleichnamig sind Brüche mit gleichem Nenner. Durch dieselbe Zahl dividieren heißt kürzen, über dem Bruchstrich steht der Zähler.")))
    # A2 Raster: gefärbt und fehlt, gekürzt
    zeilen, spalten, gef = 3, 5, {0, 2, 6, 8, 12, 14}
    n_all, k = zeilen * spalten, len(gef)
    a, b = Fraction(k, n_all), 1 - Fraction(k, n_all)
    assert (a, b) == (Fraction(2, 5), Fraction(3, 5))
    out.append(("A", [ref(P1A, "Anteile ablesen"), ref(P1A, "Was fehlt zum Ganzen?"), ref(P3B, "Vollständig kürzen")],
                luecke("Das Rechteck ist das Ganze. Welcher Anteil ist blau gefärbt? Welcher Anteil fehlt noch zum Ganzen? Gib beide Anteile vollständig gekürzt an.",
                       f"blau gefärbt: {LW(a)}\nfehlt zum Ganzen: {LW(b)}", s, wortbank=False,
                       bild=svg_raster(zeilen, spalten, gef),
                       bildAlt="Rechteck aus 3 Reihen mit je 5 gleich großen Kästchen. Einige Kästchen sind blau gefärbt.",
                       info=f"{k} von {n_all} Kästchen sind blau: {k}/{n_all} = {T(a)} (gekürzt durch 3). Es fehlen {n_all - k}/{n_all} = {T(b)}. "
                            f"Probe: {T(a)} + {T(b)} = 1.")))
    # A3 mehrere Ganze
    n, voll, rest = 5, 2, 3
    w = voll + Fraction(rest, n)
    assert gemischt(w) == (2, 3, 5)
    out.append(("A", [ref(P1A, "Mehrere Ganze: Anteile größer als 1"), ref(P2A, "Echte Brüche, unechte Brüche, gemischte Zahlen")],
                luecke("Jeder Kreis ist eine ganze Pizza. Blau ist, was noch übrig ist. Wie viele Pizzen sind übrig? Schreibe als gemischte Zahl.",
                       f"übrig: {LW(w)} Pizzen", s, wortbank=False,
                       bild=svg_kreise([(n, n), (n, n), (n, rest)]),
                       bildAlt="Drei gleich große Kreise, jeder in 5 gleiche Stücke geteilt. Die ersten beiden Kreise sind ganz blau, beim dritten sind einige Stücke blau.",
                       info=f"Zwei Pizzen sind ganz da, von der dritten {rest} von {n} Stücken: zusammen {T(w)} Pizzen (als unechter Bruch {T(w, 'bruch')}).")))
    return out


# ------------------------------------------------------------------ Teil B: Teil eines Ganzen

def teil_b():
    s = abschnitt("B")
    out = []
    t1 = Fraction(3, 5) * 45
    t2 = Fraction(5, 6) * 120
    assert t1 == 27 and t2 == 100
    out.append(("B", [ref(P1B, "Teil eines Ganzen berechnen"), ref(P1B, "Erst in eine kleinere Einheit umrechnen")],
                luecke("Berechne den Teil. Bei b) rechnest du zuerst in Minuten um.",
                       f"a) 3/5 von 45 € = {L(int(t1))} €\nb) 5/6 von 2 h = {L(int(t2))} min", s, wortbank=False,
                       info="a) 45 € : 5 = 9 €, 9 € · 3 = 27 €. b) 2 h = 120 min. 120 min : 6 = 20 min, 20 min · 5 = 100 min.")))
    ges, z, n = 30, 3, 10
    bus = ges // n * z
    rest = ges - bus
    assert ges % n == 0 and bus == 9 and rest == 21 and Fraction(n - z, n) * ges == rest
    out.append(("B", ref(P1B, "Textaufgaben: Teil und Rest"),
                mit_punkten(kurz_zahl(f"In der Klasse 6b sind {ges} Kinder. {z}/{n} der Kinder fahren mit dem Bus zur Schule. Wie viele Kinder fahren nicht mit dem Bus?",
                                      rest, s, einheit="Kinder",
                                      info=f"{ges} : {n} = {ges // n}, {ges // n} · {z} = {bus} Kinder fahren Bus. Nicht mit dem Bus: {ges} − {bus} = {rest}. "
                                           f"Oder gleich: {n - z}/{n} von {ges} = {rest}."), 2)))
    mins = 50   # 8:35 bis 9:25
    assert (60 - 35) + 25 == mins
    a = Fraction(mins, 60)
    assert a == Fraction(5, 6)
    out.append(("B", ref(P1B, "Anteile einer Stunde"),
                luecke("Welcher Anteil einer Stunde vergeht von 8:35 Uhr bis 9:25 Uhr? Kürze vollständig.",
                       f"{LW(a)} Stunde", s, wortbank=False,
                       info=f"Von 8:35 bis 9:00 sind es 25 Minuten, bis 9:25 noch einmal 25 Minuten, zusammen {mins} Minuten. "
                            f"Eine Stunde hat 60 Minuten: {mins}/60 = {T(a)} (gekürzt durch 10).")))
    return out


# ------------------------------------------------------------------ Teil C: Bruchsorten und Umwandeln

def teil_c():
    s = abschnitt("C")
    out = []
    unecht = ["7/4", "9/5", "13/6"]
    andere = ["3/8", "11/12", "1 1/3"]
    assert all(wert(x) > 1 and "/" in x and " " not in x for x in unecht)
    assert all(wert(x) < 1 for x in andere if " " not in x)
    out.append(("C", ref(P2A, "Echte Brüche, unechte Brüche, gemischte Zahlen"),
                mc("Kreuze alle unechten Brüche an.", unecht, andere, s, punkte=2,
                   info="Bei einem unechten Bruch ist der Zähler größer als der Nenner: 7/4, 9/5 und 13/6. "
                        "3/8 und 11/12 sind echte Brüche, 1 1/3 ist eine gemischte Zahl.")))
    a, b = Fraction(41, 6), Fraction(56, 8)
    assert gemischt(a) == (6, 5, 6) and b == 7
    out.append(("C", [ref(P2A, "Unechte Brüche in gemischte Zahlen umwandeln"), ref(P2A, "Brüche, die natürliche Zahlen sind")],
                luecke("Schreibe als gemischte Zahl oder als natürliche Zahl.",
                       f"a) 41/6 = {LW(a)}\nb) 56/8 = {LW(b)}", s, wortbank=False,
                       info="a) 41 : 6 = 6 Rest 5, also 6 5/6. b) 56 : 8 = 7 ohne Rest, also die natürliche Zahl 7.")))
    w = 4 + Fraction(10, 12)
    assert 4 * 12 + 10 == 58 and w == Fraction(29, 6) and Fraction(58, 12) == w
    out.append(("C", [ref(P2B, "Gemischte Zahlen in unechte Brüche umwandeln"), ref(P2B, "Umwandeln und kürzen")],
                luecke("Schreibe 4 10/12 als unechten Bruch und kürze vollständig.",
                       f"4 10/12 = {LW(w, 'bruch')}", s, wortbank=False,
                       info="4 · 12 + 10 = 58, also 58/12. Gekürzt durch 2: 29/6. (Oder zuerst 4 10/12 = 4 5/6 kürzen, dann 4 · 6 + 5 = 29.)")))
    return out


# ------------------------------------------------------------------ Teil D: Erweitern und Kürzen

def teil_d():
    s = abschnitt("D")
    out = []
    assert erweitert(7, 8, 7) == (49, 56) and erweitert(4, 9, 7) == (28, 63) and gekuerzt(54, 72, 18) == (3, 4)
    out.append(("D", [ref(P3A, "Fehlende Zahlen beim Erweitern ergänzen"), ref(P3B, "Kürzen: Zähler und Nenner durch dieselbe Zahl")],
                luecke("Ergänze die fehlende Zahl.",
                       f"a) 7/8 = {L(49)}/56\nb) 4/9 = 28/{L(63)}\nc) 54/72 = {L(3)}/4", s, wortbank=False,
                       tipp="Finde zuerst heraus, mit welcher Zahl erweitert oder durch welche Zahl gekürzt wurde.",
                       info="a) 8 · 7 = 56, also 7 · 7 = 49. b) 4 · 7 = 28, also 9 · 7 = 63. c) 72 : 18 = 4, also 54 : 18 = 3.")))
    a = gekuerzt(36, 60, 12)
    b = gekuerzt(45, 105, 15)
    assert a == (3, 5) and b == (3, 7) and ist_voll(*a) and ist_voll(*b) and ggt(36, 60) == 12 and ggt(45, 105) == 15
    out.append(("D", ref(P3B, "Vollständig kürzen"),
                luecke("Kürze vollständig.",
                       f"a) 36/60 = {L(*a)}\nb) 45/105 = {L(*b)}", s, wortbank=False,
                       info="a) 36 und 60 haben den größten gemeinsamen Teiler 12: 36/60 = 3/5. b) 45 und 105 sind beide durch 15 teilbar: 45/105 = 3/7. "
                            "Schrittweise geht es auch (zum Beispiel erst durch 5, dann durch 3).")))
    g = ggt(48, 80)
    assert g == 16 and gekuerzt(48, 80, g) == (3, 5)
    out.append(("D", ref(P3B, "Die größte Kürzungszahl finden"),
                kurz_zahl("Mit welcher Zahl kannst du 48/80 in einem Schritt vollständig kürzen?", g, s,
                          wort=["mit", "durch", ":"],
                          info="48 = 16 · 3 und 80 = 16 · 5. Die größte gemeinsame Zahl ist 16: 48/80 = 3/5.")))
    return out


# ------------------------------------------------------------------ Teil E: Vergleichen

def teil_e():
    s = abschnitt("E")
    out = []
    paare = [("5/9", "7/9"), ("3/5", "3/8"), ("4/7", "3/5"), ("10/15", "6/9")]
    zeichen_ = [zeichen(a, b) for a, b in paare]
    assert zeichen_ == ["<", ">", "<", "="]
    text = "\n".join(f"{'abcd'[i]}) {a} {{{{{z}}}}} {b}" for i, ((a, b), z) in enumerate(zip(paare, zeichen_)))
    out.append(("E", [ref(P4A, "Gleicher Nenner: Zähler vergleichen"), ref(P4A, "Gleicher Zähler: Nenner vergleichen"), ref(P4B, "Ungleichnamige Brüche vergleichen")],
                luecke("Setze <, > oder = ein.", text, s,
                       info="a) gleicher Nenner: 5 < 7. b) gleicher Zähler: Fünftel sind größer als Achtel. c) Hauptnenner 35: 20/35 < 21/35. d) beide gekürzt 2/3.")))
    folge = ["2/3", "3/4", "7/9", "5/6"]
    assert hauptnenner(3, 4, 9, 6) == 36
    assert sorted(folge, key=wert) == folge and len({wert(x) for x in folge}) == 4
    out.append(("E", [ref(P4B, "Gleichnamig machen mit dem Hauptnenner"), ref(P4B, "Mehrere Brüche ordnen")],
                mit_punkten(reihenfolge("Ordne die Brüche der Größe nach. Beginne mit dem kleinsten Bruch.", folge, s,
                                        info="Hauptnenner 36: 2/3 = 24/36, 3/4 = 27/36, 7/9 = 28/36, 5/6 = 30/36. Also 24/36 < 27/36 < 28/36 < 30/36."), 2)))
    emma, paul = Fraction(12, 20), Fraction(14, 25)
    assert emma > paul and emma == Fraction(60, 100) and paul == Fraction(56, 100)
    out.append(("E", ref(P4B, "Vergleichen in Sachaufgaben"),
                mc("Beim Basketball trifft Emma 12-mal bei 20 Würfen. Paul trifft 14-mal bei 25 Würfen. Wer hat die bessere Trefferquote?",
                   "Emma", ["Paul", "Beide sind gleich gut."], s,
                   info="Emma: 12/20 = 60/100. Paul: 14/25 = 56/100. 60/100 > 56/100, also hat Emma die bessere Trefferquote. Paul hat mehr Treffer, aber auch mehr Würfe.")))
    return out


# ------------------------------------------------------------------ Teil F: Addieren und Subtrahieren

def teil_f():
    s = abschnitt("F")
    out = []
    a, b = Fraction(7, 15) + Fraction(2, 15), Fraction(11, 14) - Fraction(3, 14)
    assert a == Fraction(3, 5) and b == Fraction(4, 7)
    out.append(("F", [ref(P5A, "Gleichnamige Brüche addieren"), ref(P6A, "Gleichnamige Brüche subtrahieren")],
                luecke("Berechne. Kürze das Ergebnis vollständig.",
                       f"a) 7/15 + 2/15 = {LW(a)}\nb) 11/14 − 3/14 = {LW(b)}", s, wortbank=False,
                       info="a) 7/15 + 2/15 = 9/15 = 3/5 (durch 3 gekürzt). b) 11/14 − 3/14 = 8/14 = 4/7 (durch 2 gekürzt). Der Nenner bleibt beim Rechnen gleich.")))
    a, b = Fraction(3, 4) + Fraction(1, 6), Fraction(9, 10) - Fraction(3, 4)
    assert a == Fraction(11, 12) and b == Fraction(3, 20) and hauptnenner(4, 6) == 12 and hauptnenner(10, 4) == 20
    out.append(("F", [ref(P5A, "Ungleichnamige Brüche addieren"), ref(P6A, "Ungleichnamige Brüche subtrahieren")],
                luecke("Berechne. Mache zuerst gleichnamig. Kürze das Ergebnis vollständig.",
                       f"a) 3/4 + 1/6 = {LW(a)}\nb) 9/10 − 3/4 = {LW(b)}", s, wortbank=False,
                       info="a) Hauptnenner 12: 9/12 + 2/12 = 11/12. b) Hauptnenner 20: 18/20 − 15/20 = 3/20.")))
    s1 = wert("2 5/6") + wert("1 3/4")
    d = wert("7 1/6") - wert("3 3/4")
    assert s1 == 4 + Fraction(7, 12) and d == 3 + Fraction(5, 12)
    out.append(("F", [ref(P5B, "Gemischte Zahlen addieren"), ref(P5B, "Wenn der Bruchteil größer als 1 wird"),
                      ref(P6B, "Wenn der Bruchteil nicht reicht: ein Ganzes umwandeln")],
                luecke("Berechne. Schreibe das Ergebnis als gemischte Zahl mit vollständig gekürztem Bruch.",
                       f"a) 2 5/6 + 1 3/4 = {LW(s1)}\nb) 7 1/6 − 3 3/4 = {LW(d)}", s, wortbank=False,
                       tipp="Reicht der Bruchteil nicht? Dann wandle ein Ganzes um.",
                       info="a) 2 + 1 = 3 und 10/12 + 9/12 = 19/12 = 1 7/12, zusammen 4 7/12. "
                            "b) 7 2/12 − 3 9/12: ein Ganzes umwandeln, 6 14/12 − 3 9/12 = 3 5/12.")))
    assert Fraction(3, 5) + Fraction(1, 4) == Fraction(17, 20) and Fraction(4, 9) != Fraction(17, 20)
    assert erweitert(3, 5, 4) == (12, 20) and erweitert(1, 4, 5) == (5, 20)
    out.append(("F", [ref(P5A, "Typische Fehler beim Addieren"), ref(P5A, "Ungleichnamige Brüche addieren")],
                frei("Ben rechnet: 3/5 + 1/4 = 4/9. Erkläre Bens Fehler und rechne richtig.",
                     "Ben hat die Zähler addiert und auch die Nenner addiert. Das ist falsch: Die Zähler darf man nur addieren, wenn die Nenner gleich sind. "
                     "Die Nenner addiert man nie. Richtig: Hauptnenner 20, 3/5 = 12/20 und 1/4 = 5/20, also 12/20 + 5/20 = 17/20.",
                     ["Fehler erkannt: Ben hat die Nenner addiert (oder: nicht gleichnamig gemacht).",
                      "Richtig gerechnet: 12/20 + 5/20 = 17/20."], 2, s)))
    return out


# ------------------------------------------------------------------ Bauen

# Zahlenpaare, die auch in Übungspaketen vorkommen dürfen (keine gleiche Rechnung, nur gleiche Brüche nebeneinander)
ERLAUBT = set()


def aufgaben_mit_meta():
    out = []
    for f in (teil_a, teil_b, teil_c, teil_d, teil_e, teil_f):
        out += f()
    return out


def build(pakete=None):
    byid = {p["id"]: p for p in (pakete or [])}

    def titel_da(paket_id, titel):
        return paket_id in byid and any(s["titel"] == titel for s in byid[paket_id].get("lernblatt", []))

    metas = list(aufgaben_mit_meta())
    if pakete:
        # keine Rechnung aus einem Übungspaket (Aufgabe oder Lernblatt-Beispiel) wiederholen
        uebung = [q for q in pakete if q["id"] not in (ID, "mathe-crashkurs")]
        doppelt = [x for x in gleiche_rechnungen([t for _, _, t in metas], uebung) if tuple(x[3]) not in ERLAUBT]
        assert not doppelt, "Probearbeit wiederholt Rechnungen aus Übungspaketen:\n" + "\n".join(map(str, doppelt))
    A = []
    summen = {}
    for n, (k, lesen, t) in enumerate(metas, 1):
        assert t["abschnitt"].startswith(f"Teil {k} "), (k, t["abschnitt"])
        pt = punkte_von(t)
        summen[k] = summen.get(k, 0) + pt
        t["frage"] = f"Aufgabe {n}: {t['frage']}" + (f" ({pt} Punkte)" if pt > 1 else " (1 Punkt)")
        if pakete is not None:
            for r in (lesen if isinstance(lesen, list) else [lesen]):
                assert titel_da(r["paket"], r["titel"]), f"Verweis ins Leere: {r}"
        t["lesen"] = lesen
        A.append(t)
    assert summen == {k: v[1] for k, v in TEILE.items()}, summen
    assert sum(summen.values()) == GESAMT == sum(punkte_von(t) for t in A)
    teile_txt = ", ".join(f"{k} {TEILE[k][0]} {TEILE[k][1]}" for k in TEILE)
    p = pack_arbeit(ID, "Mathe Klasse 6: Probearbeit (Brüche)",
                    f"Eigene Probearbeit mit {GESAMT} Punkten in sechs Teilen ({teile_txt}), {DAUER} Minuten mit Timer, ohne Taschenrechner, Buch und Heft zu. "
                    "Alle Aufgaben sind neu. Wo Punkte fehlen, geh in das passende Übungspaket zurück.",
                    None, A,
                    hinweis="Das ist nicht die echte Klassenarbeit, sondern eine eigene Probearbeit unter Prüfungsbedingungen. Aufbau, Punkte und Zeit der echten Arbeit sind nicht bekannt, "
                            "deshalb sind sie hier selbst festgelegt (Themen wie auf dem Lernzettel). Rechne auf einem Schmierblatt mit und tippe nur die Ergebnisse ein: "
                            "Brüche in zwei Felder (Zähler, Nenner), gemischte Zahlen in drei Felder. Vergleiche erst am Ende mit den Lösungen. "
                            "Die Begründung in Teil F bewertest du mit einem Elternteil nach den Kriterien. Welche Note es für welche Punktzahl gibt, bestimmt die Lehrerin oder der Lehrer.")
    p["ueben"] = False   # nur Probearbeit, kein Üben
    return p


if __name__ == "__main__":
    p = build()
    print(p["id"], len(p["aufgaben"]), "Aufgaben", sum(punkte_von(t) for t in p["aufgaben"]), "Punkte")
