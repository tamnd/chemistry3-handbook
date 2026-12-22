"""P1, Chapter 13, fig:gas-boyle-table. How to read the table of 1662: seven of its 25 rows, typed again, with marks."""

from _p1_13 import AIR, MARK, MERCURY, PUSH, mixed, number, printed, tint

from chb.figlib import BACK, FULL, figure

ROWS = printed()
SHOWN = [48, 44, 40, 32, 24, 18, 12]
AIR_OUTSIDE = 29 + 2 / 16
XS = (1.6, 6.2, 12.8, 19.4, 25.6)


@figure("p1-13-boyle-table", size=(FULL, 3.1), kind="drawing",
        alt="Seven rows of the table of 1662, typed again. The columns are the room of the air in spaces, the height of the "
            "mercury in inches, 29 and 2 sixteenths for the outside air, their sum, and what the rule says. From 48 to "
            "24 spaces the sum goes from 29 and 2 sixteenths to 58 and 13 sixteenths, and at 12 spaces it is 117 and "
            "9 sixteenths. The rule says 58 and 2 eighths, and 116 and 4 eighths.")
def boyle_table(c):
    heads = (("room of", "the air", AIR), ("the mercury", "adds", MERCURY), ("the air", "outside", MERCURY),
             ("the whole", "pressure", PUSH), ("the rule", "says", MARK))
    for x, (a, b, colour) in zip(XS, heads, strict=True):
        c.text((x, 3.2), "\\strut " + a, color=colour)
        c.text((x, 2.0), "\\strut " + b, color=colour)
    for x, letter in zip(XS, "ABCDE", strict=True):
        c.text((x, 4.6), letter, color="muted")
    n = len(SHOWN)
    for h in (5.4, 1.1, -1.7 * (n - 1) - 1.0):
        c.segment((-0.2, h), (27.6, h), width=0.6 if h == 1.1 else 1.0)
    c.path([(17.4, -1.7 * (n - 1) - 0.85), (21.4, -1.7 * (n - 1) - 0.85), (21.4, 0.95), (17.4, 0.95)], closed=True,
           color=None, fill=tint(PUSH, 0.85), layer=BACK)
    for i, a1 in enumerate(SHOWN):
        _, b, d, e = ROWS[a1]
        y = -1.7 * i
        assert abs(number(b) + AIR_OUTSIDE - number(d)) < 1e-9 and abs(48 * AIR_OUTSIDE / a1 - number(e)) < 0.2
        for x, s in zip(XS, (str(a1), mixed(b), r"29\tfrac{2}{16}", mixed(d), mixed(e)), strict=True):
            c.label((x, y), s, pos="center")
        c.label(((XS[1] + XS[2]) / 2, y), "+", pos="center", color="muted")
        c.label(((XS[2] + XS[3]) / 2, y), "=", pos="center", color="muted")
    c.text((27.4, -1.7 * n - 0.4), "A in spaces of a quarter of an inch, B to E in inches of mercury", pos="left",
           color="muted")
