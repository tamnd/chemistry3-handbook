"""P1, Chapter 8, fig:pul-surplus-to-scale. From the surplus of four bonds to four places on the scale of Pauling."""

import math

from _p1_08 import KJ, LEFT, PUSH
from _p1_08_chi import PAULING

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SURPLUS = {"F": 273.3, "Cl": 92.3, "Br": 52.0, "I": 4.7}       # kJ/mol, as in p1-08-bond-too-strong (CODATA, cox1989)
STEP = {s: math.sqrt(d / KJ) for s, d in SURPLUS.items()}
H = PAULING["H"]
assert f"{STEP['F']:.2f}" == "1.68" and f"{H + STEP['F']:.2f}" == "3.88" and f"{STEP['I']:.2f}" == "0.22"
assert f"{PAULING['I'] - H:.2f}" == "0.46" and all(abs(H + STEP[s] - PAULING[s]) < 0.11 for s in ("F", "Cl", "Br"))


@figure("p1-08-surplus-to-scale", size=(FULL, 2.4), kind="graph",
        alt="A scale of electronegativity from 2 to 4.2. From hydrogen at 2.20 four arrows go to the right, one for each bond: a "
            "long one for HF to 3.88, shorter ones for HCl and HBr, and a very short one for HI. A brown upright mark shows the value of "
            "the table beside each point of an arrow. For fluorine, chlorine and bromine they are close. For iodine the mark "
            "lies twice as far from hydrogen as the arrow reaches.")
def to_scale(c):
    f = ph.Frame(c, (2, 4.2), (0, 4.6), box=(0, 0, 10.6, 3.9))
    f.axes(r"\chi", "", "", "", xticks=[2, 2.5, 3, 3.5, 4], yticks=[], grid=False)
    c.path([f(H, 0), f(H, 4.5)], color="muted", width=0.8, dash="dashed")
    c.label(f(H, 4.5), r"\mathrm{H}", pos="above", gap=3)
    for y, s in zip((4, 3, 2, 1), STEP, strict=True):
        c.arrow(f(H, y), f(H + STEP[s], y), color=LEFT, width=2.0)
        c.segment(f(PAULING[s], y - 0.3), f(PAULING[s], y + 0.3), color=PUSH, width=2.0)
        c.label(f(2.0, y), rf"\mathrm{{H{s}}}", pos="right", gap=6)
        c.label(f(max(H + STEP[s], PAULING[s]), y), rf"\mathrm{{{s}}}\ {PAULING[s]:.2f}", pos="right", color=PUSH, gap=8)
