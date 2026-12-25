"""M1, Chapter 8, fig:cei-estimate-and-measure. The guess, the measurement and the heat that is missing."""

from _m1_08 import FULL, HEAT, ONE, TWO, W, figure, page, tint, words

ROWS = [("methyl acrylate", HEAT["methyl acrylate"][0]), ("styrene", HEAT["styrene"][-1]), ("methyl methacrylate", HEAT["methyl methacrylate"][0]),
        ("α-methylstyrene", HEAT["alpha-methylstyrene"][0])]


@figure("m1-08-estimate-and-measure", size=(FULL, 1.75), kind="graph",
        alt="A table with a bar for each of four monomers. Guess 83 in each row. Measured: methyl acrylate 78, styrene 70, methyl methacrylate 54, alpha-methylstyrene 37. Missing: 5, 13, 29 and 46.")
def f(c):
    page(c, FULL, 1.75)
    x0, k = 4.0, 0.075
    for x, t in ((4.0 + 41.5 * k, "guess, with the part that is measured"), (11.2, "measured"), (12.7, "missing")):
        words(c, x, 4.1, t, "mutedtext")
    for i, (name, v) in enumerate(ROWS):
        y = 3.3 - 0.85 * i
        words(c, 3.8, y, name, pos="left")
        c.polygon([(x0, y - 0.24), (x0 + v * k, y - 0.24), (x0 + v * k, y + 0.24), (x0, y + 0.24)], fill=tint(ONE, 0.45), color=ONE, width=0.9)
        c.polygon([(x0 + v * k, y - 0.24), (x0 + 83 * k, y - 0.24), (x0 + 83 * k, y + 0.24), (x0 + v * k, y + 0.24)], fill="white", color=TWO, width=0.9, dash="dashed")
        words(c, 11.2, y, f"{v:.1f}")
        words(c, 12.7, y, f"{83 - v:.0f}", TWO)
    c.segment((0.3, 3.75), (W - 0.2, 3.75), color="muted", width=0.7)
