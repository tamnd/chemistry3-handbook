"""T1, Chapter 8, Section 3. Steam at a cold wall: molecules arrive, stay, and give energy away. A film of water runs down."""

from _t1 import ENERGY, WATER, arrow, page, tint, words
from _t1_08 import METAL, rect

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.75


@figure("t1-08-steam-meets-cold-pipe", size=(FULL, H), kind="particles",
        alt="On the left the wall of a cold pipe. Molecules of water fly through the space on the right, far apart, and some fly towards the wall. At the wall they lie close together as a film of water that runs down. Red wavy arrows lead from the film into the wall.")
def way(c):
    page(c, FULL, H)
    rect(c, 2.2, 0.5, 3.2, 6.3, fill=tint(METAL, 0.35), width=1.1)
    words(c, 2.7, 6.65, "wall of the pipe")
    words(c, 1.15, 5.7, ["cold", "side"])
    # the film
    film = [(3.2, 6.3), (3.75, 6.3), (3.85, 4.5), (4.0, 2.8), (4.25, 1.2), (4.3, 0.5), (3.2, 0.5)]
    c.path(film, closed=True, color=WATER, width=0.9, fill=tint(WATER, 0.82))
    import random
    r = random.Random(4)
    spots = []
    tries = 0
    while len(spots) < 24 and tries < 4000:
        tries += 1
        y = r.uniform(0.72, 6.1)
        edge = 3.75 + 0.55 * (6.3 - y) / 5.8
        x = r.uniform(3.42, edge - 0.2)
        if all((x - a) ** 2 + (y - b) ** 2 > 0.4**2 for a, b in spots):
            spots.append((x, y))
            pt.molecule(c, (x, y), "H2O", r=0.13, turn=r.uniform(0, 360))
    for x, y, a in ((5.6, 5.7, 10), (7.4, 4.9, 140), (9.3, 5.8, 260), (6.4, 3.6, 70), (8.6, 3.4, 330), (5.7, 1.7, 200), (7.5, 1.9, 40), (9.6, 1.5, 110), (9.9, 4.3, 180)):
        pt.molecule(c, (x, y), "H2O", r=0.17, turn=a)
    for p, q in (((5.3, 5.62), (4.25, 5.35)), ((6.1, 3.5), (4.6, 3.1)), ((5.4, 1.75), (4.65, 1.85)), ((7.1, 4.8), (6.1, 4.5))):
        c.arrow(p, q, color="mutedtext", width=1.0)
    for y in (5.2, 3.6, 2.0):
        arrow(c, [(3.3, y), (1.0, y)], "energy")
    words(c, 1.15, 4.55, "heat", colour=ENERGY)
    c.arrow((4.65, 1.2), (4.65, 0.35), color=WATER, width=1.4)
    words(c, 4.85, 0.7, "the film runs down", pos="right", colour=WATER)
    words(c, 11.75, 4.2, ["Each molecule", "that stays gives", "away what it", "needed to", "get free."])
    pt.not_to_scale(c, (11.75, 1.0))
