"""F4, Chapter 7, fig:arr-lost. The second arrow was forgotten: 32 electrons before the step and 30 after it."""

import numpy as np
from _f4_arrows import PT, WRONG, arrow, outer, put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules
from chb.mechanism import Mechanism, State

H = 1.6
LINES = 2 * (3 + 1 + 1 + 2)              # electrons in the lines of the wrong product: three C-H, C-C, C-O and C=O
WATER = 8


@figure("f4-07-lost-electrons", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: acetic acid and the hydroxide ion with one arrow only, from the lone pair to the hydrogen atom: 32 electrons, "
            "charge minus 1. Right: the products as they were drawn. One oxygen atom has a single bond, two lone pairs and a "
            "plus sign, and a ring marks the place of the missing pair: 30 electrons, charge plus 1.")
def lost_electrons(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    first = m.states[0]
    one = Mechanism(m.id, m.name, [State(first.mol, first.index, first.arrows[:1])])
    y, b = 2.2, 0.92
    d, _ = put(c, one, 1, 0.2, y, bond=b, letters=(1,))
    x = d.box[2] + 0.25
    arrow(c, "one-way", (x, y), 0.75)
    at = {n: np.array([x + 2.45, y - 0.1]) + b * np.array(p)
          for n, p in (("Me", (-0.866, -0.5)), ("C", (0, 0)), ("O2", (0, 1)), ("O", (0.866, -0.5)))}

    def line(p, q, shift=0.0):
        u = (at[q] - at[p]) / np.linalg.norm(at[q] - at[p])
        n = shift * np.array([-u[1], u[0]])
        c.segment(at[p] + n, at[q] - 0.2 * u + n, width=0.8)

    line("C", "Me")
    line("C", "O")
    line("C", "O2", 0.05)
    line("C", "O2", -0.05)
    for n, sym, hs in (("Me", "C", 3), ("O2", "O", 0), ("O", "O", 0)):
        molecules._letters(c, at[n], sym, hs, "left")
    lone = [("O2", 150), ("O2", 30), ("O", -90), ("O", 0)]
    for n, a in lone:
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        v = 1.7 * PT * np.array([-u[1], u[0]])
        for s in (1, -1):
            c.point(tuple(at[n] + 0.25 * u + s * v), color="#C30503", r=0.85)
    after, bring = LINES + 2 * len(lone) + WATER, outer(first.mol) + first.mol.charge
    assert (outer(first.mol), after, bring - after) == (32, 30, 1)
    c.label(tuple(at["O"] + [0.33, 0.29]), "+", pos="center", color=WRONG)
    c.circle(tuple(at["O"] + [0.0, 0.29]), 0.13, color=WRONG, width=0.9)
    water = np.array([at["O"][0] + 1.55, y - 0.1])
    h1, o, h2 = water, water + b * np.array([0.866, 0.5]), water + b * np.array([1.732, 0])
    for p, sym in ((h1, "H"), (o, "O"), (h2, "H")):
        molecules._letters(c, p, sym)
    for p in (h1, h2):
        u = (p - o) / np.linalg.norm(p - o)
        c.segment(o + 0.2 * u, p - 0.2 * u, width=0.8)
    for a in (125, 55):
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        v = 1.7 * PT * np.array([-u[1], u[0]])
        for s in (1, -1):
            c.point(tuple(o + 0.25 * u + s * v), color="#C30503", r=0.85)
    c.text((d.box[0] + 1.3, 0.4), "32 electrons, charge $-1$", color="muted", pos="right", gap=0)
    c.text((x + 1.75, 0.4), "30 electrons, charge $+1$", color=WRONG, pos="right", gap=0)
