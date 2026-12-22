"""F1, Chapter 11, fig:cha-quanta-share. Five packets on five places: four of the 126 ways, each with its row of dots and bars."""

from _f1_11 import HEAVY, LIGHT
from _f1_11d import ALL5

from chb.figlib import FULL, figure, tint

SHOWN = ((1, 1, 1, 1, 1), (2, 0, 1, 2, 0), (0, 3, 1, 0, 1), (0, 0, 0, 5, 0))


@figure("f1-11-quanta-share", size=(FULL, 2.0), kind="particles",
        alt="Four pictures of five boxes with five packets, stacked as squares. The packets lie as 1 1 1 1 1, as 2 0 1 2 0, as 0 3 1 0 1 and as "
            "0 0 0 5 0. Under each picture the same way stands as a row of five dots and four bars.")
def quanta_share(c):
    for i, way in enumerate(SHOWN):
        assert way in ALL5
        x0 = 3.75 * i
        for k, n in enumerate(way):
            x = x0 + 0.62 * k
            c.path([(x, 0.55), (x, 0), (x + 0.5, 0), (x + 0.5, 0.55)], color="ink", width=1.0)
            for m in range(n):
                y = 0.06 + 0.42 * m
                c.polygon([(x + 0.07, y), (x + 0.43, y), (x + 0.43, y + 0.36), (x + 0.07, y + 0.36)], fill=HEAVY, color="none", width=0)
        signs = "|".join("o" * n for n in way)
        assert len(signs) == 9 and signs.count("|") == 4
        for s, sign in enumerate(signs):
            x = x0 + 0.09 + 0.352 * s
            if sign == "o":
                c.circle((x, -0.75), 0.11, fill=HEAVY, color="none", width=0)
            else:
                c.segment((x, -1.0), (x, -0.5), color=LIGHT, width=1.8)
        c.polygon([(x0 - 0.12, -1.15), (x0 + 3.1, -1.15), (x0 + 3.1, -0.35), (x0 - 0.12, -0.35)], fill="none", color=tint(LIGHT, 0.4), width=0.6)
