"""Q1, Chapter 6, fig:spi-ionization-in-a-row. The first price of the elements 1 to 18, measured, and computed for electrons with the plus sign."""

from _q1_06 import FULL, INK, KINETIC, WALL, first_price, frame, page, prices, text

from chb.figlib import figure

H = 2.85
P = prices()
NAMES = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar".split()
V = [P[n][0] for n in NAMES]
assert max(V) == V[1] and all(V[i] > V[i + 1] for i in (1, 9)) and round(V[2], 2) == 5.39


@figure("q1-06-ionization-in-a-row", size=(FULL, H), kind="graph",
        alt="Dots for the measured first ionization energies from hydrogen to argon. They rise to helium, fall to lithium, rise to neon, fall to sodium and rise to argon. A broken line for electrons with the plus sign starts with them and leaves the graph at once.")
def row(c):
    page(c, FULL, H)
    f = frame(c, (0.4, 18.6), (0, 36), (1.1, 1.15, 13.1, 6.5))
    f.axes("", "", xticks=[], yticks=(0, 10, 20, 30), grid=False)
    text(c, *f(0.4, 36), "first electron, eV", INK, "above right", gap=4)
    for z in (2.5, 10.5):
        c.segment(f(z, 0), f(z, 34), color=WALL, width=0.6, dash="dotted")
    c.path([f(z, first_price(z)) for z in (1, 2, 3)] + [f(3.2, first_price(3) + 0.2 * (first_price(4) - first_price(3)))], color=KINETIC, width=1.5, dash="dashed", arrow="->")
    text(c, *f(3.4, 34.5), "with the plus sign", KINETIC, "right", gap=3)
    c.path([f(z, v) for z, v in enumerate(V, 1)], color=INK, width=1.2)
    for z, (n, v) in enumerate(zip(NAMES, V), 1):
        c.point(f(z, v), color=INK, r=2.4)
        text(c, *f(z, 0), n, INK, "below", gap=4)
    text(c, *f(14.5, 22.5), "measured", INK, "above", gap=2)
