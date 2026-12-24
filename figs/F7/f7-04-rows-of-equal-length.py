"""F7, Chapter 4, fig:mtb-rows. The six moves in rows of the subgroup with E and one mirror."""

from _f7 import page
from _f7_04 import DARK, SIX, TEX, colour, soft, square, then

from chb.figlib import FULL, figure

SMALL = ("E", "s1")


@figure("f7-04-rows-of-equal-length", size=(FULL, 1.9), kind="drawing",
        alt="Three steps. First a row with E and sigma 1. Then a second row under it, that begins with C 3 and has sigma 3 after it. Then a third row with C 3 squared and sigma 2. Three rows of two boxes hold all six moves.")
def rows(c):
    page(c, FULL, 1.9)
    laid, steps = [], []
    for start in SIX:
        if not any(start in row for row in laid):
            laid.append([then(start, s) for s in SMALL])
            steps.append(list(laid))
    assert laid == [["E", "s1"], ["C3", "s3"], ["C3^2", "s2"]]
    for k, step in enumerate(steps):
        x0 = 1.05 + 4.55 * k
        for i in range(3):
            y = 4.05 - 1.05 * i
            for j in range(2):
                x = x0 + 1.15 * j
                if i < len(step):
                    name = step[i][j]
                    square(c, (x, y - 0.45), (x + 1.05, y + 0.45), color=DARK, fill=soft(name), width=1.8 if i == len(step) - 1 else 0.8)
                    c.label((x + 0.52, y), TEX[name], pos="center", color=colour(name))
                else:
                    square(c, (x, y - 0.45), (x + 1.05, y + 0.45), color="muted", width=0.6, dash="dashed")
        c.text((x0 + 1.1, 0.75), f"{2 * len(step)} of 6", size="small", tick=True)
        if k < 2:
            c.arrow((x0 + 2.65, 3.0), (x0 + 4.1, 3.0), color="muted", width=1.2)
