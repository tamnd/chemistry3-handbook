"""P2, Chapter 12, fig:cor-aluminium-skin. The skin of oxide on aluminium, a few nanometres thick."""

import random

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el

D_AL, D_OX = 0.286, 0.28                                                     # nm between neighbours: Al metal, O in the oxide
SKIN = 3.0                                                                   # nm; the sources say "a few nanometres"


@figure("p2-12-aluminium-skin", size=(FULL, 2.9), kind="particles",
        alt="A section through the surface of aluminium, about 12 nanometres wide. Below lie rows of aluminium atoms. Above "
            "them is a skin of oxide, about three nanometres thick, with aluminium and oxygen without order. Molecules of "
            "oxygen from the air cannot get through it.")
def skin(c):
    k = 1.0                                                                  # one unit is one nanometre
    rnd = random.Random(4)
    wide = 11.6
    c.path([(0, 0), (wide, 0), (wide, 2.0), (0, 2.0)], closed=True, color=None, fill=tint("muted", 0.85), layer=BACK)
    c.path([(0, 2.0), (wide, 2.0), (wide, 2.0 + SKIN), (0, 2.0 + SKIN)], closed=True, color=None, fill=tint("accent", 0.9),
           layer=BACK)
    rows = int(2.0 / (D_AL * 0.866))
    for j in range(rows):
        y = 0.14 + j * D_AL * 0.866
        for i in range(int(wide / D_AL)):
            c.circle((0.14 + (i + 0.5 * (j % 2)) * D_AL * k, y), 0.13, n=12, width=0.2, fill=el.colour("Al"), layer=BACK)
    placed = []
    want = {"O": 0, "Al": 0}
    tries = 0
    while tries < 40000:                                                     # three oxygen atoms for two of aluminium
        tries += 1
        kind = "O" if want["O"] * 2 <= want["Al"] * 3 else "Al"
        x, y = rnd.uniform(0.12, wide - 0.12), rnd.uniform(2.12, 2.0 + SKIN - 0.1)
        if all((x - a) ** 2 + (y - b) ** 2 > 0.215 ** 2 for a, b in placed):
            placed.append((x, y))
            want[kind] += 1
            c.circle((x, y), 0.12 if kind == "O" else 0.075, n=10, width=0.2, fill=el.colour(kind), layer=BACK)
    assert abs(want["O"] / want["Al"] - 1.5) < 0.02
    for x, y in ((2.0, 5.75), (6.1, 5.6), (9.6, 5.9)):
        for d in (-0.07, 0.07):
            c.circle((x + d, y), 0.12, n=14, width=0.3, fill=el.colour("O"))
    c.arrow((6.1, 5.42), (6.1, 5.06), color="ink", width=1.0)
    X = wide + 0.3
    c.text((X, 5.75), "air", pos="right", gap=0)
    c.text((X, 3.75), "oxide,", pos="right", gap=0)
    c.text((X, 3.25), "about 3 nm", pos="right", gap=0)
    c.text((X, 1.0), "aluminium", pos="right", gap=0)
