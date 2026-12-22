"""P1, Chapter 10, fig:lew-formal-charge-count. Two drawings of carbon dioxide, cut through the middle of each bond."""

from _p1_10 import BAD, CO2, CO2_BAD, MARK, OUTER, draw

from chb.figlib import FULL, figure

STEP = 1.55


@figure("p1-10-formal-charge-count", size=(FULL, 2.5), kind="structure",
        alt="Two drawings of carbon dioxide with a dashed cut through each bond, so that one dot of each shared pair falls to "
            "each side. In O=C=O each oxygen gets 4 + 2 = 6 electrons and carbon gets 4: no charge. In the drawing with a "
            "triple and a single bond, the left oxygen gets 2 + 3 = 5 and has the charge +1, carbon gets 4, and the right "
            "oxygen gets 6 + 1 = 7 and has the charge -1.")
def formal_charge_count(c):
    c.fixed = 1.0
    for x, d in ((2.2, CO2), (8.6, CO2_BAD)):
        draw(c, d, (x, 0), bond=STEP, signs=False, shared="cut")
        for k in range(2):
            c.segment((x + (k + 0.5) * STEP, 0.65), (x + (k + 0.5) * STEP, -2.3), color=MARK, width=1.0, dash="dashed")
        for i in range(3):
            y, v, q = -0.9, OUTER[d.atoms[i][0]], d.charge(i)
            c.text((x + i * STEP, y), str(v), pos="center")
            c.text((x + i * STEP, y - 0.5), f"{d.lone[i]} + {d.order(i)} = {v - q}", pos="center")
            c.label((x + i * STEP, y - 1.1), f"{q:+d}" if q else "0", pos="center", color=BAD if q else "ink")
    for y, w in ((-0.9, "free atom"), (-1.4, "in here"), (-2.0, "charge")):
        c.text((1.35, y), w, pos="left", gap=0)
