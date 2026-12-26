"""F7, Chapter 12, fig:brk-cross-out. The turns of the octahedron, those that are lost when it gets long, and the classes of the square."""

from _f7 import move
from _f7_12 import CLASS, HEAD, ROWS, TURN, WRONG, colour, group, page, row, square, way
from _f7_groups import close

from chb.figlib import FULL, figure

GO = {0: (0,), 1: (), 2: (4,), 3: (1,), 4: (2, 3)}        # from the class of the octahedron to the classes of the square


@figure("f7-12-cross-out-the-moves", size=(FULL, 3.5), kind="drawing",
        alt="Above, the five kinds of turns of the octahedron with 1, 8, 6, 6 and 3 small squares, and the characters 2, minus 1, 0, 0, 2 of Eg and 3, 0, 1, minus 1, minus 1 of T2g. All eight turns by 120 degrees, four half turns between the ligands and four quarter turns are crossed out. Arrows lead from the turns that stay to the five kinds of the square, E, 2C4, C2, 2C2 prime and 2C2 double prime, with the characters 2, 0, 2, 2, 0 and 3, minus 1, minus 1, minus 1, 1.")
def out(c):
    page(c, FULL, 3.5)
    top, low = {}, {}
    for k in range(5):
        big, x = CLASS["Oh"][k], 2.7 + 2.3 * k
        stay = [any(close(m, n) for g in CLASS["D4h"] for n in g) for m in big]
        for j in GO[k]:
            assert all(sum(close(m, n) for m in big) == 1 for n in CLASS["D4h"][j])
        assert sum(stay) == sum(len(CLASS["D4h"][j]) for j in GO[k])
        top[k] = x
        c.label((x, 8.45), move(HEAD["Oh"][k][1], HEAD["Oh"][k][0]), pos="center", color=colour(HEAD["Oh"][k][1]))
        for i, good in enumerate(sorted(stay, reverse=True)):
            n = min(4, len(big))
            a, b = x + 0.4 * (i % 4 - (n - 1) / 2), 7.75 - 0.4 * (i // 4)
            square(c, (a - 0.15, b - 0.15), (a + 0.15, b + 0.15), color=TURN if good else "#94A3B8", fill="#BFDBFE" if good else "white", width=0.9)
            if not good:
                for s in (1, -1):
                    c.segment((a - 0.15, b - 0.15 * s), (a + 0.15, b + 0.15 * s), color=WRONG, width=1.2)
        for i, r in enumerate(("Eg", "T2g")):
            c.label((x, 6.55 - 0.62 * i), str(ROWS["Oh"][r][k]), pos="center", color="ink" if any(stay) else "#94A3B8")
    for j in range(5):
        k = next(k for k in GO if j in GO[k])
        low[j] = 2.7 + 2.3 * j
        c.arrow((top[k] + (0.25 * (2 * GO[k].index(j) - 1) if len(GO[k]) > 1 else 0), 5.5), (low[j], 3.65), color=TURN, width=1.2)
        c.label((low[j], 3.3), move(HEAD["D4h"][j][1], HEAD["D4h"][j][0]), pos="center", color=colour(HEAD["D4h"][j][1]))
        for i, r in enumerate(("Eg", "T2g")):
            c.label((low[j], 2.6 - 0.62 * i), str(ROWS["Oh"][r][k]), pos="center")
    for y, g in ((8.45, "Oh"), (3.3, "D4h")):
        c.label((0.75, y), group(g), pos="center")
        for i, r in enumerate(("Eg", "T2g")):
            c.label((0.75, (6.55 if g == "Oh" else 2.6) - 0.62 * i), row(r), pos="center")
        c.segment((0.2, 6.92 if g == "Oh" else 2.96), (13.2, 6.92 if g == "Oh" else 2.96), color="muted", width=0.7)
    for i, r in enumerate(("Eg", "T2g")):
        got = list(way("Oh", r, "D4h"))
        c.label((3.2 + 5.9 * i, 0.7), row(r) + r" \;\to\; " + " + ".join(row(q) for q in got), pos="center", color=TURN)
