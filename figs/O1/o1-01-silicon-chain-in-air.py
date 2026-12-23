"""O1, Chapter 1, fig:car-silicon. A water molecule comes from the side to a carbon and to a silicon atom in a chain. The circles
have the covalent radii of Cordero and co-authors, and the bonds are their sums, all to one scale. The chains are pressed flat."""

import numpy as np
from _o1_01 import CENTRE, STRUT, WRONG, cross, hook, page

from chb.figlib import FULL, figure, tint

R = {"H": 31, "C": 76, "O": 66, "Si": 111}                # pm
INK = {"C": "#4B5563", "Si": "#A8763E", "H": "#94A3B8", "O": "#C1121F"}


def chain(sym):
    """Three atoms of the chain with a hydrogen over and under each, and one at each end. The middle atom lies at zero."""
    step, up = 2 * R[sym], R[sym] + R["H"]
    return ([((k * step, 0), sym) for k in (-1, 0, 1)] + [((k * step, s * up), "H") for k in (-1, 0, 1) for s in (-1, 1)]
            + [((s * (step + up), 0), "H") for s in (-1, 1)])


def nearest(sym):
    """The place nearest to the middle atom at which an oxygen atom touches none of the others."""
    best = None
    for a in np.radians(np.arange(5, 86, 0.5)):
        d = R[sym] + R["O"]
        while min(np.hypot(d * np.cos(a) - u, d * np.sin(a) - v) - R[s] for (u, v), s in chain(sym) if (u, v) != (0, 0)) < R["O"]:
            d += 1
        if best is None or d <= best[1]:                  # the steepest of the angles that are equally good
            best = (a, d)
    return best


@figure("o1-01-silicon-chain-in-air", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two chains with all their hydrogens, pressed flat and drawn to one scale. Left, three carbon atoms. The water molecule stops at two hydrogens, "
            "and its oxygen atom stays farther from the carbon than a bond is long. Right, three silicon atoms. They are larger, "
            "and between two hydrogens the oxygen atom reaches the silicon atom in the middle.")
def silicon(c):
    page(c, FULL, 2.2)
    k = 0.0078
    for sym, x0, words in (("C", 2.85, "the hydrogens are in the way"), ("Si", 9.55, "there is room")):
        mid = np.array([x0, 2.72])
        a, d = nearest(sym)
        o = d * np.array([np.cos(a), np.sin(a)])
        water = [(tuple(o + (R["O"] + R["H"]) * np.array([np.cos(b), np.sin(b)])), "H") for b in np.radians((90 - 52.2, 90 + 52.2))]
        for (u, v), s in chain(sym) + [(tuple(o), "O"), *water]:
            p = mid + k * np.array([u, v])
            c.circle(p, k * R[s], fill=tint(INK[s], 0.55), color=INK[s], width=1.0)
            c.text(p + ([0, 0.06] if s == "O" else [0, 0]), rf"\textbf{{{s}}}")
        u = -o / d                                         # the free pair looks at the middle atom
        n = np.array([-u[1], u[0]])
        for e in (-1, 1):
            c.circle(mid + k * (o + 47 * u) + e * 0.08 * n, 0.045, n=20, fill=WRONG, color=None)
        fits = d <= R[sym] + R["O"] + 1
        assert fits == (sym == "Si") and all(np.hypot(p[0] - q[0], p[1] - q[1]) > 2 * R["H"] for p, _ in water for q, s in chain(sym) if s == "H")
        others = [np.hypot(o[0] - q[0], o[1] - q[1]) for q, s in chain(sym) if s == sym and q != (0, 0)]
        assert min(others) >= d - 0.5
        left = x0 - 2.5
        (hook if fits else cross)(c, left, 0.72, colour=CENTRE if fits else WRONG)
        c.text((left + 0.3, 0.72), STRUT + words, pos="right", gap=0, color=CENTRE if fits else WRONG)
        c.text((left + 0.3, 0.26), STRUT + f"nearest: {d} pm. A bond needs {R[sym] + R['O']} pm", pos="right", gap=0, color="mutedtext")
    c.segment((5.95, 0.3), (5.95, 5.3), color="light", width=0.8)
