"""M2, Chapter 2: the figures of the opening and of the cell of sucrose."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_02 import (
    AXIS,
    FIRST,
    GREY,
    Cell,
    Space,
    atoms,
    bonds,
    molecule,
    page,
    record,
    sign,
    words,
)
from chb.figlib import FULL, figure, tint

SUGAR = 3500015
LIST = [a for a in atoms(SUGAR) if a[1] != "H"]
PAIRS = bonds(LIST, SUGAR)
assert len(atoms(SUGAR)) == 45 and len(LIST) == 23 and len(PAIRS) == 24          # two rings: one bond more than atoms


def turned(places, push=(1.0, 0.0, 1.0)):
    """The copy that the screw makes, moved by whole edges."""
    return [(n, e, np.array([-p[0], p[1] + 0.5, -p[2]]) + np.array(push)) for n, e, p in places]


def cell(c, scale, at, second=True, turn=-20.0, tilt=12.0, r=0.1, width=1.9, axis=False, names=True):
    s = Space(Cell.of(SUGAR, up="b"), scale, at, turn, tilt)
    s.frame()
    molecule(s, LIST, PAIRS, r, 0.0, width)
    if second:
        copy = turned(LIST, (1.0, 0.0 if np.mean([p[1] for _, _, p in LIST]) < 0.5 else -1.0, 1.0))
        molecule(s, copy, PAIRS, r, 0.55, width)
    if axis:
        s.line((0.5, -0.14, 0.5), (0.5, 1.14, 0.5), AXIS, 1.3)
    s.draw(c)
    if names:
        s.names(c)
    return s


@figure("m2-02-opening-a-short-symbol", size=(FULL, 3.0), kind="drawing",
        alt="Left: a card with lines from the record of sucrose. The line P 1 21 1 is marked. Below stand the edges, the angle beta and the "
            "first atoms with their places, up to line 45. Right: a slanted box, the cell, with two molecules of sucrose, one dark and one light.")
def opening(c):
    page(c, FULL, 3.0)
    c.rounded_rect(0.1, 0.35, 5.75, 7.3, 0.15, color=GREY, width=0.8, fill="#FBF8F1")
    r = record(SUGAR)
    head = [("symbol", r["symbol"]), ("a", f"{float(r['a']):.3f} Å"), ("b", f"{float(r['b']):.3f} Å"), ("c", f"{float(r['c']):.3f} Å"), ("beta", f"{float(r['beta']):.2f}°")]
    c.rounded_rect(0.25, 6.45, 5.6, 7.05, 0.1, color=AXIS, width=1.4, fill=tint(AXIS, 0.9))
    for i, (k, v) in enumerate(head):
        y = 6.75 - 0.52 * i - (0.1 if i else 0)
        words(c, 0.45, y, k, pos="right", colour="mutedtext", gap=0)
        words(c, 2.2, y, v, pos="right", gap=0)
    c.segment((0.3, 4.12), (5.55, 4.12), color=GREY, width=0.5)
    first = atoms(SUGAR)
    show = [(str(i + 1), first[i][0], first[i][2]) for i in (0, 1, 2, 3)] + [None, ("45", first[44][0], first[44][2])]
    for i, row in enumerate(show):
        y = 3.75 - 0.52 * i
        if row is None:
            for k in range(3):
                c.circle((0.7 + 0.18 * k, y), 0.03, fill=GREY, color=None)
            continue
        words(c, 0.45, y, row[0], pos="right", colour="mutedtext", gap=0)
        words(c, 1.15, y, row[1], pos="right", gap=0)
        for j, p in enumerate(row[2]):
            words(c, 3.25 + 1.13 * j, y, f"{p:.3f}".replace("-", "$-$"), pos="left", gap=0)
    words(c, 2.9, 0.62, "45 lines", colour=GREY)
    cell(c, 0.0047, (9.75, 4.1), r=0.1)


@figure("m2-02-one-molecule-two-places", size=(FULL, 3.4), kind="crystal",
        alt="The cell of sucrose twice. Left with the one molecule of the list. Right with an upright axis through the middle of the cell and "
            "a second, lighter molecule, turned by half a round and pushed up by half of the edge b.")
def two(c):
    page(c, FULL, 3.4)
    for x, second in ((3.3, False), (10.1, True)):
        s = cell(c, 0.0046, (x, 4.55), second=second, axis=second, r=0.1)
        if second:
            sign(c, s.xy((0.5, 1.17, 0.5)), 2, 0.15)
            c.label((s.xy((0.5, 1.17, 0.5))[0] + 0.42, s.xy((0.5, 1.17, 0.5))[1] + 0.05), "2_1", pos="center", color=AXIS)
    words(c, 3.3, 0.55, "the list: 45 atoms")
    words(c, 10.1, 0.55, "with the screw: 90 atoms")


@figure("m2-02-three-views-a-sugar-crystal", size=(FULL, 2.7), kind="three-views",
        alt="Three fields. Left a clear block with flat faces. Middle rows of sugar molecules, each second one light and turned over. Right the "
            "symbol P 2 1 in large letters and the two moves below it.")
def views(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("what you see", "the particles", "the symbols")):
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 0.75, x + 4.2, 6.7, 0.15, color=GREY, width=0.7, fill="#F6F8FA" if k == 0 else "#FFFFFF")
        words(c, x + 2.1, 0.38, name, colour="mutedtext")
    P = {k: np.array(v, float) for k, v in {"a": (0.9, 2.0), "b": (2.5, 1.45), "c": (3.45, 2.35), "d": (3.45, 4.7), "e": (2.5, 4.05), "f": (0.9, 4.45), "g": (1.5, 5.5), "h": (2.75, 5.75)}.items()}
    for ks, f in (("abef", "#E6EEF5"), ("bcde", "#CBDAE7"), ("fedhg", "#F4F8FB")):
        c.path([tuple(P[k]) for k in ks], closed=True, fill=f, color="ink", width=0.8)
    up = -1.0 if np.mean([p[1] for _, _, p in LIST]) >= 0.5 else 0.0
    s = Space(Cell.of(SUGAR, up="b"), 0.0021, (6.7, 3.72), 0.0, 0.0, centre=(1.0, 1.0, 0.5))
    for i in range(2):
        for j in (0, 1):
            here = [(n, e, p + np.array([i, j, 0])) for n, e, p in LIST]
            molecule(s, here, PAIRS, 0.055, 0.0, 1.0)
            molecule(s, turned(here, (1.0 + 2 * i, up, 1.0)), PAIRS, 0.055, 0.55, 1.0)
    s.draw(c)
    x = 11.2
    c.label((x, 5.2), r"P\,2_1", pos="center", color=FIRST, size="huge")
    c.label((x, 3.3), r"x,\ y,\ z", pos="center")
    c.label((x, 2.2), r"-x,\ y+\tfrac12,\ -z", pos="center")
    c.path([(x, 3.0), (x, 2.6)], color=AXIS, width=1.1, arrow="->")

