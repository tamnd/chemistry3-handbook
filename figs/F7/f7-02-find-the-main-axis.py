"""F7, Chapter 2, fig:knd-main-axis. Five molecules with the main axis drawn in."""

from _f7 import TURN, move, page
from _f7_02 import Y, allene, read, show

from chb.figlib import FULL, figure


@figure("f7-02-find-the-main-axis", size=(FULL, 2.4), kind="molecule-3d",
        alt="Five molecules, each with an upright blue axis. Water with the filled lens of order 2, ammonia with a triangle, bromine pentafluoride with a square, benzene with a hexagon. Allene has three axes of order 2: one along its three carbon atoms, drawn upright, and two thinner ones across.")
def five(c):
    page(c, FULL, 2.4)
    row = [("water", read("water"), Y, 2, (50, 14), 1.05, 1.3), ("ammonia", read("ammonia"), Y, 3, (90, 18), 1.05, 1.35),
           ("bromine pentafluoride", read("bromine-pentafluoride", (0, -1, 0)), Y, 4, (28, 16), 0.6, 2.6), ("benzene", read("benzene"), Y, 6, (15, 24), 0.42, 2.6),
           ("allene", allene(), Y, 2, (28, 16), 0.52, 3.0)]
    for k, (words, model, way, n, view, scale, half) in enumerate(row):
        x = 1.35 + 2.69 * k
        parts = [("a", way, n, half)]
        if words == "allene":
            parts += [("a", (1, 0, 1), 2, 1.9), ("a", (1, 0, -1), 2, 1.9)]
        show(c, model, (*view, scale, (x, 2.9)), parts)
        c.label((x, 5.6), move(f"C{n}"), pos="center", color=TURN)
        for j, part in enumerate(words.split()[::-1]):
            c.text((x, 0.35 + 0.36 * j), part, size="footnotesize", tick=True)
        if k:
            c.segment((x - 1.345, 0.2), (x - 1.345, 5.8), color="light", width=0.7)
