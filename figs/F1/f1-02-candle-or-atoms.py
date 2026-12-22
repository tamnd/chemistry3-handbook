"""F1, Chapter 2, fig:lgs-candle-or-atoms. What is left after 0, 4, 8 and 12 days: a candle and a crowd of atoms."""

from _f1_02 import BLUE, GREEN, RED

from chb.figlib import FULL, figure, tint

DAYS = (0, 4, 8, 12)
CANDLE = [max(0.0, 1 - d / 8) for d in DAYS]
ATOMS = [round(32 * 0.5 ** (d / 4)) for d in DAYS]
assert CANDLE == [1, 0.5, 0, 0] and ATOMS == [32, 16, 8, 4]


@figure("f1-02-candle-or-atoms", size=(FULL, 2.4), kind="drawing",
        alt="Two rows of pictures for the days 0, 4, 8 and 12. A candle has its full height, then half, and at 8 days it is gone. Of 32 atoms there "
            "are 16 after 4 days, 8 after 8 days and 4 after 12 days.")
def candle_or_atoms(c):
    for i, d in enumerate(DAYS):
        x = 5.4 + 4.4 * i
        c.label((x, 9.0), rf"{d}\,\mathrm{{d}}", pos="center")
        h = 2.6 * CANDLE[i]
        c.segment((x - 0.9, 5.2), (x + 0.9, 5.2), width=1.3)
        if h:
            c.polygon([(x - 0.35, 5.2), (x + 0.35, 5.2), (x + 0.35, 5.2 + h), (x - 0.35, 5.2 + h)], fill=tint(BLUE, 0.7), color=BLUE, width=1.0)
            c.segment((x, 5.2 + h), (x, 5.45 + h), color=RED, width=1.6)
        for j in range(32):
            c.circle((x + 0.42 * (j % 8 - 3.5), 1.4 + 0.5 * (j // 8)), 0.15, n=24, color=GREEN, width=0.8,
                     fill=GREEN if j < ATOMS[i] else "none")
        c.label((x, 0.2), str(ATOMS[i]), pos="center", color=GREEN)
    c.text((0, 6.4), "a candle", pos="right", gap=0, color=BLUE)
    c.text((0, 2.2), "atoms", pos="right", gap=0, color=GREEN)
