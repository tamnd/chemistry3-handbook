"""E1, Chapter 8, fig:lau-grain. A piece of sodium percarbonate and the same particles free in the water."""

from _e1 import ion, page, tint, water
from _e1_08 import STRUT

from chb.figlib import FILL, FULL, figure

CARB, NA, PER = "#1D4ED8", "#86198F", "#B45309"
ROWS = ("ncpncn", "pnnppc", "cnppnn")                       # one letter for a particle: n sodium, c carbonate, p peroxide
KIND = "".join(ROWS)
assert (KIND.count("c"), KIND.count("n"), KIND.count("p")) == (4, 8, 6) and 2 * KIND.count("c") == KIND.count("n")
FREE = {"c": [(7.0, 4.1), (9.3, 1.3), (11.0, 3.1), (12.6, 4.5)],
        "n": [(8.0, 4.7), (8.6, 3.4), (7.1, 2.5), (8.2, 0.95), (10.0, 4.5), (10.2, 2.1), (11.7, 1.1), (12.7, 2.4)],
        "p": [(6.95, 1.4), (8.3, 2.1), (9.7, 3.4), (11.3, 4.2), (12.2, 3.45), (11.4, 2.0)]}


def particle(c, p, kind):
    if kind == "n":
        ion(c, p, r"\mathrm{Na^{+}}", r=0.27, colour=NA)
    elif kind == "c":
        ion(c, p, r"\mathrm{CO_3^{2-}}", r=0.4, colour=CARB)
    else:
        for s in (-1, 1):
            c.circle((p[0] + 0.35 * s, p[1] + 0.2 * s), 0.1, color="muted", fill="white", width=0.7)
        for s in (-1, 1):
            c.circle((p[0] + 0.15 * s, p[1]), 0.2, color=PER, fill=tint(PER, 0.55), width=0.8)


@figure("e1-08-percarbonate-in-water", size=(FULL, 2.3), kind="particles",
        alt="Left: 4 carbonate ions, 8 sodium ions and 6 molecules of hydrogen peroxide, packed in one solid. Right: the same 18 particles, spread out in water.")
def grain(c):
    page(c, FULL, 2.3)
    c.path([(0.15, 1.55), (5.5, 1.55), (5.5, 4.35), (0.15, 4.35)], closed=True, color="muted", width=0.8, fill=tint("#6B7280", 0.9), layer=FILL)
    for j, row in enumerate(ROWS):
        for i, kind in enumerate(row):
            particle(c, (0.63 + 0.88 * i, 3.85 - 0.9 * j), kind)
    c.arrow((5.62, 2.95), (6.12, 2.95), width=1.1)
    water(c, 6.25, 0.5, 13.35, 5.15, skin=False)
    for kind, places in FREE.items():
        for p in places:
            particle(c, p, kind)
    c.text((2.8, 4.75), STRUT + "the grain")
    c.text((9.8, 5.5), STRUT + "the same particles in water")
    particle(c, (0.75, 0.6), "p")
    c.text((1.35, 0.6), STRUT + "hydrogen peroxide", pos="right", gap=0)
