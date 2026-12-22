"""P1, Chapter 14, fig:sti-problem-melting-boxes. A piece of ice, and three pictures of what comes out when it melts."""

import random

from _p1_14b import S, fill, ice_cut, sixes, inside, water

from chb.figlib import FULL, elements, figure

COLOURS = "real"
N = len([q for q in sixes(1.42) if inside(q, 0.4)])      # as many molecules in each picture


@figure("p1-14-problem-melting-boxes", size=(FULL, 2.0), panels=4, kind="particles",
        alt="Four boxes. (a) Ice: fifteen molecules of water in rings of six. (b) Twice as many loose hydrogen atoms as "
            "oxygen atoms, all apart. (c) Fifteen molecules of the same size as in the ice, close together without order, "
            "and they fill the box a less high. (d) Fifteen molecules, all larger than in the ice.")
def melting_boxes(ice, atoms, liquid, large):
    rnd = random.Random(4)
    assert ice_cut(ice) == N == 15
    spots = fill((0.4, 0.4, S - 0.4, S - 0.4), 0.9, 6, extra=1.0)
    assert len(spots) >= 3 * N
    for k, p in enumerate(rnd.sample(spots, len(spots))[:3 * N]):
        elements.atom(atoms, p, "O" if k % 3 == 0 else "H", r=0.34 if k % 3 == 0 else 0.22, show="none")
    level = 4.5                                              # lower than true: a flat net of sixes has too much room
    places = fill((0.5, 0.5, S - 0.5, level - 0.5), 1.26, 9, extra=1.02)
    assert len(places) >= N
    liquid.segment((-0.1, level), (S + 0.1, level), color="muted", width=1.0)
    for p in places[:N]:
        water(liquid, p, 360 * rnd.random(), r=0.34)
    places = fill((0.75, 0.75, S - 0.75, S - 0.75), 1.5, 3, extra=1.15)[:N]
    assert len(places) == N
    for p in places:
        water(large, p, 360 * rnd.random(), r=0.52)
    for c, words in ((ice, "ice"), (atoms, ""), (liquid, ""), (large, "")):
        c.path([(-0.1, S + 0.1), (-0.1, -0.1), (S + 0.1, -0.1), (S + 0.1, S + 0.1)], width=1.0)
        c.caption = words
        c.view(-0.25, S + 0.25, -0.25, S + 0.25)
