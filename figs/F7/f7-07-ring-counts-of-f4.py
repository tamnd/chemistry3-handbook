"""F7, Chapter 7, fig:apt-ring. The counts of F4 for a ring with two or three groups, as means over the twelve turns of a hexagon."""

from _f7_07 import DARK, KIND, after, drawings, move, page, polar
from _f7_groups import BENZENE, CLASS, HEAD, act

from chb.figlib import FULL, figure

RING = {k: BENZENE[k] for k in range(6)}
CASES = (("AAHHHH", 3), ("AAAHHH", 3), ("AABHHH", 6), ("ABCHHH", 10))


@figure("f7-07-ring-counts-of-f4", size=(FULL, 2.9), kind="drawing",
        alt="Four lines, each with a hexagon and its groups. Two equal groups: 15 drawings, the numbers 15, 0, 0, 3, 3, 3 for the classes, 3 forms. Three equal groups: 20, 0, 2, 0, 4, 0, 3 forms. Two equal and a third one: 60, 0, 0, 0, 4, 0, 6 forms. Three different ones: 120, then zeros, 10 forms.")
def rings(c):
    page(c, FULL, 2.9)
    left, w, h, top = 3.0, 1.2, 1.55, 6.6
    for j, (many, name) in enumerate(HEAD["D6"]):
        c.label((left + (j + 0.5) * w, top + 0.4), move(name, many), pos="center", size="small", color=KIND[name[0]])
    c.text((11.75, top + 0.4), "forms", size="small")
    c.segment((0.1, top), (13.35, top), width=0.8)
    for i, (word, want) in enumerate(CASES):
        y = top - (i + 0.5) * h
        at = (1.35, y)
        c.path([polar(0.38, 60 * k, at) for k in range(6)], closed=True, color=DARK, width=1.1)
        for k, letter in enumerate(word):
            if letter != "H":
                c.segment(polar(0.38, 60 * k, at), polar(0.5, 60 * k, at), width=1.1)
                c.text(polar(0.67, 60 * k, at), letter, size="small", tick=True)
        values = []
        for moves in CLASS["D6"]:
            perm = tuple(min(range(6), key=lambda j: sum((a - b) ** 2 for a, b in zip(RING[j], act(moves[0], RING[k]), strict=True))) for k in range(6))
            values.append(sum(after(d, perm) == d for d in drawings(word)))
        total = sum(n * v for (n, _), v in zip(HEAD["D6"], values, strict=True))
        assert total == 12 * want
        for j, v in enumerate(values):
            c.label((left + (j + 0.5) * w, y), str(v), pos="center", color="ink" if v else "mutedtext")
        c.label((11.75, y), rf"\tfrac{{{total}}}{{12}} = {want}", pos="center")
        c.segment((0.1, y - h / 2), (13.35, y - h / 2), color="light", width=0.7)
