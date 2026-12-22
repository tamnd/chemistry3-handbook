"""F2, Chapter 9, fig:tlc-on-and-off. One molecule of a dye at four moments: held, carried, held, carried."""

import random

from _f2_09 import EDGE, WATER, YELLOW, page, spot, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

HEIGHT = (1.2, 1.75, 2.9, 3.45)     # of the middle of the molecule, in cm
HELD = (True, False, True, False)


@figure("f2-09-on-and-off", size=(FULL, 2.45), kind="particles",
        alt="Four pictures of one large molecule beside a fibre, with small water molecules that flow upward. In the first it touches the fibre and stands still. In the second it is in the water "
            "and moves up. In the third it is held by the fibre again, at a greater height. In the fourth it is in the water and moves up again.")
def on_and_off(c):
    page(c, FULL, 2.45)
    w, h = 2.95, 4.9
    r = random.Random(11)
    for i, (y, held) in enumerate(zip(HEIGHT, HELD, strict=True)):
        x = 0.15 + 3.35 * i
        base = 0.95
        c.path([(x, base), (x + w, base), (x + w, base + h), (x, base + h)], closed=True, fill=tint(WATER, 0.9), color="muted", width=0.7)
        c.path([(x, base), (x + 0.85, base), (x + 0.85, base + h), (x, base + h)], closed=True, fill="#EFE3C4", color=EDGE, width=0.8)
        at = (x + (1.23 if held else 1.9), base + y)
        placed = []
        for _ in range(4000):
            q = (r.uniform(x + 1.1, x + w - 0.22), r.uniform(base + 0.22, base + h - 0.22))
            if (q[0] - at[0]) ** 2 + (q[1] - at[1]) ** 2 > 0.66 ** 2 and (held or abs(q[0] - at[0]) > 0.32 or not 0 < q[1] - at[1] < 1.35) and all((q[0] - a) ** 2 + (q[1] - b) ** 2 > 0.4 ** 2 for a, b in placed):
                placed.append(q)
        for q in placed:
            ch.molecule(c, q, "H2O", r=0.13, turn=r.uniform(0, 360), show="none")
        spot(c, at, YELLOW, 0.37, layers=1)
        c.circle(at, 0.37, fill=tint(YELLOW, 0.25), color="ink", width=0.8)
        if not held:
            c.arrow((at[0], at[1] + 0.42), (at[0], at[1] + 1.05), width=1.6)
        c.text((x + w / 2, 0.55), ("held", "carried", "held again", "carried again")[i], gap=0)
        c.text((x + w / 2, 0.15), ("stands still", "goes with the water")[0 if held else 1], gap=0, size="footnotesize", color="mutedtext")
    c.text((0.15 + 0.425, 0.95 + h - 0.4), "fibre", gap=0, size="scriptsize")
