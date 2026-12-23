"""S13, Chapter 8, fig:men-problem-which-drawing. Three drawings with aluminium and oxygen for the formula Al2O3."""

from _s13 import page
from _s13_08 import ball

from chb.figlib import FULL, figure

AL, OX = "#475569", "#DC2626"


@figure("s13-08-problem-which-drawing", size=(FULL, 2.3), kind="particles",
        alt="Three boxes. A: large grey and small red balls in one regular pattern, six aluminium and four oxygen. B: the same kind of pattern "
            "with four aluminium and six oxygen. C: four aluminium balls in a block at the bottom, and three pairs of oxygen balls above it.")
def which(c):
    page(c, FULL, 2.3)
    for k, name in enumerate("ABC"):
        x0 = 0.25 + 4.42 * k
        c.rounded_rect(x0, 0.75, x0 + 4.1, 5.05, 0.1, color="muted", width=0.9)
        c.text((x0 + 2.05, 5.4), name)

        def al(x, y, x0=x0):
            ball(c, x0 + x, y, 0.42, AL, 0.45)

        def ox(x, y, x0=x0):
            ball(c, x0 + x, y, 0.33, OX, 0.4)

        if name == "C":
            for x, y in ((1.63, 1.25), (2.47, 1.25), (1.63, 2.09), (2.47, 2.09)):
                al(x, y)
            for x, y, dx, dy in ((0.6, 3.75, 0.42, 0.4), (1.95, 3.1, 0.58, 0.1), (3.05, 3.75, 0.25, 0.53)):
                ox(x, y)
                ox(x + dx, y + dy)
            continue
        first, second = (al, ox) if name == "A" else (ox, al)
        for j in range(5):
            y = 1.3 + 0.8 * j
            row = [first, second] if j % 2 else [second, first]
            if j == 2:
                row = [first, first]
            for i, put in enumerate(row):
                put(1.6 + 0.9 * i, y)
    for x, r, colour, words in ((3.4, 0.24, AL, "aluminium"), (7.6, 0.19, OX, "oxygen")):
        ball(c, x, 0.32, r, colour, 0.45 if colour == AL else 0.4)
        c.text((x + 0.4, 0.32), words, pos="right", gap=0)
