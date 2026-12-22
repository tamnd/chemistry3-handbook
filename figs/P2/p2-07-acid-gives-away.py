"""P2, Chapter 7, fig:cat-acid-gives-away. The case of Dietz: in the neutral flask a second reaction takes the acid away."""

from _p2_07 import MARK, PEROXIDE, RED

from chb.figlib import FULL, figure, tint

SPLIT = (("(a) strong acid as the catalyst", 14.5), ("(b) enzyme, nearly neutral", 25.0))    # percent (haldane1930, page 3)


@figure("p2-07-acid-gives-away", size=(FULL, 1.75), kind="drawing",
        alt="Two bars for the ester, and what it becomes. (a) With a strong acid as the catalyst 14.5 percent has split, into alcohol and whole butyric acid. "
            "(b) With the enzyme in a nearly neutral solution 25 percent has split, and an arrow leads on from butyric acid to its ion.")
def acid_gives_away(c):
    for y, (name, part) in zip((2.3, 0.0), SPLIT, strict=True):
        c.path([(0, y), (6, y), (6, y + 0.7), (0, y + 0.7)], closed=True, width=0.9, fill=tint(PEROXIDE, 0.8))
        x = 6 * (1 - part / 100)
        c.path([(x, y), (6, y), (6, y + 0.7), (x, y + 0.7)], closed=True, width=0.9, fill=tint(MARK, 0.35))
        c.text((x / 2, y + 0.35), "ester", pos="center")
        c.text((0, y + 0.7), name, pos="above right", gap=3)
        c.text((6, y + 0.7), f"{part:g} \\% split", pos="above left", color=MARK, gap=3)
        c.arrow((6.2, y + 0.35), (7.0, y + 0.35), color=MARK)
        c.text((7.1, y + 0.35), "alcohol + butyric acid", pos="right", gap=2)
        if name.startswith("(b)"):
            c.arrow((11.35, y + 0.35), (12.35, y + 0.35), color=RED)
            c.text((12.45, y + 0.35), "its ion", pos="right", color=RED, gap=2)
