"""S13, Chapter 1, fig:ray-two-kinds. The four pairs of two charged balls, and what each pair does."""

from _s13_01 import WIDE, electron, figure, page, proton


@figure("s13-01-two-kinds-of-charge", size=(WIDE, 1.75), kind="drawing",
        alt="Four pairs of balls. Plus and plus: arrows point away from each other. Minus and minus: arrows point away from each "
            "other. Plus and minus: arrows point toward each other. Minus and plus: arrows point toward each other.")
def pairs(c):
    page(c, WIDE, 1.75)
    for k, (a, b) in enumerate(((1, 1), (0, 0), (1, 0), (0, 1))):
        x, y = 2.7 + 5.4 * (k % 2), 3.35 - 2.15 * (k // 2)
        same = a == b
        d, r = 0.75, 0.3
        for s, plus in ((-1, a), (1, b)):
            (proton if plus else electron)(c, x + s * d, y, r)
            if same:
                c.arrow((x + s * (d + r + 0.05), y), (x + s * (d + r + 0.85), y), color="ink", width=1.3)
            else:
                c.arrow((x + s * (d + r + 0.85), y + 0.0), (x + s * (d + r + 0.05), y), color="ink", width=1.3)
        c.text((x, y - 0.5), "they push each other away" if same else "they pull each other", pos="below", gap=2)
