"""P1, Chapter 13, fig:gas-lost-digits. Five rows of the table of 1662 that do not fit, and what would fit."""

from fractions import Fraction

from _p1_13 import MARK, PUSH, number, printed, tint

from chb.figlib import BACK, FULL, figure

ROWS = printed()
OUT = "29 2/16"
# room, column of the misfit, how it is drawn with the lost place as an open box, what fits
HUNT = [
    (23, "B", r"32\tfrac{3}{1?}", "32 3/16", "the 6 is lost"),
    (36, "D", r"39\tfrac{?}{16}", "39 4/16", "the 4 is faint or lost"),
    (16, "B", r"58\tfrac{? 2}{16}", "58 12/16", "a 1 is lost, our reading"),
    (17, "D", r"82\tfrac{12}{16}", "82 13/16", "a wrong 2, or a wrong B"),
    (42, "E", r"33\tfrac{1}{7}", "33 2/7", "a wrong 1"),
]
XS = (1.2, 7.4, 13.6, 20.2)
D = 2.5


def tex(s):
    whole, _, part = s.partition(" ")
    return whole + (r"\tfrac{%s}{%s}" % tuple(part.split("/")) if part else "")


@figure("p1-13-lost-digits", size=(FULL, 2.7), kind="drawing",
        alt="Five rows of the table of 1662. At 23 spaces the 6 of 3 sixteenths is lost. At 36 spaces the sum asks for 4 "
            "sixteenths. At 16 spaces 58 and 12 sixteenths fits, where the page shows 2 sixteenths. At 17 spaces the sum gives "
            "82 and 13 sixteenths, and the page has 12. At 42 spaces the rule gives 33 and 2 sevenths, and the page has 1.")
def lost_digits(c):
    c.text((XS[0], 2.0), "A")
    c.text((XS[1] + 3.1, 2.0), "on the page")
    c.text((25.6, 2.0), "what fits", color=MARK)
    for h in (2.9, 1.1, -D * (len(HUNT) - 1) - 1.3):
        c.segment((0, h), (37.2, h), width=0.6 if h == 1.1 else 1.0)
    for i, (a, col, drawn, fits, why) in enumerate(HUNT):
        y = -D * i
        _, b, d, e = ROWS[a]
        cells = {"B": tex(b), "D": tex(d), "E": tex(e)}
        cells[col] = drawn
        c.label((XS[0], y), str(a), pos="center")
        if col == "E":
            assert Fraction(48 * 466, 16 * a) == Fraction(233, 7) and abs(number(fits) - 48 * number(OUT) / a) < 1e-9
            left = [(XS[1] + 0.4, r"48\times " + tex(OUT)), (XS[2], str(a))]
            signs = (r"\div", "=")
        else:
            good = {"B": b, "D": d} | {col: fits}
            assert abs(number(good["B"]) + number(OUT) - number(good["D"])) < 1e-9
            left = [(XS[1], cells["B"]), (XS[2], tex(OUT))]
            signs = ("+", "=")
        for x, s in left:
            c.label((x, y), s, pos="center")
        c.label((XS[3], y), cells["E" if col == "E" else "D"], pos="center")
        c.label((10.6, y), signs[0], pos="center", color="muted")
        c.label((16.9, y), signs[1], pos="center", color="muted")
        x = XS[1] if col == "B" else XS[3]
        c.path([(x - 1.9, y - 0.95), (x + 1.9, y - 0.95), (x + 1.9, y + 0.95), (x - 1.9, y + 0.95)], closed=True,
               color=None, fill=tint(PUSH, 0.75), layer=BACK)
        c.label((25.6, y), tex(fits), pos="center", color=MARK)
        c.text((27.9, y), why, pos="right")
