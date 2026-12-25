"""M1, Chapter 12, fig:rop-solvent. The ceiling of L-lactide in three solvents at the same concentration."""

from _m1_12 import FULL, GREY, HOT, W, figure, page, says, tint, words

CEILINGS = (("dimethylformamide", 119), ("γ-valerolactone", 138), ("chlorobenzene", 343))


@figure("m1-12-solvent-moves-the-ceiling", size=(FULL, 1.65), kind="graph",
        alt="Three bars on one scale from 0 to 400 degrees Celsius. The ceiling of L-lactide at 0.5 moles for each litre is 119 degrees in dimethylformamide, 138 in gamma-valerolactone and 343 in chlorobenzene.")
def f(c):
    page(c, FULL, 1.65)
    x0, x1, y0 = 3.5, W - 0.4, 1.05

    def x(t):
        return x0 + (x1 - x0) * t / 400
    for t in range(0, 401, 100):
        c.segment((x(t), y0), (x(t), 3.55), color="#D4D4D8", width=0.7)
        words(c, x(t), y0 - 0.28, str(t), GREY)
    words(c, (x0 + x1) / 2, 0.28, "ceiling at 0.5 mol/L, °C")
    for k, (name, t) in enumerate(CEILINGS):
        y = 3.1 - 0.8 * k
        c.polygon([(x0, y - 0.24), (x(t), y - 0.24), (x(t), y + 0.24), (x0, y + 0.24)], fill=tint(HOT, 0.5), color=HOT, width=1.0)
        words(c, x0 - 0.2, y, name, pos="left")
        words(c, x(t) + 0.15, y, str(t), pos="right")
    says(c, W - 0.3, 3.88, "computed from measured lines")
