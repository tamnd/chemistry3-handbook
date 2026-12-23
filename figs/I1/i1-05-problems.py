"""I1, Chapter 5, the problems and the summary: a card, a ladder of oxides, two payers for a ring, and the family in one page."""

from _i1_05 import (
    FINE,
    FIRST,
    GOLD,
    MARK,
    MELT,
    PULL,
    PUSH,
    SIZE,
    STRUT,
    UP,
    D,
    M,
    bar,
    card,
    ion,
    near,
    page,
    tex,
    tint,
)
from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-05-problem-unknown-chloride", size=(0.8 * FULL, 1.8), kind="drawing",
        alt="A card for an alkali metal M with three numbers. Its chloride has 47.6 percent chlorine by mass. The metal needs 89.2 "
            "kilojoule per mole to become single atoms. Its flame has a line at 766.5 nanometres.")
def chloride(c):
    page(c, 0.8 * FULL, 1.8)
    card(c, 0.1, 0.1, 10.6, 4.45)
    c.circle((1.35, 2.3), 0.85, fill=tint(GOLD, 0.6), width=1.0)
    c.label((1.35, 2.3), r"\mathrm{M}\,?", pos="center")
    share = 35.45 / (35.45 + D.MASS["K"])
    assert abs(100 * share - 47.6) < 0.06 and abs(D.steps("K")[0] - 89.2) < 0.06
    for i, (a, b) in enumerate((("chlorine in the chloride", r"47.6\,\%"), ("metal to single atoms", r"89.2\ \mathrm{kJ/mol}"),
                                ("a line in the flame", r"766.5\ \mathrm{nm}"))):
        y = 3.55 - 1.25 * i
        c.text((2.7, y), a, pos="right", gap=0, size=FINE)
        c.label((10.3, y), b, pos="left", gap=0, size=FINE)
        if i:
            c.segment((2.7, y + 0.62), (10.3, y + 0.62), color="light", width=0.8)


@figure("i1-05-problem-oxide-ladder", size=(0.85 * FULL, 2.7), kind="graph",
        alt="A ladder with three rungs. At the bottom, 2 RbO2 at zero. In the middle, Rb2O2 and O2 at 85.4 kilojoule. At the top, Rb2O "
            "and one and a half O2. An arrow for the whole way has 218.4, the lower step 85.4, and the upper step a question mark.")
def ladder(c):
    page(c, 0.85 * FULL, 2.7)
    k, y0 = 5.4 / 218.4, 0.7
    v = D.OXIDES["Rb", "both"], D.OXIDES["Rb", "superoxide"]
    assert v == (218.4, 85.4)
    names = (r"2\," + tex("RbO2"), tex("Rb2O2") + "+" + tex("O2"), tex("Rb2O") + r"+\tfrac{3}{2}\," + tex("O2"))
    for h, name in zip((0, v[1], v[0]), names, strict=True):
        y = y0 + k * h
        c.segment((1.9, y), (7.0, y), width=1.8)
        c.label((7.2, y), name, pos="right", gap=0)
    c.arrow((2.5, y0), (2.5, y0 + k * v[0]), color=UP, width=2.4)
    c.label((2.5, y0 + 0.5 * k * v[0]), "218.4", pos="left", gap=5, size=FINE, color=UP)
    c.arrow((5.4, y0), (5.4, y0 + k * v[1]), color=UP, width=2.4)
    c.label((5.4, y0 + 0.5 * k * v[1]), "85.4", pos="right", gap=5, size=FINE, color=UP)
    c.arrow((5.4, y0 + k * v[1]), (5.4, y0 + k * v[0]), color=UP, width=2.4)
    c.label((5.4, y0 + k * (v[1] + 0.5 * (v[0] - v[1]))), "?", pos="right", gap=6, color=UP)
    c.text((0.1, 6.55), "kJ", pos="right", gap=0, size=FINE)


@figure("i1-05-problem-ring-selectivity", size=(0.95 * FULL, 2.45), kind="graph",
        alt="For each metal two bars, in kilojoule per mole more than for caesium. The ring gives 242.9 for lithium, 155.9 for sodium, "
            "73.4 for potassium and 34.8 for rubidium. The water gives 248.0, 133.2, 50.4 and 25.0. For caesium both are zero.")
def selectivity(c):
    page(c, 0.95 * FULL, 2.45)
    gas = {r["ion"]: float(r["computed_gas_kcal"]) * D.CAL for r in D.read("ring.csv")}
    wet = {m: -D.steps(m)[2] for m in M}
    y0, k = 0.8, 4.4 / 250
    c.segment((0.3, y0), (12.5, y0), width=1.0)
    for i, m in enumerate(M):
        x = 0.55 + 2.42 * i
        for j, (values, printed, colour) in enumerate(((gas, (242.9, 155.9, 73.4, 34.8, 0.0), PUSH), (wet, (248.0, 133.2, 50.4, 25.0, 0.0), PULL))):
            v = values[m] - values["Cs"]
            p = near(v, printed[i], 1, 0.11)
            a = x + 1.0 * j
            if v > 1:
                bar(c, a, y0, a + 0.85, y0 + k * v, colour, 0.75)
            c.label((a + 0.42, y0 + k * v), p if v > 1 else "0", pos="above", gap=3, size=FINE, color=colour)
        c.label((x + 0.92, y0), rf"\mathrm{{{m}}}", pos="below", gap=4, size=FINE)
    bar(c, 6.6, 5.3, 7.1, 5.6, PUSH, 0.75)
    c.text((7.25, 5.45), "the ring gives more by", pos="right", gap=0, size=FINE)
    bar(c, 6.6, 4.65, 7.1, 4.95, PULL, 0.75)
    c.text((7.25, 4.8), "the water gives more by", pos="right", gap=0, size=FINE)


@figure("i1-05-summary-alkali", size=(FULL, 3.3), kind="drawing",
        alt="A page with a row for each metal, its ion drawn to scale, and five columns: melting point, first electron, potential in "
            "water, what the metal burns to (sodium to Na2O and Na2O2, potassium to K2O2 and KO2, the others to one oxide each), and how "
            "strongly an 18-ring holds the ion in water. In the last line stand the payers: the "
            "glue of one electron, the distance, the water, the crystal, and the ring against the water.")
def summary(c):
    page(c, FULL, 3.3)
    xs = (3.0, 5.1, 7.1, 9.45, 12.2)
    heads = (("melts at", r"$^\circ\mathrm{C}$"), ("1st electron", "kJ/mol"), ("potential", "V"), ("burns to", STRUT), ("ring in water", "Li = 1"))
    pays = (("one electron", "as glue"), ("distance to", "the nucleus"), ("water, against", "the atom"), ("the crystal", STRUT), ("ring, against", "the water"))
    burns = {"Li": "Li2O", "Na": "Na2O Na2O2", "K": "K2O2 KO2", "Rb": "RbO2", "Cs": "CsO2"}
    logs, volt = D.ring(), dict(zip(M, D.PRINTED["volt"], strict=True))
    c.rounded_rect(0.05, 0.1, 13.4, 1.5, 0.14, fill=tint(GOLD, 0.75), color="muted", width=0.8)
    for x, (a, b), (u, v) in zip(xs, heads, pays, strict=True):
        c.text((x, 7.95), a, size=FINE)
        c.text((x, 7.45), b, size=FINE, color="muted")
        c.text((x, 1.06), u, size=FINE)
        c.text((x, 0.54), v, size=FINE)
    c.text((0.95, 0.8), "who pays", size=FINE)
    c.segment((0.05, 7.1), (13.4, 7.1), width=1.0)
    best = {"melt": "Li", "first": "Li", "volt": "Li", "ring": "K"}
    for i, m in enumerate(M):
        y = 6.5 - 1.08 * i
        if i:
            c.segment((0.05, y + 0.54), (13.4, y + 0.54), color="light", width=0.8)
        ion(c, 0.95, y, m, 0.52 * SIZE[m] / 177, size=FINE, show="symbol" if m != "Li" else "none")
        if m == "Li":
            c.label((1.2, y), r"\mathrm{Li^+}", pos="right", gap=0, size=FINE)
        row = ((near(MELT[m], MELT[m], 1), "melt"), (str(round(FIRST[m])), "first"), (f"{volt[m]:.3f}", "volt"), (r",\ ".join(tex(b) for b in burns[m].split()), "burns"),
               (str(round(10 ** logs[m])), "ring"))
        for x, (words, key) in zip(xs, row, strict=True):
            if best.get(key) == m:
                c.rounded_rect(x - 0.72, y - 0.32, x + 0.72, y + 0.32, 0.12, fill=tint(MARK, 0.8), color="none", width=0)
            c.label((x, y), "{" + words + "}", pos="center", size=FINE)
