"""P6, Chapter 3, fig:prt-lab-sheet. The first sheet of the paper lab, drawn smaller."""

from _p6_03 import FACTOR, FULL, GREY, SMALL, equal_steps, exp, page, pile_of, words

from chb.figlib import figure


@figure("p6-03-lab-three-ladders", size=(FULL, 3.5), kind="drawing",
        alt="Five piles of bars on one line, for kT of 0.5, 1, 1.5, 2 and 3 steps. Each pile begins with the same "
            "long bar. Marks show the end of the second bar, of the third bar and of the last one. The marks lie "
            "close together at 0.5 and far apart at 3 steps, where the piles end at 8.6, 11.1 and 17.6 cm.")
def f(c):
    page(c, FULL, 3.5)
    scale = 0.38
    ends = {0.5: (5.7, 5.8, 5.8), 1: (6.8, 7.5, 7.9), 1.5: (7.6, 8.9, 10.3), 2: (8.0, 9.9, 12.7), 3: (8.6, 11.1, 17.6)}
    c.segment((0.8, 1.35), (11.3, 1.35), width=1.0)
    for i, (kt, want) in enumerate(ends.items()):
        x = 1.2 + 2.25 * i
        w = [5 * exp(-n / kt) for n in range(60)]
        got = (sum(w[:2]), sum(w[:3]), 5 * equal_steps(1 / kt)[0])
        assert all(abs(a - b) < 0.051 for a, b in zip(got, want)), (kt, got)
        w = [v for v in w if v > 0.05]
        pile_of(c, x, 1.35, w, scale, w=0.75)
        last = None
        for j, v in enumerate(want):
            y = 1.35 + got[j] * scale
            c.segment((x - 0.12, y), (x + 0.87, y), width=1.3)
            if last is None or y - last > 0.26:
                words(c, x + 0.95, y, f"{v:.1f}", pos="right", size=SMALL)
                last = y
        words(c, x + 0.37, 0.95, f"{kt}")
    words(c, 6.1, 0.4, "$kT$ in steps; lengths in cm, the first bar has 5.0")
    words(c, 11.95, 8.04, "endless", pos="right", size=SMALL, color=GREY)
    words(c, 11.95, 5.57, "three states", pos="right", size=SMALL, color=GREY)
    words(c, 11.95, 4.62, "two states", pos="right", size=SMALL, color=GREY)
    c.segment((0.45, 1.35), (0.45, 1.35 + 5 * scale), color=FACTOR, width=1.0)
    words(c, 0.45, 1.35 + 5 * scale + 0.3, "5.0", size=SMALL, color=FACTOR)
