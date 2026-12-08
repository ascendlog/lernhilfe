"""Mathe Teil 2b: Gemischte Zahlen umwandeln und kürzen (Mathearbeit 15.12.2026).
Gemischte Zahlen in unechte Brüche umwandeln (mit Worten und mit der Rechnung Ganze · Nenner + Zähler), umwandeln und vollständig kürzen,
wie viel fehlt zum nächsten Ganzen, Hin- und Rückweg, Fehler finden.
Alle Zahlen im Code berechnet und mit assert geprüft. Namen erfunden."""
import re

from mathe_lib import *   # noqa: F401,F403

ID = "mathe-2b-gemischte-zahlen-umwandeln"
TITEL = "Mathe Teil 2b: Gemischte Zahlen umwandeln und kürzen"
BESCHREIBUNG = ("Gemischte Zahlen in unechte Brüche umwandeln und umgekehrt, dabei vollständig kürzen. "
                "Dazu: Wie viel fehlt bis zum nächsten Ganzen? Und typische Fehler finden.")
HINWEIS = ("Brüche tippst du in zwei Felder: erst den Zähler, dann den Nenner. Gemischte Zahlen tippst du in drei Felder: Ganze, Zähler, Nenner. "
           "Steht „vollständig gekürzt“ in der Aufgabe, kürze so weit wie möglich. "
           "Alle Aufgaben und Namen sind selbst ausgedacht. Rechnet ihr im Heft einen anderen Weg, gilt der Weg aus dem Heft.")

T_UMW = "Gemischte Zahlen in unechte Brüche umwandeln"
T_KUERZ = "Umwandeln und kürzen"
T_FEHLT = "Wie viel fehlt zum nächsten Ganzen?"
T_FEHLER = "Typische Fehler"

A = "A – Gemischte Zahlen in unechte Brüche"
B = "B – Umwandeln und kürzen"
C = "C – Wie viel fehlt zum nächsten Ganzen?"
D = "D – Hin und zurück, Fehler finden"
E = "E – Klassenarbeits-Mix"

# Nennerwörter: (Nominativ, Dativ Plural)
WORT = {3: ("Drittel", "Dritteln"), 4: ("Viertel", "Vierteln"), 5: ("Fünftel", "Fünfteln"), 6: ("Sechstel", "Sechsteln"),
        7: ("Siebtel", "Siebteln"), 8: ("Achtel", "Achteln"), 9: ("Neuntel", "Neunteln"), 10: ("Zehntel", "Zehnteln"),
        12: ("Zwölftel", "Zwölfteln")}


ZAHLWORT = {2: "Zwei", 3: "Drei", 4: "Vier", 5: "Fünf"}


# ---------------------------------------------------------------- Helfer (nur in diesem Modul)

def unecht(g, z, n):
    """Gemischte Zahl g z/n (Bruchteil echt, darf ungekürzt sein) -> Zähler des unechten Bruchs mit demselben Nenner."""
    assert g >= 1 and 0 < z < n, (g, z, n)
    u = g * n + z
    assert Fraction(u, n) == g + Fraction(z, n)
    return u


def weg(g, z, n):
    """Rechenweg für info: '3 · 5 + 2 = 17, also 3 2/5 = 17/5'."""
    u = unecht(g, z, n)
    return f"{g} · {n} + {z} = {u}, also {g} {z}/{n} = {u}/{n}"


def zerlege(z, n):
    """Unechter Bruch -> (Ganze, Rest) mit Prüfung."""
    assert z > n >= 2, (z, n)
    g, r = divmod(z, n)
    assert g * n + r == z and 0 <= r < n
    return g, r


def voll(z, n):
    """Vollständig gekürzt: (Zähler, Nenner, Kürzungszahl)."""
    k = ggt(z, n)
    return z // k, n // k, k


def fehlt(g, z, n):
    """Was fehlt von g z/n bis zum nächsten Ganzen (g + 1): als Fraction (gekürzt) und als (Zähler, Nenner) ungekürzt."""
    assert 0 < z < n
    f = (g + 1) - (g + Fraction(z, n))
    assert f == Fraction(n - z, n)
    return f, (n - z, n)


def LB(f):
    """Lücken für einen Bruch als unechter Bruch (immer zwei Felder), vollständig gekürzt."""
    return LW(Fraction(f), "bruch")


def abc(i):
    return "abcdef"[i] + ")"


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
    Fehler, wenn eine gemischte Zahl g z/n und der Bruch (g z)/n (Ziffern nebeneinander) mit anderem Wert zusammen vorkommen."""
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
    # Abschnitt 1: gemischte Zahl -> unechter Bruch, zwei Wege
    g, z, n = 3, 2, 5
    u = unecht(g, z, n)
    assert (g * n, u) == (15, 17) and zerlege(u, n) == (g, z)
    s1 = lb(T_UMW,
            f"Eine gemischte Zahl wie {g} {z}/{n} kannst du auch als **unechten Bruch** schreiben. "
            f"{g} {z}/{n} liest man „drei zwei Fünftel“ und meint {g} + {z}/{n}.\n\n"
            f"**Weg 1: mit Worten.** Ein Ganzes sind {n} {WORT[n][0]}. {g} Ganze sind also {g * n} {WORT[n][0]}. "
            f"Dazu kommen {z} {WORT[n][0]}. Zusammen sind das {u} {WORT[n][0]}: {g} {z}/{n} = {u}/{n}.\n\n"
            "**Weg 2: mit einer Rechnung.**\n\n"
            f"- Ganze mal Nenner: {g} · {n} = {g * n}\n"
            f"- plus Zähler: {g * n} + {z} = {u}\n"
            f"- Der **Nenner** {n} bleibt.\n\n"
            f"Beide Wege führen zum selben Ergebnis: {g} {z}/{n} = {u}/{n}. Weg 2 ist nur kürzer aufgeschrieben.\n\n"
            f"**Probe:** {u} : {n} = {g} Rest {z}. Du kommst wieder bei {g} {z}/{n} an.",
            merke="Gemischte Zahl in unechten Bruch: Ganze mal Nenner plus Zähler, der Nenner bleibt.",
            bild=svg_rechnung([[(g, z, n), "=", (g * n, n), "+", (z, n), "=", (u, n)],
                               [(g, z, n), "=", (f"{g} · {n} + {z}", n), "=", (u, n)]]),
            bildAlt="Zwei Rechenwege untereinander: 3 2/5 = 15/5 + 2/5 = 17/5 und 3 2/5 = (3 · 5 + 2)/5 = 17/5.")

    # Abschnitt 2: umwandeln und kürzen (Beispiele aus dem Faktenblatt)
    g, z, n = 2, 6, 8
    zk, nk, k = voll(z, n)
    assert (zk, nk, k) == (3, 4, 2)
    u_ungek = unecht(g, z, n)
    u = unecht(g, zk, nk)
    assert (u_ungek, u) == (22, 11) and Fraction(u_ungek, n) == Fraction(u, nk)
    zb, nb = 30, 12
    zb1, nb1, kb = voll(zb, nb)
    gb, rb = zerlege(zb, nb)
    rb1, nb2, kb2 = voll(rb, nb)
    assert (zb1, nb1, kb) == (5, 2, 6) and (gb, rb) == (2, 6) and (rb1, nb2) == (1, 2) and Fraction(zb, nb) == gb + Fraction(rb1, nb2)
    s2 = lb(T_KUERZ,
            "Oft kann man den Bruchteil noch **kürzen**. Bei einer gemischten Zahl kürzt du nur den Bruchteil. Die Ganzen bleiben gleich.\n\n"
            f"Beispiel: {g} {z}/{n}. Der Bruchteil {z}/{n} lässt sich durch {k} kürzen: {z}/{n} = {zk}/{nk}. Also {g} {z}/{n} = {g} {zk}/{nk}. "
            f"Als unechter Bruch: {g} · {nk} + {zk} = {u}, also {u}/{nk}.\n\n"
            f"Du kannst auch erst umwandeln und dann kürzen: {g} {z}/{n} = {u_ungek}/{n} = {u}/{nk}. Das Ergebnis ist dasselbe.\n\n"
            f"**Unechter Bruch in gemischte Zahl, mit Kürzen.** Beispiel: {zb}/{nb}\n\n"
            f"- Weg 1: erst kürzen, dann umwandeln: {zb}/{nb} = {zb1}/{nb1} = {gb} {rb1}/{nb2}\n"
            f"- Weg 2: erst umwandeln, dann kürzen: {zb}/{nb} = {gb} {rb}/{nb} = {gb} {rb1}/{nb2}\n\n"
            "Steht in der Aufgabe „vollständig gekürzt“, prüfst du am Ende: Haben Zähler und Nenner noch einen gemeinsamen Teiler? "
            "Dann kürzt du weiter.",
            merke="Bei gemischten Zahlen kürzt du nur den Bruchteil, die Ganzen bleiben.",
            bild=svg_rechnung([[(g, z, n), "=", (g, zk, nk), "=", (u, nk)], [(zb, nb), "=", (zb1, nb1), "=", (gb, rb1, nb2)]]),
            bildAlt="Zwei Rechnungen untereinander: 2 6/8 = 2 3/4 = 11/4 und 30/12 = 5/2 = 2 1/2.")

    # Abschnitt 3: wie viel fehlt
    g, z, n = 2, 3, 8
    f, (fz, fn) = fehlt(g, z, n)
    assert (fz, fn) == (5, 8)
    zu, nu = 11, 4
    gu, ru = zerlege(zu, nu)
    fu, _ = fehlt(gu, ru, nu)
    assert (gu, ru) == (2, 3) and fu == Fraction(1, 4) and Fraction((gu + 1) * nu - zu, nu) == fu
    gk, zk, nk = 1, 4, 6
    fk, (fkz, fkn) = fehlt(gk, zk, nk)
    assert (fkz, fkn) == (2, 6) and fk == Fraction(1, 3)
    s3 = lb(T_FEHLT,
            f"Bei {g} {z}/{n} hast du {g} Ganze und {z} {WORT[n][0]}. Bis zur {g + 1} fehlt noch ein Stück. Wie groß ist es?\n\n"
            f"Ein Ganzes sind {n} {WORT[n][0]}. Du hast {z} {WORT[n][0]}, also fehlen {n} − {z} = {fz} {WORT[n][0]}. "
            f"Bei {g} {z}/{n} fehlen {fz}/{fn} bis zur {g + 1}.\n\n"
            "**Regel:** Der Nenner bleibt. Der fehlende Zähler ist Nenner minus Zähler.\n\n"
            f"**Bei unechten Brüchen** wandelst du zuerst um: {zu}/{nu} = {gu} {ru}/{nu}. Bis zur {gu + 1} fehlt {T(fu)}. "
            f"Du kannst auch so rechnen: {gu + 1} = {(gu + 1) * nu}/{nu}, und von {zu}/{nu} bis {(gu + 1) * nu}/{nu} fehlt {T(fu)}.\n\n"
            f"**Mit Kürzen:** Bei {gk} {zk}/{nk} fehlen {fkz}/{fkn} bis zur {gk + 1}. Vollständig gekürzt sind das {T(fk)}.\n\n"
            f"Im Bild siehst du {g} {z}/{n} Pizzen. Die weißen Stücke fehlen noch bis zur dritten ganzen Pizza.",
            merke="Der Nenner bleibt gleich. Den fehlenden Zähler findest du mit Nenner minus Zähler.",
            bild=svg_kreise([(n, n), (n, n), (n, z)]),
            bildAlt="Drei gleich große Kreise, jeder in 8 gleich große Stücke geteilt. Zwei sind ganz gefärbt. "
                    "Beim dritten sind 3 von 8 Stücken gefärbt und 5 weiß: 2 3/8, es fehlen 5/8.")

    # Abschnitt 4: typische Fehler
    g1, z1, n1 = 2, 5, 7
    assert unecht(g1, z1, n1) == 19 and g1 * z1 + n1 == 17
    g2, z2, n2 = 5, 1, 3
    assert unecht(g2, z2, n2) == 16
    assert Fraction(4, 8) == Fraction(1, 2) and 6 + Fraction(4, 8) != 3 + Fraction(2, 4)
    zz, nz = 36, 8
    gz, rz = zerlege(zz, nz)
    assert (gz, rz) == (4, 4) and Fraction(rz, nz) == Fraction(1, 2)
    s4 = lb(T_FEHLER,
            "Diese Fehler passieren oft. Wenn du sie kennst, passieren sie dir nicht.\n\n"
            f"- **Ganze mal Zähler statt mal Nenner:** Bei {g1} {z1}/{n1} ist {g1} · {z1} + {n1} = {g1 * z1 + n1} falsch. "
            f"Richtig: {g1} · {n1} + {z1} = {unecht(g1, z1, n1)}, also {unecht(g1, z1, n1)}/{n1}.\n"
            f"- **Nenner verändert:** Der Nenner bleibt beim Umwandeln gleich. {g2} {z2}/{n2} = {unecht(g2, z2, n2)}/{n2}, nicht {unecht(g2, z2, n2)}/{n2 * n2}.\n"
            "- **Ganze mitgekürzt:** Bei 6 4/8 alles durch 2 zu teilen (3 2/4) ist falsch. Nur der Bruchteil wird gekürzt: 6 4/8 = 6 1/2.\n"
            f"- **Nicht vollständig gekürzt:** {zz}/{nz} = {gz} {rz}/{nz} ist noch nicht fertig. {rz}/{nz} = 1/2, also {gz} 1/2.\n\n"
            "Mache immer die **Probe**: Wandle dein Ergebnis zurück. Kommst du bei der Zahl vom Anfang an, stimmt es.",
            merke="Die Ganzen werden mit dem Nenner malgenommen und beim Kürzen nie mitgekürzt.")
    return [s1, s2, s3, s4]


# ---------------------------------------------------------------- Block A: Gemischte Zahlen in unechte Brüche

def block_a():
    t = []
    # A1 mit Worten
    g, z, n = 4, 2, 5
    u = unecht(g, z, n)
    t.append(luecke(f"Wandle {g} {z}/{n} in einen unechten Bruch um. Ergänze.",
                    f"{g} Ganze sind {L(g * n)} {WORT[n][0]}.\nDazu kommen {L(z)} {WORT[n][0]}.\n{g} {z}/{n} = {LB(Fraction(u, n))}", A,
                    wortbank=False, tipp=f"Ein Ganzes sind {n} {WORT[n][0]}.",
                    info=f"Ein Ganzes sind {n} {WORT[n][0]}. {g} Ganze sind {g} · {n} = {g * n} {WORT[n][0]}. "
                         f"Dazu {z} {WORT[n][0]}: {g * n} + {z} = {u}. Also {g} {z}/{n} = {u}/{n}."))
    # A2 mit Rechnung
    g, z, n = 2, 3, 7
    u = unecht(g, z, n)
    t.append(luecke("Rechne: Ganze mal Nenner plus Zähler. Der Nenner bleibt.",
                    f"{g} · {n} + {z} = {L(u)}\n{g} {z}/{n} = {LB(Fraction(u, n))}", A, wortbank=False,
                    info=f"{g} · {n} = {g * n} und {g * n} + {z} = {u}. Der Nenner {n} bleibt: {g} {z}/{n} = {u}/{n}."))
    # A3 drei Zahlen
    items = [(1, 3, 4), (3, 3, 7), (5, 1, 6)]
    t.append(luecke("Schreibe als unechten Bruch.",
                    "\n".join(f"{abc(i)} {g} {z}/{n} = {LB(Fraction(unecht(g, z, n), n))}" for i, (g, z, n) in enumerate(items)), A,
                    wortbank=False, info="Ganze mal Nenner plus Zähler, der Nenner bleibt. " + " ".join(weg(*x) + "." for x in items)))
    # A4 Nenner 10, 12, 100
    items = [(2, 7, 10), (4, 5, 12), (1, 9, 100)]
    for g, z, n in items:
        assert ggt(z, n) == 1
    t.append(luecke("Schreibe als unechten Bruch.",
                    "\n".join(f"{abc(i)} {g} {z}/{n} = {LB(Fraction(unecht(g, z, n), n))}" for i, (g, z, n) in enumerate(items)), A,
                    wortbank=False, tipp="Auch bei großen Nennern gilt: Ganze mal Nenner plus Zähler.",
                    info=" ".join(weg(*x) + "." for x in items)))
    # A5 mc mit typischen Fehlern
    g, z, n = 4, 1, 6
    u = unecht(g, z, n)
    falsch = [f"{g + z + n}/{n}", f"{g * n}/{n}", f"{g + z}/{n}"]
    mc_falsch_pruefen(Fraction(u, n), falsch)
    t.append(mc(f"Welcher unechte Bruch ist gleich {g} {z}/{n}?", f"{u}/{n}", falsch, A,
                info=f"{weg(g, z, n)}. Bei {g * n}/{n} fehlt der Zähler {z}. {g + z + n}/{n} und {g + z}/{n} entstehen, wenn man nur addiert."))
    # A6 zuordnen (alle mit Nenner 3)
    lefts = [(1, 2, 3), (2, 1, 3), (2, 2, 3), (3, 1, 3)]
    paare = [(f"{g} {z}/{n}", f"{unecht(g, z, n)}/{n}") for g, z, n in lefts]
    assert len({wert(b) for _, b in paare}) == len(paare)
    extra = ["4/3"]
    assert all(wert(x) != wert(a) for x in extra for a, _ in paare)
    t.append(zuordnen("Ordne jeder gemischten Zahl den passenden unechten Bruch zu.", paare, A, extra=extra,
                      tipp="Ein Ganzes sind 3 Drittel.",
                      info=" ".join(weg(*x) + "." for x in lefts) + " 4/3 passt zu keiner Zahl, denn 4/3 = 1 1/3."))
    # A7 wie viele Sechstel
    k, n = 5, 6
    t.append(kurz_zahl(f"Wie viele {WORT[n][0]} sind {k} Ganze?", k * n, A, einheit=WORT[n][0],
                       info=f"Ein Ganzes sind {n} {WORT[n][0]}. {k} Ganze sind {k} · {n} = {k * n} {WORT[n][0]}."))
    # A8 Reihenfolge
    g, z, n = 3, 4, 9
    u = unecht(g, z, n)
    t.append(reihenfolge(f"So wandelst du {g} {z}/{n} in einen unechten Bruch um. Bringe die Schritte in die richtige Reihenfolge.",
                         [f"Nenner ansehen: {n} {WORT[n][0]} sind ein Ganzes.", f"{g} Ganze sind {g} · {n} = {g * n} {WORT[n][0]}.",
                          f"Dazu {z} {WORT[n][0]}: {g * n} + {z} = {u} {WORT[n][0]}.", f"Ergebnis: {g} {z}/{n} = {u}/{n}"], A,
                         info=f"Zuerst schaust du auf den Nenner. Dann rechnest du die Ganzen in {WORT[n][0]} um ({g * n}). "
                              f"Dann zählst du den Zähler dazu ({u}). Der Nenner bleibt: {u}/{n}."))
    # A9 tf wahr
    g, z, n = 2, 3, 5
    t.append(tf(f"Beim Umwandeln von {g} {z}/{n} in einen unechten Bruch bleibt der Nenner {n}.", True, A,
                info=f"Richtig. Der Nenner sagt, in welche Teile das Ganze geteilt ist. Das ändert sich nicht. {weg(g, z, n)}."))
    # A10 Bild
    g, z, n = 3, 3, 5
    u = unecht(g, z, n)
    t.append(luecke("Jeder Kreis ist ein Ganzes. Lies den gefärbten Anteil als gemischte Zahl ab. Schreibe ihn dann als unechten Bruch.",
                    f"Gemischte Zahl: {L(g, z, n)}\nUnechter Bruch: {LB(Fraction(u, n))}", A, wortbank=False,
                    bild=svg_kreise([(n, n)] * g + [(n, z)]),
                    bildAlt=f"{ZAHLWORT[g + 1]} gleich große Kreise, jeder in {n} gleich große Stücke geteilt. Wie viele Stücke gefärbt sind, siehst du im Bild.",
                    info=f"{g} Kreise sind ganz gefärbt, beim letzten {z} von {n} Stücken: {g} {z}/{n}. "
                         f"Alle gefärbten Stücke zusammen: {g} · {n} + {z} = {u}, also {u}/{n}."))
    return t


# ---------------------------------------------------------------- Block B: Umwandeln und kürzen

def block_b():
    t = []
    # B1 nur den Bruchteil kürzen
    items = [(3, 4, 6), (5, 6, 10), (4, 4, 16)]
    zeilen, infos = [], []
    for i, (g, z, n) in enumerate(items):
        zk, nk, k = voll(z, n)
        assert k > 1
        zeilen.append(f"{abc(i)} {g} {z}/{n} = {g} {L(zk, nk)}")
        infos.append(f"{z}/{n} durch {k} gekürzt ist {zk}/{nk}, also {g} {z}/{n} = {g} {zk}/{nk}.")
    t.append(luecke("Kürze den Bruchteil vollständig. Die Ganzen bleiben gleich.", "\n".join(zeilen), B, wortbank=False,
                    info="Nur der Bruchteil wird gekürzt. " + " ".join(infos)))
    # B2 erst kürzen, dann umwandeln
    g, z, n = 2, 4, 10
    zk, nk, k = voll(z, n)
    u = unecht(g, zk, nk)
    assert Fraction(u, nk) == g + Fraction(z, n)
    t.append(luecke(f"Kürze zuerst den Bruchteil vollständig. Schreibe dann als unechten Bruch.",
                    f"{g} {z}/{n} = {g} {L(zk, nk)} = {LB(Fraction(u, nk))}", B, wortbank=False,
                    info=f"{z}/{n} durch {k} gekürzt ist {zk}/{nk}. Also {g} {z}/{n} = {g} {zk}/{nk}. Dann {weg(g, zk, nk)}."))
    # B3 unechter Bruch, vollständig gekürzt
    items = [(1, 6, 9), (2, 9, 15), (3, 10, 12)]
    zeilen, infos = [], []
    for i, (g, z, n) in enumerate(items):
        zk, nk, k = voll(z, n)
        u = unecht(g, zk, nk)
        assert Fraction(u, nk) == g + Fraction(z, n) and ggt(u, nk) == 1
        zeilen.append(f"{abc(i)} {g} {z}/{n} = {LB(Fraction(u, nk))}")
        infos.append(f"{g} {z}/{n} = {g} {zk}/{nk} = {u}/{nk}.")
    t.append(luecke("Schreibe als unechten Bruch, vollständig gekürzt.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Kürze zuerst den Bruchteil. Dann wandelst du um.",
                    info="Erst den Bruchteil kürzen, dann Ganze mal Nenner plus Zähler. " + " ".join(infos)))
    # B4 gemischte Zahl, vollständig gekürzt
    items = [(20, 6), (26, 8), (45, 10)]
    zeilen, infos = [], []
    for i, (z, n) in enumerate(items):
        g, r = zerlege(z, n)
        rk, nk, k = voll(r, n)
        assert k > 1 and Fraction(z, n) == g + Fraction(rk, nk)
        zeilen.append(f"{abc(i)} {z}/{n} = {LW(Fraction(z, n))}")
        infos.append(f"{z} : {n} = {g} Rest {r}, also {g} {r}/{n} = {g} {rk}/{nk}.")
    t.append(luecke("Schreibe als gemischte Zahl. Kürze vollständig.", "\n".join(zeilen), B, wortbank=False,
                    info=" ".join(infos)))
    # B5 zwei Wege
    z, n = 44, 8
    z1, n1, k1 = voll(z, n)
    g, r = zerlege(z, n)
    rk, nk, k2 = voll(r, n)
    g1, r1 = zerlege(z1, n1)
    assert (g1, r1, n1) == (g, rk, nk) and Fraction(z, n) == g + Fraction(rk, nk)
    t.append(luecke(f"Wandle {z}/{n} auf zwei Wegen in eine gemischte Zahl um. Kürze vollständig.",
                    f"Weg 1: erst vollständig kürzen, dann umwandeln\n{z}/{n} = {L(z1, n1)} = {L(g1, r1, n1)}\n"
                    f"Weg 2: erst umwandeln, dann vollständig kürzen\n{z}/{n} = {L(g)} {L(r)}/{n} = {L(g, rk, nk)}", B, wortbank=False,
                    tipp="Bei Weg 2 rechnest du zuerst Zähler durch Nenner mit Rest.",
                    info=f"Weg 1: {z}/{n} durch {k1} gekürzt ist {z1}/{n1}. {z1} : {n1} = {g1} Rest {r1}, also {g1} {r1}/{n1}. "
                         f"Weg 2: {z} : {n} = {g} Rest {r}, also {g} {r}/{n}. {r}/{n} durch {k2} gekürzt ist {rk}/{nk}. "
                         f"Beide Wege ergeben {g} {rk}/{nk}."))
    # B6 mc mit typischen Fehlern
    z, n = 34, 4
    g, r = zerlege(z, n)
    rk, nk, k = voll(r, n)
    richtig = GT(g, rk, nk)
    falsch = [GT(g, rk, n), GT(g - 1, rk, nk), GT(g // k, rk, nk)]
    mc_falsch_pruefen(Fraction(z, n), falsch)
    t.append(mc(f"Welche gemischte Zahl ist gleich {z}/{n}? Der Bruchteil ist vollständig gekürzt.", richtig, falsch, B,
                info=f"{z} : {n} = {g} Rest {r}, also {g} {r}/{n}. Gekürzt: {r}/{n} = {rk}/{nk}. Ergebnis {richtig}. "
                     f"{GT(g, rk, n)} entsteht, wenn man nur den Zähler kürzt. {GT(g // k, rk, nk)} entsteht, wenn man die Ganzen mitkürzt."))
    # B7 tf falsch
    g, z, n = 2, 4, 6
    zk, nk, k = voll(z, n)
    t.append(tf("Beim Kürzen einer gemischten Zahl kürzt man auch die Ganzen.", False, B,
                info=f"Falsch. Nur der Bruchteil wird gekürzt. Die Ganzen bleiben gleich: {g} {z}/{n} = {g} {zk}/{nk}."))
    # B8 Bild ablesen, kürzen, umwandeln
    g, z, n = 2, 2, 8
    zk, nk, k = voll(z, n)
    u = unecht(g, zk, nk)
    t.append(luecke("Jeder Kreis ist eine ganze Pizza. Lies den Anteil als gemischte Zahl ab. "
                    "Kürze dann vollständig. Schreibe zum Schluss als unechten Bruch.",
                    f"Abgelesen: {L(g)} {L(z)}/8\nGekürzt: {L(g, zk, nk)}\nAls unechter Bruch: {LB(Fraction(u, nk))}", B, wortbank=False,
                    bild=svg_kreise([(n, n)] * g + [(n, z)]),
                    bildAlt="Drei gleich große Kreise, jeder in 8 gleich große Stücke geteilt. Wie viele Stücke gefärbt sind, siehst du im Bild.",
                    info=f"Abgelesen: {g} {z}/{n}. Gekürzt durch {k}: {g} {zk}/{nk}. Als unechter Bruch: {g} · {nk} + {zk} = {u}, also {u}/{nk}."))
    # B9 größere Nenner
    items = [(5, 10, 25), (1, 25, 100)]
    zeilen, infos = [], []
    for i, (g, z, n) in enumerate(items):
        zk, nk, k = voll(z, n)
        u = unecht(g, zk, nk)
        zeilen.append(f"{abc(i)} {g} {z}/{n} = {LB(Fraction(u, nk))}")
        infos.append(f"{z}/{n} durch {k} gekürzt ist {zk}/{nk}. {g} · {nk} + {zk} = {u}, also {u}/{nk}.")
    t.append(luecke("Schreibe als unechten Bruch, vollständig gekürzt.", "\n".join(zeilen), B, wortbank=False,
                    tipp="Kürze zuerst den Bruchteil. Achte auf die Endziffern 0 und 5.",
                    info=" ".join(infos)))
    return t


# ---------------------------------------------------------------- Block C: Wie viel fehlt zum nächsten Ganzen?

def block_c():
    t = []
    # C1 Bild
    g, z, n = 2, 4, 5
    f, (fz, fn) = fehlt(g, z, n)
    t.append(luecke("Jeder Kreis ist eine ganze Pizza. Lies ab, wie viele Pizzen es sind. Wie viel fehlt bis zur nächsten ganzen Pizza?",
                    f"Es sind {L(g, z, n)} Pizzen.\nBis zur nächsten ganzen Pizza fehlen {L(fz)}/{fn}.", C, wortbank=False,
                    bild=svg_kreise([(n, n)] * g + [(n, z)]),
                    bildAlt="Drei gleich große Kreise, jeder in 5 gleich große Stücke geteilt. Wie viele Stücke gefärbt sind, siehst du im Bild.",
                    info=f"{g} Pizzen sind ganz, bei der dritten sind {z} von {n} Stücken da: {g} {z}/{n}. "
                         f"Es fehlen {n} − {z} = {fz} {'Stück' if fz == 1 else 'Stücke'}, also {fz}/{fn}."))
    # C2 Regel: Nenner minus Zähler
    items = [(2, 4, 7), (4, 1, 6), (1, 7, 10)]
    zeilen = []
    for i, (g, z, n) in enumerate(items):
        f, (fz, fn) = fehlt(g, z, n)
        zeilen.append(f"{abc(i)} Von {g} {z}/{n} bis {g + 1} fehlen {L(fz)}/{fn}.")
    t.append(luecke("Wie viel fehlt bis zum nächsten Ganzen? Der Nenner bleibt.", "\n".join(zeilen), C, wortbank=False,
                    info="Nenner minus Zähler: " + " ".join(f"{n} − {z} = {n - z}, also {n - z}/{n}." for g, z, n in items)))
    # C3 nächstes Ganzes finden
    items = [(5, 4, 9), (3, 8, 15)]
    zeilen = []
    for i, (g, z, n) in enumerate(items):
        f, (fz, fn) = fehlt(g, z, n)
        zeilen.append(f"{abc(i)} {g} {z}/{n}: Das nächste Ganze ist {L(g + 1)}. Bis dahin fehlen {L(fz)}/{fn}.")
    t.append(luecke("Welches ist das nächste Ganze? Wie viel fehlt bis dahin?", "\n".join(zeilen), C, wortbank=False,
                    info=" ".join(f"Nach {g} {z}/{n} kommt die {g + 1}. Es fehlen {n} − {z} = {n - z}, also {n - z}/{n}." for g, z, n in items)))
    # C4 unechter Bruch: erst umwandeln
    z, n = 29, 8
    g, r = zerlege(z, n)
    f, (fz, fn) = fehlt(g, r, n)
    assert Fraction((g + 1) * n - z, n) == f
    t.append(luecke(f"Wandle {z}/{n} zuerst in eine gemischte Zahl um. Wie viel fehlt dann bis zum nächsten Ganzen?",
                    f"{z}/{n} = {L(g, r, n)}\nBis zum nächsten Ganzen fehlen {L(fz)}/{fn}.", C, wortbank=False,
                    info=f"{z} : {n} = {g} Rest {r}, also {g} {r}/{n}. Bis {g + 1} fehlen {n} − {r} = {fz}, also {fz}/{fn}. "
                         f"Anders gerechnet: {g + 1} = {(g + 1) * n}/{n}, und {(g + 1) * n} − {z} = {fz}."))
    # C5 mc
    z, n = 17, 6
    g, r = zerlege(z, n)
    f, _ = fehlt(g, r, n)
    falsch = [f"{r}/{n}", f"{z - (g + 1)}/{n}", "1/3"]
    mc_falsch_pruefen(f, falsch)
    t.append(mc(f"Wie viel fehlt von {z}/{n} bis {g + 1}?", T(f), falsch, C,
                tipp=f"Schreibe {g + 1} als Bruch mit dem Nenner {n}.",
                info=f"{g + 1} = {(g + 1) * n}/{n}. Von {z}/{n} bis {(g + 1) * n}/{n} fehlt {T(f)}. "
                     f"Oder: {z}/{n} = {g} {r}/{n}, und bis {g + 1} fehlt {n - r}/{n}. {r}/{n} ist der Bruchteil, nicht das, was fehlt. "
                     f"{z - (g + 1)}/{n} entsteht, wenn man {g + 1} vom Zähler abzieht."))
    # C6 tf wahr
    g, z, n = 3, 2, 7
    f, (fz, fn) = fehlt(g, z, n)
    t.append(tf(f"Bei {g} {z}/{n} fehlen {fz}/{fn} bis zur {g + 1}.", True, C,
                info=f"Richtig. Ein Ganzes sind {n} {WORT[n][0]}. {n} − {z} = {fz}, also fehlen {fz}/{fn}."))
    # C7 Sachaufgabe Saft
    g, z, n = 1, 2, 5
    f, _ = fehlt(g, z, n)
    t.append(luecke(f"Lea hat {g} {z}/{n} Liter Saft. Sie möchte {g + 1} Liter haben. Wie viel fehlt? Kürze vollständig.",
                    f"Es fehlen {LW(f)} Liter.", C, wortbank=False,
                    info=f"Bis {g + 1} Liter fehlen {n} − {z} = {n - z} {WORT[n][0]} Liter, also {T(f)} Liter."))
    # C8 Sachaufgabe Lauf, mit Kürzen
    g, z, n = 4, 6, 10
    f, (fz, fn) = fehlt(g, z, n)
    assert f == Fraction(2, 5) and (fz, fn) == (4, 10)
    t.append(luecke(f"Tim ist schon {g} {z}/{n} km gelaufen. Wie viel fehlt bis {g + 1} km? Kürze vollständig.",
                    f"Es fehlen {LW(f)} km.", C, wortbank=False,
                    tipp="Rechne zuerst Nenner minus Zähler. Dann kürze.",
                    info=f"Es fehlen {n} − {z} = {fz} Zehntel, also {fz}/{fn} km. Gekürzt durch {fn // f.denominator}: {T(f)} km."))
    # C9 Sachaufgabe Zeit
    g, z, n = 1, 3, 4
    f, _ = fehlt(g, z, n)
    minuten = 60 * f
    assert minuten.denominator == 1 and minuten == 15
    t.append(luecke(f"Mia hat schon {g} {z}/{n} Stunden geübt. Sie will {g + 1} Stunden üben. Wie lange muss sie noch üben? "
                    "Kürze vollständig. Gib auch die Minuten an.",
                    f"Sie muss noch {LW(f)} h üben. Das sind {L(int(minuten))} min.", C, wortbank=False,
                    tipp="Eine Stunde hat 60 Minuten.",
                    info=f"Bis {g + 1} Stunden fehlen {n} − {z} = {n - z} {WORT[n][0]}, also {T(f)} h. Mia muss noch {T(f)} h üben. "
                         f"60 min : {n} = {int(minuten)} min."))
    # C10 frei: Regel formulieren
    t.append(frei("Formuliere eine Regel: Wie findest du schnell heraus, wie viel bis zum nächsten Ganzen fehlt? Nutze die Wörter Zähler und Nenner.",
                  "Der Nenner bleibt gleich. Den neuen Zähler bekomme ich, wenn ich Nenner minus Zähler rechne. "
                  "Beispiel: Bei 2 3/8 fehlen 8 − 3 = 5 Achtel bis zur 3, also 5/8.",
                  ["Der Nenner bleibt gleich.", "Neuer Zähler: Nenner minus Zähler (mit passendem Beispiel)."],
                  2, C))
    return t


# ---------------------------------------------------------------- Block D: Hin und zurück, Fehler finden

def block_d():
    t = []
    # D1 zuordnen: beide Richtungen
    paare = [("1 5/6", "11/6"), ("17/6", "2 5/6"), ("3 1/6", "19/6"), ("23/6", "3 5/6")]
    for a, b in paare:
        assert wert(a) == wert(b)
    assert len({wert(b) for _, b in paare}) == len(paare)
    extra = ["13/6"]
    assert all(wert(x) != wert(a) for x in extra for a, _ in paare)
    t.append(zuordnen("Ordne zu: Welche Zahl hat denselben Wert? Achte auf die Richtung.", paare, D, extra=extra,
                      tipp="Gemischte Zahl: Ganze mal Nenner plus Zähler. Unechter Bruch: Zähler durch Nenner mit Rest.",
                      info=f"{weg(1, 5, 6)}. 17 : 6 = 2 Rest 5, also 2 5/6. {weg(3, 1, 6)}. 23 : 6 = 3 Rest 5, also 3 5/6. "
                           "13/6 = 2 1/6 passt zu keiner Zahl."))
    # D2 hin und zurück
    (g1, z1, n1), (z2, n2) = (4, 2, 7), (39, 7)
    u1 = unecht(g1, z1, n1)
    g2, r2 = zerlege(z2, n2)
    assert ggt(z2, n2) == 1
    t.append(luecke("Wandle um. Achte auf die Richtung.",
                    f"a) {g1} {z1}/{n1} = {LB(Fraction(u1, n1))}\nb) {z2}/{n2} = {LW(Fraction(z2, n2))}", D, wortbank=False,
                    info=f"a) Gemischte Zahl in unechten Bruch: {weg(g1, z1, n1)}. "
                         f"b) Unechter Bruch in gemischte Zahl: {z2} : {n2} = {g2} Rest {r2}, also {g2} {r2}/{n2}."))
    # D3 Fehler: Ganze mal Zähler
    g, z, n = 4, 3, 8
    u = unecht(g, z, n)
    falsch_u = g * z + n
    assert falsch_u != u
    t.append(mc(f"Noah rechnet: {g} {z}/{n} → {g} · {z} + {n} = {falsch_u}, also {falsch_u}/{n}. Was hat er falsch gemacht?",
                "Er hat Ganze mal Zähler gerechnet statt mal Nenner.",
                ["Er hätte den Nenner auch verändern müssen.", "Er hätte alle drei Zahlen addieren müssen.", "Er hat alles richtig gemacht."], D,
                info=f"Richtig ist Ganze mal Nenner plus Zähler: {weg(g, z, n)}. Probe: {u} : {n} = {g} Rest {z}."))
    # D4 Fehler: Ganze mitgekürzt
    g, z, n = 8, 6, 10
    zk, nk, k = voll(z, n)
    assert g % k == 0
    t.append(mc(f"Sara kürzt {g} {z}/{n} und schreibt {g // k} {zk}/{nk}. Was ist falsch?",
                f"Sie hat auch die Ganzen durch {k} geteilt.",
                ["Sie hätte durch 3 kürzen müssen.", "Man darf gemischte Zahlen nie kürzen.", "Sie hat alles richtig gemacht."], D,
                info=f"Beim Kürzen bleiben die Ganzen gleich. Nur der Bruchteil wird gekürzt: {z}/{n} = {zk}/{nk}. "
                     f"Richtig ist {g} {z}/{n} = {g} {zk}/{nk}."))
    # D5 tf falsch: nicht vollständig gekürzt
    z, n = 40, 16
    g, r = zerlege(z, n)
    rk, nk, k = voll(r, n)
    assert k > 1
    t.append(tf(f"Die Aufgabe heißt: „Schreibe {z}/{n} als gemischte Zahl. Kürze vollständig.“ Max schreibt {g} {r}/{n}. Damit ist er fertig.",
                False, D,
                info=f"Falsch. {z} : {n} = {g} Rest {r}, das stimmt. Aber {r}/{n} kann man noch durch {k} kürzen: {rk}/{nk}. "
                     f"Fertig ist erst {g} {rk}/{nk}."))
    # D6 rückwärts: fehlende Zahl
    a = (4, 3, 5)
    b = (3, 2, 9)
    c = (1, 4, 9)
    ua, ub, uc = unecht(*a), unecht(*b), unecht(*c)
    # Eindeutigkeit: jeweils nur eine Zahl passt
    assert [x for x in range(1, a[2]) if a[0] * a[2] + x == ua] == [a[1]]
    assert [x for x in range(1, 20) if x * b[2] + b[1] == ub] == [b[0]]
    assert [x for x in range(c[1] + 1, 50) if c[0] * x + c[1] == uc] == [c[2]]
    t.append(luecke("Ergänze die fehlende Zahl.",
                    f"a) {a[0]} {L(a[1])}/{a[2]} = {ua}/{a[2]}\nb) {L(b[0])} {b[1]}/{b[2]} = {ub}/{b[2]}\nc) {c[0]} {c[1]}/{L(c[2])} = {uc}/{c[2]}",
                    D, wortbank=False,
                    tipp="Denke an die Rechnung Ganze mal Nenner plus Zähler. Was muss herauskommen?",
                    info=f"a) {a[0]} · {a[2]} = {a[0] * a[2]}, bis {ua} fehlen {a[1]}: {a[0]} {a[1]}/{a[2]}. "
                         f"b) {ub} − {b[1]} = {ub - b[1]}, und {ub - b[1]} : {b[2]} = {b[0]}: {b[0]} {b[1]}/{b[2]}. "
                         f"c) Der Nenner bleibt beim Umwandeln gleich, also {c[2]}. Probe: {weg(*c)}."))
    # D7 mehrere richtige: gleich 2 1/2
    ziel = Fraction(5, 2)
    richtig, falsch = ["5/2", "10/4", "2 2/4"], ["7/2", "2 1/4", "3/2"]
    assert all(wert(x) == ziel for x in richtig)
    mc_falsch_pruefen(ziel, falsch)
    t.append(mc("Welche Zahlen haben denselben Wert wie 2 1/2? Kreuze alle richtigen an.", richtig, falsch, D,
                info="2 1/2 = 5/2, denn 2 · 2 + 1 = 5. 10/4 ist 5/2 mit 2 erweitert. 2 2/4 ist gekürzt 2 1/2. "
                     "7/2 = 3 1/2, 3/2 = 1 1/2 und 2 1/4 ist kleiner als 2 1/2."))
    # D8 frei: zwei Wege
    g, z, n = 3, 6, 9
    zk, nk, k = voll(z, n)
    u_ung = unecht(g, z, n)
    u = unecht(g, zk, nk)
    assert Fraction(u_ung, n) == Fraction(u, nk) and (u, nk) == (11, 3)
    t.append(frei(f"Schreibe {g} {z}/{n} als unechten Bruch, vollständig gekürzt. Zeige zwei verschiedene Wege.",
                  f"Weg 1: erst kürzen, dann umwandeln. {z}/{n} = {zk}/{nk}, also {g} {zk}/{nk}. {g} · {nk} + {zk} = {u}, also {u}/{nk}. "
                  f"Weg 2: erst umwandeln, dann kürzen. {g} · {n} + {z} = {u_ung}, also {u_ung}/{n}. Durch {k} gekürzt: {u}/{nk}.",
                  [f"Weg 1 richtig: erst kürzen ({g} {zk}/{nk}), dann umwandeln ({u}/{nk})",
                   f"Weg 2 richtig: erst umwandeln ({u_ung}/{n}), dann kürzen ({u}/{nk})"],
                  2, D))
    # D9 Sachaufgabe Messbecher
    g, z, n = 2, 1, 4
    u = unecht(g, z, n)
    t.append(kurz(f"Anna braucht {g} {z}/{n} Becher Mehl. Sie hat nur einen kleinen Messbecher. In ihn passt 1/{n} Becher. "
                  "Wie oft muss sie ihn füllen?", [str(u), f"{u} mal", f"{u}mal", f"{u}-mal", f"{u} Mal"], D, einheit="mal",
                  info=f"Sie braucht {WORT[n][0]}: {weg(g, z, n)}. Also muss sie den kleinen Becher {u}-mal füllen."))
    return t


# ---------------------------------------------------------------- Block E: Klassenarbeits-Mix

def block_e():
    t = []
    # E1 gemischt -> unecht
    items = [(5, 3, 4), (7, 2, 9), (10, 1, 3)]
    t.append(luecke("Schreibe als unechten Bruch.",
                    "\n".join(f"{abc(i)} {g} {z}/{n} = {LB(Fraction(unecht(g, z, n), n))}" for i, (g, z, n) in enumerate(items)), E,
                    wortbank=False, info=" ".join(weg(*x) + "." for x in items), lesen=T_UMW))
    # E2 unechter Bruch, vollständig gekürzt
    items = [(3, 6, 8), (2, 10, 16)]
    zeilen, infos = [], []
    for i, (g, z, n) in enumerate(items):
        zk, nk, k = voll(z, n)
        u = unecht(g, zk, nk)
        assert ggt(u, nk) == 1
        zeilen.append(f"{abc(i)} {g} {z}/{n} = {LB(Fraction(u, nk))}")
        infos.append(f"{g} {z}/{n} = {g} {zk}/{nk} = {u}/{nk}.")
    t.append(luecke("Schreibe als unechten Bruch, vollständig gekürzt.", "\n".join(zeilen), E, wortbank=False,
                    info="Erst den Bruchteil kürzen, dann umwandeln. " + " ".join(infos), lesen=T_KUERZ))
    # E3 gemischte Zahl, vollständig gekürzt
    items = [(42, 8), (50, 15)]
    zeilen, infos = [], []
    for i, (z, n) in enumerate(items):
        g, r = zerlege(z, n)
        rk, nk, k = voll(r, n)
        assert k > 1
        zeilen.append(f"{abc(i)} {z}/{n} = {LW(Fraction(z, n))}")
        infos.append(f"{z} : {n} = {g} Rest {r}, also {g} {r}/{n} = {g} {rk}/{nk}.")
    t.append(luecke("Schreibe als gemischte Zahl. Kürze vollständig.", "\n".join(zeilen), E, wortbank=False,
                    info=" ".join(infos), lesen=T_KUERZ))
    # E4 fehlt, mit Kürzen
    items = [(4, 7, 9), (2, 4, 12)]
    zeilen, infos = [], []
    for i, (g, z, n) in enumerate(items):
        f, (fz, fn) = fehlt(g, z, n)
        zeilen.append(f"{abc(i)} Von {g} {z}/{n} bis {g + 1} fehlen {LW(f)}.")
        gekuerzt = (fz, fn) != (f.numerator, f.denominator)
        infos.append(f"{abc(i)} {n} − {z} = {fz}, also {fz}/{fn}" + (f", gekürzt {T(f)}." if gekuerzt else "."))
    t.append(luecke("Wie viel fehlt bis zum nächsten Ganzen? Kürze vollständig.", "\n".join(zeilen), E, wortbank=False,
                    info="Nenner minus Zähler, der Nenner bleibt. " + " ".join(infos), lesen=T_FEHLT))
    # E5 mc
    g, z, n = 6, 2, 3
    u = unecht(g, z, n)
    falsch = [f"{g * z + n}/{n}", f"{g + z}/{n}", f"{g * n}/{n}"]
    mc_falsch_pruefen(Fraction(u, n), falsch)
    t.append(mc(f"Welcher unechte Bruch gehört zu {g} {z}/{n}?", f"{u}/{n}", falsch, E,
                info=f"{weg(g, z, n)}. {g * z + n}/{n}: Ganze mal Zähler gerechnet. {g + z}/{n}: nur addiert. {g * n}/{n}: Zähler vergessen.",
                lesen=T_UMW))
    # E6 tf wahr
    g, z, n = 4, 10, 15
    zk, nk, k = voll(z, n)
    t.append(tf(f"Es gilt: {g} {z}/{n} = {g} {zk}/{nk}.", True, E,
                info=f"Richtig. {z}/{n} durch {k} gekürzt ist {zk}/{nk}. Die Ganzen bleiben gleich.", lesen=T_KUERZ))
    # E7 Sachaufgabe Schokolade
    g, z, n = 4, 2, 3
    u = unecht(g, z, n)
    t.append(kurz_zahl(f"Ben hat {g} {z}/{n} Tafeln Schokolade. Jede Tafel hat {n} gleich große Riegel. Wie viele Riegel hat Ben?", u, E,
                       einheit="Riegel",
                       info=f"Ein Riegel ist 1/{n} Tafel. {weg(g, z, n)}. Ben hat {u} Riegel.", lesen=T_UMW))
    # E8 Zahlenstrahl Sechstel
    pa, pb = Fraction(13, 6), Fraction(7, 6)
    ga, za, na = gemischt(pa)
    gb, zb, nb = gemischt(pb)
    t.append(luecke("Lies A und B am Zahlenstrahl als gemischte Zahl ab. Schreibe sie dann als unechten Bruch mit dem Nenner 6.",
                    f"A = {L(ga, za, na)} = {L(pa.numerator)}/6\nB = {L(gb, zb, nb)} = {L(pb.numerator)}/6", E, wortbank=False,
                    bild=svg_zahlenstrahl(3, 6, [(pa, "A"), (pb, "B")]),
                    bildAlt="Zahlenstrahl von 0 bis 3. Jedes Ganze ist in 6 gleich große Teile geteilt. Die Punkte A und B sind markiert. "
                            "Wo sie liegen, siehst du im Bild.",
                    info=f"Jeder kleine Abschnitt ist 1/6. A liegt 1 Sechstel nach der 2: {ga} {za}/{na} = {pa.numerator}/6, denn {ga} · 6 + {za} = {pa.numerator}. "
                         f"B liegt 1 Sechstel nach der 1: {gb} {zb}/{nb} = {pb.numerator}/6, denn {gb} · 6 + {zb} = {pb.numerator}.",
                    lesen=T_UMW))
    assert (ga, za, na, gb, zb, nb) == (2, 1, 6, 1, 1, 6)
    # E9 frei
    g, z, n = 5, 1, 4
    f, (fz, fn) = fehlt(g, z, n)
    t.append(frei(f"Lena sagt: „Bei {g} {z}/{n} fehlen {fz}/{fn} bis zur {g + 1}.“ Hat sie recht? Begründe.",
                  f"Ja, Lena hat recht. Ein Ganzes sind {n} {WORT[n][0]}. Lena hat schon {z} {WORT[n][0]}. "
                  f"Es fehlen {n} − {z} = {fz} {WORT[n][0]}, also {fz}/{fn} bis zur {g + 1}.",
                  ["Antwort: Ja, Lena hat recht.", f"Begründung: Nenner minus Zähler, {n} − {z} = {fz}, der Nenner {n} bleibt."],
                  2, E, lesen=T_FEHLT))
    return t


def aufgaben():
    return block_a() + block_b() + block_c() + block_d() + block_e()


def build():
    p = pack_arbeit(ID, TITEL, BESCHREIBUNG, lernblatt(), aufgaben(), hinweis=HINWEIS, min_aufgaben=40)
    assert len(p["aufgaben"]) <= 48, len(p["aufgaben"])
    nachlesen(p, {A: T_UMW, B: T_KUERZ, C: T_FEHLT, D: [T_UMW, T_KUERZ, T_FEHLER], E: [T_UMW, T_KUERZ, T_FEHLT]})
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
