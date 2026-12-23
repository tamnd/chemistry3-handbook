"""E1, Chapter 1, fig:soa-head-and-tail. Sodium stearate as a formula, with its two ends marked, and as the sign of this volume."""

import numpy as np
from _e1 import MINUS, TAIL, ion, page, surfactant
from _e1_01 import STRUT, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import molecules as mo

STEARATE = mo.structure("structures/octadecanoate.yaml")
assert [a.symbol for a in STEARATE.atoms].count("C") == 18


@figure("e1-01-head-and-tail", size=(FULL, 3.2), kind="structure",
        alt="Three rows. Top: the formula of sodium stearate, a zigzag of 17 carbon atoms that ends in a group with two oxygen atoms and a minus, and a "
            "sodium ion beside it. Middle: the same with the end marked blue and called head, and the zigzag marked grey and called tail. Bottom: the "
            "sign of this volume, a blue ball with a minus and a grey zigzag, with a purple ball for the sodium ion.")
def head_and_tail(c):
    page(c, FULL, 3.2)
    for y, marked in ((6.95, False), (3.95, True)):
        d = mo.skeletal(c, STEARATE, at=(0.55, y), bond=0.62)
        at = [np.asarray(p) for p in d.at]
        if marked:
            carbon = [p for p, a in zip(at, STEARATE.atoms, strict=True) if a.symbol == "C"]
            x0, x1 = min(p[0] for p in carbon) - 0.2, max(p[0] for p in carbon)
            low, high = min(p[1] for p in carbon), max(p[1] for p in carbon)
            c.rounded_rect(x0, low - 0.24, x1 - 0.3, high + 0.24, 0.25, color=None, fill=tint(TAIL, 0.75), layer=FILL)
            c.circle((x1 + 0.3, (low + high) / 2), 0.88, color=None, fill=tint(MINUS, 0.78), layer=FILL)
            c.text(((x0 + x1) / 2, low - 0.6), STRUT + "tail: water does not hold it well", color=TAIL)
            c.text((x1 + 0.3, low - 1.0), STRUT + "head: water holds it", color=MINUS)
        else:
            c.label((12.6, y + 0.15), r"\mathrm{Na^{+}}", pos="center")
    surfactant(c, (10.6, 1.0), 180, length=8.9, r=0.34, corners=17, swing=0.13, width=1.6)
    ion(c, (12.6, 1.0), r"\mathrm{Na^{+}}", r=0.42)
    c.text((5.6, 0.3), STRUT + "the sign in this volume", color="mutedtext")
