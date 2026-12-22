"""F1, Chapter 2, fig:lgs-slide-rule. Two paper strips with the same marks: the lower one is moved by the length of 2."""

from _f1_02 import BLUE, GREEN, RED, VIOLET, lg

from chb.figlib import FULL, figure, tint

LONG = 14.6


@figure("f1-02-slide-rule", size=(FULL, 1.5), kind="apparatus",
        alt="Two strips with marks from 1 to 10. The lower strip is moved to the right, so that its 1 stands under the 2 of the upper one. "
            "Then its 2 stands under 4, its 3 under 6, its 4 under 8 and its 5 under 10.")
def slide_rule(c):
    shift = LONG * lg(2)
    for x0, y0, y1, colour in ((0, 0, 1.5, BLUE), (shift, -1.5, 0, GREEN)):
        c.polygon([(x0 - 0.45, y0), (x0 + LONG + 0.45, y0), (x0 + LONG + 0.45, y1), (x0 - 0.45, y1)], fill=tint(colour, 0.85),
                  color=colour, width=1.0)
        up = y1 > 0.1
        for k in range(1, 11):
            x = x0 + LONG * lg(k)
            hit = k in (2, 4, 6, 8, 10) if up else k <= 5
            c.segment((x, 0), (x, 0.55 if up else -0.55), color=RED if hit else "ink", width=1.3 if hit else 0.8)
            c.label((x, 0.6 if up else -0.6), str(k), pos="above" if up else "below", gap=1.5, color=RED if hit else "ink")
    for k in range(1, 6):
        assert abs(shift + LONG * lg(k) - LONG * lg(2 * k)) < 1e-9
    c.arrow((0, -1.1), (shift - 0.55, -1.1), color=VIOLET, width=1.1)
    c.text((shift / 2 - 0.3, -1.1), "3.0 cm", pos="above", color=VIOLET, gap=2)
