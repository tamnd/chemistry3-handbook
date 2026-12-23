"""B1, Chapter 3, fig:ami-plates. Three amino acids between two plates at three pH values."""

from _b1 import GROUPS, STRUT, badge, page, tint
from _b1_03 import bar, signed
from _b1_numbers import GROUP, charge, isoelectric

from chb.figlib import FULL, figure

STEP = 1.85                                                # cm for a mean charge of one
NAMES = ("Asp", "Gly", "Lys")
PH = (2.77, 6.06, 9.74)                                    # the pI of each one, as in the text


@figure("b1-03-between-two-plates", size=(FULL, 3.3), kind="drawing",
        alt="Three strips between a plus plate at the left and a minus plate at the right. At pH 2.77 Asp stays on the start line, Gly has gone a little "
            "and Lys far to the minus plate. At pH 6.06 Asp has gone to the plus plate, Gly stays and Lys has gone to the minus plate. At pH "
            "9.74 Asp and Gly have gone to the plus plate and Lys stays. The mean charge is written beside each one.")
def draw(c):
    page(c, FULL, 3.3)
    middle = 7.9
    for k, (name, ph) in enumerate(zip(NAMES, PH)):
        assert abs(isoelectric(name) - ph) < 0.006
        y = 6.75 - 2.65 * k
        bar(c, 2.75, y - 0.85, 9.7, 2.1, "muted", tint("muted", 0.93), 0.6)
        c.segment((middle, y - 0.85), (middle, y + 1.25), color="mutedtext", width=0.8, dash="dashed")
        for x, kind in ((2.45, "plus"), (12.45, "minus")):
            bar(c, x, y - 0.85, 0.3, 2.1, "ink", tint("ink", 0.7), 0.8)
            badge(c, kind, x + 0.15, y + 0.2, 0.13)
        c.text((1.15, y + 0.2), STRUT + f"pH {ph:.2f}")
        for j, n in enumerate(NAMES):
            z = charge(n, ph)
            q = (middle + STEP * z, y + 0.85 - 0.65 * j)
            if abs(z) > 0.05:
                c.arrow((middle, q[1]), (q[0] - (0.2 if z > 0 else -0.2), q[1]), color=GROUPS[GROUP[n]], width=1.2)
            c.circle(q, 0.17, n=36, fill=tint(GROUPS[GROUP[n]], 0.4), color=GROUPS[GROUP[n]], width=1.0)
            left = z < -0.05
            c.text((q[0] - 0.17 if left else q[0] + 0.17, q[1]), STRUT + n + r"\, " + signed(z, 2), pos="left" if left else "right", gap=3)
