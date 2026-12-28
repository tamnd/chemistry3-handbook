"""P8, Chapter 8: a piece of the outside of a ball, with its cloud of ions, in water without salt and with 100 mmol/L of salt."""

import math

from _p8_08 import BACK, CMC, EDGE, FULL, WATER, bend_of, figure, page, panel, polar, soap, sodium, tint, words

NM = 0.95                                     # centimetres for one nanometre
WIDE = [round(0.304 / math.sqrt(c / 1000), 2) for c in (CMC, 100)]
assert WIDE == [3.36, 0.96]


def side(c, x0, x1, title, wide, heads, ions, say):
    """One half: heads on an arc, the cloud over them with its sodium, and the thickness of the cloud."""
    mid = ((x0 + x1) / 2, -5.6)
    panel(c, x0, 0.15, x1, 8.0, title)
    up = 8.0                                  # the radius of the arc of the heads
    for k in range(12):                       # the cloud thins out over its thickness
        r0, r1 = up + wide * NM * k / 12, up + wide * NM * (k + 1) / 12
        a, b = (math.degrees(math.asin((x1 - x0 - 0.1) / 2 / r)) for r in (r0, r1))
        c.path([polar(mid, 90 + a - a * j / 15, r0) for j in range(31)] + [polar(mid, 90 - b + b * j / 15, r1) for j in range(31)],
               closed=True, color=None,
               fill=tint(WATER, 0.5 + 0.4 * k / 12), layer=BACK)
    for k in range(heads):
        t = 90 + 19 - 38 * k / (heads - 1)
        soap(c, polar(mid, t, up), t + 180, -1, 1.55, 0.2, bend=bend_of(k, 24), width=1.3)
    for t, h in ions:
        sodium(c, polar(mid, t, up + h), 0.13)
    t = 85.2 if wide > 2 else 90
    p, q = polar(mid, t, up + 0.1), polar(mid, t, up + wide * NM)
    c.segment(p, q, color=EDGE, width=1.3, arrow="<->")
    if wide > 2:
        words(c, q[0] + 0.05, (p[1] + q[1]) / 2 + 0.35, say, pos="right", colour=EDGE)
    else:
        words(c, (x0 + x1) / 2, q[1] + 0.55, say, colour=EDGE)


@figure("p8-08-salt-hides-heads", size=(FULL, 3.25), kind="particles",
        alt="Two pieces of the outside of a ball. Left, without salt: five heads with a minus stand far apart, and their sodium ions are "
            "spread over a cloud 3.4 nanometres thick. Right, with 100 millimoles of salt in a litre: eight heads stand on the same "
            "width, and the sodium ions lie close to them in a cloud of 0.96 nanometres.")
def hide(c):
    page(c, FULL, 3.25)
    side(c, 0.15, 6.6, "no salt", WIDE[0], 5, [(105, 0.75), (98, 1.5), (93, 0.6), (89.5, 1.3), (81.5, 2.7), (101, 2.65), (76, 0.8), (91.5, 2.3)],
         ["cloud", "3.4 nm"])
    side(c, 6.85, 13.3, "100 mmol/L of salt", WIDE[1], 8, [(107.5, 0.45), (103, 0.62), (98.5, 0.42), (94, 0.66), (86.6, 0.5),
                                                           (80, 0.42), (75.5, 0.62), (101, 1.0), (82.5, 1.05)], "cloud 0.96 nm")
