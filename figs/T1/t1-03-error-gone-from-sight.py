"""T1, Chapter 3, wrong ideas. The puddle dries: the same molecules, and now they are in the air. The program counts them."""

from _t1 import FILL, GREY, WATER, page, tint, words
from _t1_02 import cross

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.6
SEA = ((0.75, 1.42), (1.3, 1.3), (1.85, 1.45), (2.4, 1.3), (2.95, 1.42), (1.05, 1.85), (2.1, 1.88), (2.7, 1.86))
AIR = ((0.6, 2.5), (1.5, 2.1), (2.6, 2.35), (3.4, 2.9), (0.9, 3.8), (2.0, 3.2), (2.9, 4.1), (1.7, 4.5))
assert len(SEA) == len(AIR) == 8


@figure("t1-03-error-gone-from-sight", size=(FULL, H), kind="particles",
        alt="Three pictures. Left, wrong idea: a dry street with nothing above it, crossed out. Middle, in the morning: eight water molecules lie close together in a puddle on the street, and the air above it has no other water. Right, at noon: the street is dry, and eight water molecules fly far apart in the air above it.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(("wrong: all is gone", "in the morning", "at noon")):
        x = 0.2 + 4.45 * k
        c.path([(x, 0.95), (x + 4.15, 0.95), (x + 4.15, 5.5), (x, 5.5)], closed=True, width=1.0, color=GREY)
        c.path([(x, 0.95), (x + 4.15, 0.95), (x + 4.15, 1.08), (x, 1.08)], closed=True, color=None, fill=tint(GREY, 0.35), layer=FILL)
        words(c, x + 2.07, 5.95, name)
        if k == 0:
            cross(c, x + 0.5, 1.5, x + 3.65, 5.05)
        if k == 1:
            c.path([(x + 0.3, 1.08), (x + 0.45, 2.3), (x + 3.35, 2.3), (x + 3.5, 1.08)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.8), layer=FILL)
        for j, (u, v) in enumerate((SEA if k == 1 else AIR) if k else ()):
            pt.molecule(c, (x + u + 0.1, v + (0.12 if k == 1 else 0)), "H2O", r=0.17, turn=47 * j)
    pt.key(c, (0.7, 0.45), {"H2O": 1}, r=0.18, step=2.3, words={"H2O": "water"})
    words(c, 3.2, 0.45, "The air itself is not drawn.", pos="right", colour="mutedtext")
    pt.not_to_scale(c, (12.0, 0.45))
