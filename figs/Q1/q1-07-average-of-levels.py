"""Q1, Chapter 7, fig:gue-average-of-levels. The tent as a sum of states: the chance of each level and what it gives to the average."""

from _q1_07 import FULL, INK, KINETIC, SQUARE, bar, energy, frame, math, page, tent, text

from chb.figlib import figure

H = 2.7
CHANCE = [96 / (math.pi * j) ** 4 if j % 2 else 0.0 for j in range(1, 8)]
GIVES = [j * j * p for j, p in enumerate(CHANCE, 1)]
assert [round(p, 5) for p in CHANCE] == [0.98553, 0, 0.01217, 0, 0.00158, 0, 0.00041] and round(GIVES[2], 2) == 0.11
assert sum(GIVES) < energy(tent)


@figure("q1-07-average-of-levels", size=(FULL, H), kind="graph",
        alt="Two bar graphs over the levels 1 to 7. Left, the chance: 0.986 for level 1, 0.012 for level 3, 0.0016 for level 5, 0.0004 for level 7. Right, the chance times the energy: 0.986, 0.110, 0.039 and 0.020. "
            "The levels 2, 4 and 6 have nothing.")
def levels(c):
    page(c, FULL, H)
    for x0, ys, col, name in ((1.0, CHANCE, SQUARE, "c_j^2"), (7.85, GIVES, KINETIC, "c_j^2E_j/E_1")):
        f = frame(c, (0.4, 7.6), (0, 1), (x0, 1.0, x0 + 5.0, 5.9))
        f.axes("j", name, xticks=range(1, 8), yticks=[0, 0.5, 1], over=0.25)
        for j, y in enumerate(ys, 1):
            if y:
                bar(c, f(j, 0)[0], f(0, 0)[1], f(0, y)[1], 0.46, col)
                text(c, *f(j, y), f"{y:.3f}" if y > 0.002 else f"{y:.4f}", INK, "above", gap=3) if j > 1 else text(c, *f(1.4, 0.93), f"{y:.3f}", INK, "right", gap=3)
