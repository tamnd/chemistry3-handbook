"""S14, Chapter 2, fig:giv-four-drawings-of-salt. The same crystal as a net, as balls on sticks, as balls that touch, and as numbers of electrons."""

from _s14_02 import MINUS, PLUS, STRUT, View, block, page, tint

from chb.figlib import FULL, figure


@figure("s14-02-four-drawings-of-salt", size=(FULL, 1.75), kind="crystal",
        alt="Four drawings. A flat net of lines with a plus or a minus at each crossing. Balls on sticks in a cube. A block of balls that touch, small plus and large minus. "
            "A flat layer of pale clouds with the numbers 10 and 18 in turn.")
def four_drawings_of_salt(c):
    page(c, FULL, 1.75)
    y = 2.65
    x = 1.65
    d = 0.78
    for i in range(4):
        u = d * (i - 1.5)
        c.segment((x - 1.5 * d, y + u), (x + 1.5 * d, y + u), color="muted", width=0.9)
        c.segment((x + u, y - 1.5 * d), (x + u, y + 1.5 * d), color="muted", width=0.9)
    for i in range(4):
        for j in range(4):
            plus = (i + j) % 2 == 0
            p = (x + d * (i - 1.5), y + d * (j - 1.5))
            c.circle(p, 0.19, fill="white", color=PLUS if plus else MINUS, width=1.0)
            c.label(p, "+" if plus else "-", pos="center", size="scriptsize", color=PLUS if plus else MINUS)
    block(c, View(5.05, y, 0.92, az=24, el=20), 3, r=(0.17, 0.25), sticks=True, sign=False)
    block(c, View(8.4, y, 0.62, az=28, el=22), 4, r=(0.355, 0.645), first=False, sign=False)
    x, d = 11.75, 1.0
    for i in range(3):
        for j in range(3):
            plus = (i + j) % 2 == 1
            p = (x + d * (i - 1), y + d * (j - 1))
            colour = PLUS if plus else MINUS
            c.circle(p, 0.35 if plus else 0.6, fill=tint(colour, 0.83), color=colour, width=0.8)
            c.text(p, "10" if plus else "18", pos="center", size="footnotesize", color=colour)
    for u, words in ((1.65, "a flat net"), (5.05, "balls on sticks"), (8.4, "balls that touch"), (11.75, "electrons counted")):
        c.text((u, 0.35), STRUT + words)
