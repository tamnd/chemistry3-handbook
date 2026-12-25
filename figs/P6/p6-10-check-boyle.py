"""P6, Chapter 10, fig:vir-check-boyle. B of three gases without their names."""

from _p6_10 import ARGON, ENERGY, FACTOR, GASES, GREY, NARROW, WAY, graph, measured, page, words, zero

from chb.figlib import figure


@figure("p6-10-check-boyle", size=(NARROW, 2.6), kind="graph",
        alt="Three rows of dots joined by lines against the temperature. Gas A crosses zero near 120 kelvin and stays small. "
            "Gas B crosses zero near 410 kelvin, and gas C near 570 kelvin.")
def fig(c):
    page(c, NARROW, 2.6)
    f = graph(c, (1.6, 1.3, 11.2, 5.6), (0, 750), (-150, 40), range(0, 701, 100), (-150, -100, -50, 0), "temperature / K", "$B(T)$ / (cm³/mol)")
    c.segment(f(0, 0), f(750, 0), color=GREY, width=0.9, dash="dashed")
    for name, gas, color, dash, at in (("A", GASES["Ne"], WAY, "solid", (60, -45)), ("B", ARGON, FACTOR, "dashed", (150, -110)), ("C", GASES["Kr"], ENERGY, "dotted", (275, -85))):
        row = [(t, b) for t, b in gas if b > -150 and t <= 750]
        c.path([f(*p) for p in row], color=color, width=1.4, dash=dash)
        measured(c, [f(*p) for p in row[:: 2 if name != "B" else 1]], r=0.05, colour=color)
        words(c, *f(*at), name, color=color)
    assert [round(zero(g)) for g in (GASES["Ne"], ARGON)] == [119, 409] and 565 < zero(GASES["Kr"]) < 575
