"""P7, Chapter 7, fig:btv-tilt-the-hill. The hill at three overpotentials."""

from _p7 import STRUT, page
from _p7_07 import draw_hill, heights

from chb.figlib import FULL, figure

VOLTS = (-0.2, 0.0, 0.2)
SEEN = [tuple(round(t - s, 1) for s in (a, b)) for a, t, b in (heights(v) for v in VOLTS)]
assert SEEN == [(40.4, 59.6), (50.0, 50.0), (59.6, 40.4)]


@figure("p7-07-tilt-the-hill", size=(FULL, 2.8), kind="graph",
        alt="Three hills side by side, at minus 0.2, 0 and plus 0.2 volts. The right end has the same height in all three. The left end is high in the "
            "first and low in the last, and the top moves half as far. Heights from the left and from the right: 40.4 and 59.6, then 50 and 50, then "
            "59.6 and 40.4. The hill at rest is dashed in the first and the last.")
def tilt(c):
    page(c, FULL, 2.8)
    for k, v in enumerate(VOLTS):
        x0 = 0.45 + 4.35 * k

        def put(x, e, x0=x0):
            return x0 + 3.9 * x, 2.45 + 0.053 * e
        if v:
            draw_hill(c, put, 0.0, color="muted", width=0.8, dash="dashed", ends=False)
        left, top, right = draw_hill(c, put, v)
        for x, low in ((0.07, left), (0.93, right)):
            c.arrow(put(x, low), put(x, top), both=True, width=0.8)
            c.segment(put(x - 0.05, top), put(0.5, top), dash="dotted", width=0.7) if x < 0.5 else c.segment(put(0.5, top), put(x + 0.05, top), dash="dotted", width=0.7)
        c.text(put(0.07, top), STRUT + f"{top - left:.1f}", pos="above", gap=2)
        c.text(put(0.93, top), STRUT + f"{top - right:.1f}", pos="above", gap=2)
        c.text((x0 + 1.95, 0.75), STRUT + ("at rest" if not v else rf"$\eta = {v:+.1f}$ V"), pos="center")
        words = {-0.2: "the reduction is helped", 0.0: "both the same", 0.2: "the oxidation is helped"}[v]
        c.text((x0 + 1.95, 0.3), STRUT + words, pos="center")
