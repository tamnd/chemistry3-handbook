"""O1, Chapter 1, fig:car-silicon. A visitor comes to a carbon and to a silicon atom in a chain. The circles have the covalent
radii of Cordero and co-authors, and the bonds are their sums, all to one scale."""

import numpy as np
from _o1_01 import CENTRE, STRUT, WRONG, hook, cross, page

from chb.figlib import FULL, figure, tint

R = {"H": 31, "C": 76, "O": 66, "Si": 111}                # pm
INK = {"C": "#4B5563", "Si": "#A8763E", "H": "#94A3B8", "O": "#C1121F"}


def nearest(sym):
    """The angle in the middle of the gap between the next atom of the chain and a hydrogen, and the smallest distance at which the
    oxygen atom touches neither of them."""
    chain, high = 2 * R[sym], R[sym] + R["H"]
    low, top = np.degrees(np.arcsin(R[sym] / chain)), 90 - np.degrees(np.arcsin(R["H"] / high))
    a = np.radians((low + top) / 2)
    d = R[sym] + R["O"]
    while min(np.hypot(d * np.cos(a) - chain, d * np.sin(a)) - R[sym], np.hypot(d * np.cos(a), d * np.sin(a) - high) - R["H"]) < R["O"]:
        d += 1
    return a, d


@figure("o1-01-silicon-chain-in-air", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Two chains, cut flat and drawn to one scale. Left, three carbon atoms with a hydrogen over and under the middle one. The oxygen atom of "
            "the visitor cannot come as near as a bond is long, for the neighbours are in the way. Right, three silicon atoms. They are larger, "
            "and between a hydrogen and the next silicon atom the oxygen atom fits.")
def silicon(c):
    page(c, FULL, 2.05)
    k = 0.0086
    for sym, x0, words in (("C", 2.95, "the neighbours are in the way"), ("Si", 9.4, "there is room")):
        mid = np.array([x0, 2.68])
        a, d = nearest(sym)
        balls = [((s * 2 * R[sym], 0), sym) for s in (-1, 0, 1)] + [((0, s * (R[sym] + R["H"])), "H") for s in (-1, 1)]
        for (u, v), s in balls:
            p = mid + k * np.array([u, v])
            c.circle(p, k * R[s], fill=tint(INK[s], 0.55), color=INK[s], width=1.0)
            c.text(p, rf"\textbf{{{s}}}")
        p = mid + k * d * np.array([np.cos(a), np.sin(a)])
        c.circle(p, k * R["O"], fill=tint(INK["O"], 0.7), color=INK["O"], width=1.0)
        c.text(p + [0.08, 0.05], r"\textbf{O}")
        u = -np.array([np.cos(a), np.sin(a)])
        n = np.array([-u[1], u[0]])
        for e in (-1, 1):
            c.circle(p + 0.36 * u * (k * R["O"] / 0.57) + e * 0.085 * n, 0.05, n=20, fill=WRONG, color=None)
        fits = d <= R[sym] + R["O"] + 1
        assert fits == (sym == "Si")
        (hook if fits else cross)(c, x0 - 2.6, 0.72, colour=CENTRE if fits else WRONG)
        c.text((x0 - 2.3, 0.72), STRUT + words, pos="right", gap=0, color=CENTRE if fits else WRONG)
        c.text((x0 - 2.3, 0.26), STRUT + f"nearest: {d} pm. A bond needs {R[sym] + R['O']} pm", pos="right", gap=0, color="mutedtext")
    c.segment((5.95, 0.3), (5.95, 4.95), color="light", width=0.8)
