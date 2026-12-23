"""S14, Chapter 8, fig:met-lab-coins-on-a-tray. The patterns of the lab: rings, square rows, packed rows, with the lengths w and h."""

from _s14_08 import COIN, COPPER, MARK, STRUT, around, coin, packed, page, size_line, square

from chb.figlib import FULL, figure

D = 0.79


@figure("s14-08-lab-coins-on-a-tray", size=(FULL, 2.35), kind="apparatus",
        alt="Three patterns of coins from above. First one coin with a ring of 6 and a ring of 12 round it. Then four square rows of four coins at the edge of the tray, with the height h of all "
            "rows and the width w of a coin. Then four packed rows, whose height h is smaller.")
def lab_coins_on_a_tray(c):
    page(c, FULL, 2.35)
    for k, p in enumerate(around(2.2, 3.35, D, 2)):
        coin(c, p, D / 2, COPPER if k == 0 else COIN, words="1" if k == 0 else None)
    y0 = 1.65
    for x, at in ((5.75, square(5.75, y0 + D / 2, 4, 4, D)), (10.0, packed(10.0, y0 + D / 2, 4, 4, D))):
        for p in at:
            coin(c, p, D / 2)
        c.segment((x - 0.75, y0), (x + 3.35, y0), color="ink", width=2.6)
        top = max(p[1] for p in at) + D / 2
        size_line(c, (x - 0.62, y0 + 0.03), (x - 0.62, top), "h", side="left")
        c.segment((x - 0.75, top), (x - 0.3, top), color=MARK, width=0.7)
    size_line(c, (5.75 + 2.5 * D, y0 + 4 * D + 0.22), (5.75 + 3.5 * D, y0 + 4 * D + 0.22), "w", side="above")
    c.text((7.05, 1.2), STRUT + "edge of the tray", size="footnotesize")
    c.text((11.3, 1.2), STRUT + "edge of the tray", size="footnotesize")
    for x, words in ((2.2, "rings: 1, 6 and 12"), (7.05, "square rows"), (11.3, "packed rows")):
        c.text((x, 0.42), STRUT + words)
