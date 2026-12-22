"""P2, Chapter 8, fig:pro-proton-relay. The charge runs along a chain of five water molecules, in four moments.

The still picture of interactive/proton-relay. The chain is drawn flat and straight. The lengths, 2.8 angstroms from O
to O and 1.0 from O to H, are choices for the drawing.
"""

import math

from _p2_08 import PROTON, sticks

from chb.figlib import FULL, figure, tint
from chb.figlib.tikz import FILL

OO, OH, LEAN = 2.8, 1.0, 10.0                          # angstroms, angstroms, degrees of the zigzag
N, MARKED = 5, 1                                       # the molecules, and the bridge whose proton is marked


def oxygen(i):
    return i * OO * math.cos(math.radians(LEAN)), (0.5 if i % 2 else -0.5) * OO * math.sin(math.radians(LEAN))


def bridge(i, u):
    """The proton between O number i and the next one: u = 0 at the first, u = 1 at the second."""
    (x0, y0), (x1, y1) = oxygen(i), oxygen(i + 1)
    t = (OH + u * (OO - 2 * OH)) / OO
    return x0 + t * (x1 - x0), y0 + t * (y1 - y0)


def chain(t):
    """The atoms and the bonds after t steps of the charge: 5 O, 4 protons on bridges, 5 to the side, 2 at the ends."""
    u = [min(1.0, max(0.0, t - i)) for i in range(N - 1)]
    atoms = [("O", *oxygen(i)) for i in range(N)] + [("H", *bridge(i, u[i])) for i in range(N - 1)]
    bonds = [(i if u[i] < 0.5 else i + 1, N + i, 1) for i in range(N - 1)]
    for i in range(N):                                 # the H beside the chain, at 105 degrees from the bond in it
        x, y = oxygen(i)
        s = 1 if i % 2 else -1
        left = u[i - 1] if i else 1.0 - 0.5 * min(1.0, t)
        a = math.radians(s * (105 - 30 * left))
        atoms.append(("H", x + OH * math.cos(a), y + OH * math.sin(a)))
        bonds.append((i, len(atoms) - 1, 1))
    for i, a in ((0, 172.0), (N - 1, 8.0)):
        x, y = oxygen(i)
        atoms.append(("H", x + OH * math.cos(math.radians(a)), y + OH * math.sin(math.radians(a))))
        bonds.append((i, len(atoms) - 1, 1))
    return atoms, bonds


for t in (0, 1, 2, 4):                                 # one molecule has three H, and each other one has two
    held = [sum(1 for a, _, _ in chain(t)[1] if a == i) for i in range(N)]
    assert held == [3 if i == t else 2 for i in range(N)]


@figure("p2-08-proton-relay", size=(FULL, 3.55), kind="particles",
        alt="Four rows, each with the same chain of five water molecules. In the first row the molecule at the left end "
            "has three hydrogen atoms and a plus sign. In the second row the second molecule has the plus sign, in the "
            "third row the third one, and in the last row the molecule at the right end. The marked proton moved once, "
            "from the second molecule to the third.")
def proton_relay(c):
    for row, (t, words) in enumerate(((0, "start"), (1, "after 1 step"), (2, "after 2 steps"), (4, "after 4 steps"))):
        at = (0.0, -3.15 * row)
        atoms, bonds = chain(t)
        x, y = oxygen(t)
        c.circle((x, at[1] + y), 1.42, n=72, fill=tint(PROTON, 0.88), color=None, layer=FILL)
        for i in range(N - 1):
            (ox, oy), (hx, hy), (px, py) = oxygen(i), atoms[N + i][1:], oxygen(i + 1)
            a, b = ((hx, hy), (px, py)) if t <= i else ((ox, oy), (hx, hy))
            r0, r1 = (0.34, 0.5) if t <= i else (0.5, 0.34)
            d = math.dist(a, b)
            p, q = ((a[0] + s * (b[0] - a[0]), at[1] + a[1] + s * (b[1] - a[1])) for s in (r0 / d, 1 - r1 / d))
            c.segment(p, q, color="muted", width=0.9, dash="dotted")
        sticks(c, atoms, bonds, at=at, moving=(N + MARKED,))
        c.label((x + 0.75, at[1] + y + (0.62 if t % 2 == 0 else -0.62)), "+", pos="center")
        c.text((-1.75, at[1]), words, pos="left")
    c.view(-5.3, 12.7, -11.2, 1.55)
