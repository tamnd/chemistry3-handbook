"""B3, Chapter 5, fig:dmg-c-becomes-u. The arrows are checked: each state follows from the one before, and the last one has the formula of U."""

import numpy as np
from _b3 import GREY, page
from _b3_01 import panel
from _b3_05 import HOT, frame, letter, number, words
from chb.figlib import FULL, figure


@figure("b3-05-c-becomes-u", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="Three rings side by side. In the first a water molecule stands at carbon 4 of C, with one curved arrow from its oxygen to the carbon and one from the double bond to nitrogen 3. In the second carbon 4 bears an O with a minus and an NH3 with a plus. In the third stands U with a new C=O group, and ammonia is apart.")
def c_becomes_u(c):
    page(c, FULL, 2.5)
    size = 0.56
    for x0, x1, n in ((0.1, 4.55, 1), (4.75, 9.05, 2), (9.25, 13.4, 3)):
        panel(c, x0, 0.15, x1, 6.2, GREY, 0.97)
        number(c, x0 + 0.4, 5.8, n)
    m = letter("C", frame((3.95, 3.0), size))
    m = m.copy(move={"OW": m.at["C4"] + (-0.55, 1.35)}, said={"OW": "OH2"})
    one = [(("lone", "OW"), ("bond", "OW", "C4")), (("bond", "C4", "N3"), ("atom", "N3"))]
    m.draw(c, hot={"N4", "OW"}, sugar=True, side={"OW": "left"})
    m.arrows(c, one, (-0.25, 0.3), ends={(0, 1): (0.18, -0.35), (1, 1): (0.05, 0.12)})
    mid = m.push(one)
    if mid.charge != {"OW": 1, "N3": -1}:
        raise ValueError(mid.charge)
    # two protons move: one from the water to N3, one to the group that leaves
    way = np.array([4.5, 0.0])
    mid = mid.copy(move={k: v + way for k, v in m.at.items()}, said={"N3": "NH", "OW": "O", "N4": "NH3"})
    mid = mid.copy(move={"OW": mid.at["C4"] + (-0.35, 0.95), "N4": mid.at["C4"] + (0.75, 0.6)})
    mid.charge = {"OW": -1, "N4": 1}
    mid.formula()
    two = [(("lone", "OW"), ("bond", "OW", "C4")), (("bond", "C4", "N4"), ("atom", "N4"))]
    mid.draw(c, hot={"N4", "OW"}, sugar=True, sign={"OW": (-0.22, 0.22), "N4": (0.12, 0.32)}, side={"N4": "right"})
    mid.arrows(c, two, (-0.3, -0.3), ends={(0, 1): (0.0, 0.05), (1, 1): (-0.02, -0.02)})
    end = mid.push(two)
    if end.charge or end.order("C4", "OW") != 2:
        raise ValueError(end.charge)
    u = letter("U", frame((12.85, 3.0), size))
    if u.formula()[:4] != end.copy(drop=("N4",)).formula()[:4]:
        raise ValueError("the end of the arrows is not U")
    u.draw(c, hot={"O4", ("C4", "O4")}, sugar=True)
    words(c, 10.35, 5.0, r"$\mathrm{+\ NH_3}$", colour=HOT)
    for x, said in ((2.3, "water comes to C4"), (6.9, "two protons have moved"), (11.3, "ammonia has gone")):
        words(c, x, 0.55, said)
