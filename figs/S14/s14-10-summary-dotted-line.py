"""S14, Chapter 10, fig:ice-summary. One dotted line in the middle, and what comes from it."""

from _s14 import MARK, page
from _s14_10 import GAP, LINE, dots, water

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

assert round(GAP[16]) == 193 and round(LINE, 2) == 0.26
BOXES = (("It boils high", "193 degrees above", "the line of its family"), ("Ice floats", "the net needs 9 percent", "more room than water"), ("A lake stays liquid", "ice on top, water of", "4 °C at the ground"),
         ("Water has a skin", "4 times the price", "of the skin of hexane"), ("Water warms slowly", "4.18 J for one gram", "and one degree"), ("DNA holds together", "2 lines for A and T,", "3 for G and C"))


@figure("s14-10-summary-dotted-line", size=(FULL, 3.2), kind="map",
        alt="In the middle two molecules of water with a dotted line, 0.26 eV. Six arrows go to six boxes: it boils high, ice floats, a lake stays liquid, water has a skin, water warms "
            "slowly, DNA holds together.")
def summary(c):
    page(c, FULL, 3.2)
    c.rounded_rect(3.1, 3.0, 10.36, 5.35, 0.15, fill=tint(MARK, 0.92), color=MARK, width=1.6)
    a, b = (4.9, 4.15), (8.35, 4.15)
    h = water(c, a, 52.25, r=0.34, long=0.9, width=3.0)
    water(c, b, 40, r=0.34, long=0.9, width=3.0)
    dots(c, h[0], b, 0.23, 0.34, r=0.06, gap=0.2)
    ch.atom(c, b, "O", r=0.34)
    c.text((6.73, 3.35), "the hydrogen bond, 0.26 eV", size="small", color=MARK)
    for k, (head, one, two) in enumerate(BOXES):
        x, up = 2.25 + 4.48 * (k % 3), k < 3
        y0 = 5.75 if up else 0.25
        c.rounded_rect(x - 2.1, y0, x + 2.1, y0 + 2.1, 0.12, color="muted", width=0.9)
        c.text((x, y0 + 1.65), head)
        c.text((x, y0 + 0.98), one, size="small")
        c.text((x, y0 + 0.48), two, size="small")
        u = 6.73 + (x - 6.73) * 0.62
        c.arrow((u, 5.4 if up else 2.95), (u + (x - u) * 0.4, 5.7 if up else 2.4), color=MARK, width=1.8)
