"""B1, Chapter 4, fig:pep-turn. An alanine between two links, at a pair of angles that fits and at one that does not."""

import numpy as np
from _b1 import STRUT, cross, hook, page
from _b1_03 import balls
from _b1_04 import BONDS, bumps, element, two_links
from chb.figlib import FULL, figure

COLOURS = "real"
HB = (("HB1", "B"), ("HB2", "B"), ("HB3", "B"))
DOUBLE = {("O0", "C0"), ("O", "C")}
VIEW = (-80, -30)                                            # turn and tilt: the largest gaps between the atoms on the page
NAMES = ["A0", "C0", "O0", "N", "HN", "A", "HA", "B", "C", "O", "N2", "H2", "A2"]


def model(phi, psi):
    x = two_links(phi, psi)
    atoms = [(element(n), *x[n]) for n in NAMES]
    bonds = [(NAMES.index(a), NAMES.index(b), 2 if (a, b) in DOUBLE else 1) for a, b in BONDS if a in NAMES and b in NAMES]
    return atoms, bonds


@figure("b1-04-turn-phi-psi", size=(FULL, 2.9), kind="molecule-3d",
        alt="Two ball models of an alanine between two links. Left, with phi minus 65 and psi minus 40, and a hook: no line, all atoms have room. Right, with the same phi and psi "
            "minus 140, and a cross: a red line joins the two oxygen atoms, which are only 2.5 angstrom apart.")
def draw(c):
    page(c, FULL, 2.9)
    for x, phi, psi in ((3.4, -65, -40), (10.1, -65, -140)):
        atoms, bonds = model(phi, psi)
        p = np.array([a[1:] for a in atoms])
        p -= (p.min(axis=0) + p.max(axis=0)) / 2
        atoms = [(a[0], *q) for a, q in zip(atoms, p)]
        at = balls(c, atoms, bonds, x, 3.75, *VIEW, scale=0.92)
        found = bumps(phi, psi)
        assert (len(found) == 0) == (psi == -40)
        if found:
            assert [(a, b, round(r, 1)) for a, b, r in found] == [("O", "O0", 2.5)]
        for a, b, _ in found:
            c.segment(at[NAMES.index(a)], at[NAMES.index(b)], color="#DC2626", width=2.6)
        c.text((x, 0.35), STRUT + rf"$\varphi = {phi}^\circ$, $\psi = {psi}^\circ$")
        (cross if found else hook)(c, x - 2.6, 0.4, 0.2)
