"""A1, Chapter 8, fig:rdx-coil. Five turns of a starch chain, one ball for each unit of glucose, with a row of iodine in the tunnel. The still twin
of interactive/coil-of-starch, with the same places: six units and 8 angstroms for a turn, and 3.1 angstroms between two iodine atoms."""

import math

from _a1_08 import STRUT, page

from chb.figlib import WIDE, figure, models

COLOURS = "real"
H = 2.0
TURNS, PER_TURN, RISE, RADIUS = 5, 6, 8.0, 5.6         # angstroms, for the eye
PAIRS, APART = 6, 3.1
UNITS = [(RISE * (k / PER_TURN - TURNS / 2), RADIUS * math.cos(2 * math.pi * k / PER_TURN), RADIUS * math.sin(2 * math.pi * k / PER_TURN))
         for k in range(TURNS * PER_TURN + 1)]
ATOMS = [(APART * (k - PAIRS + 0.5), 0.0, 0.0) for k in range(2 * PAIRS)]
assert len(UNITS) == 31 and ATOMS[-1][0] < RISE * TURNS / 2


@figure("a1-08-coil-of-starch", size=(WIDE, H), aspect="auto", kind="molecule-3d",
        alt="A chain of 31 green balls winds in five turns around an empty tunnel that lies on its side. Twelve violet balls in a row, the iodine, lie in the tunnel.")
def coil(c):
    page(c, WIDE, H)
    s, mid, turn, tilt, parts = 0.232, (5.4, 2.95), 15, 14, []

    def at(p):
        q = models.view(p, turn, tilt)
        return (mid[0] + s * q[0], mid[1] + s * q[1]), q[2]
    fine = [(RISE * (t - TURNS / 2), RADIUS * math.cos(2 * math.pi * t), RADIUS * math.sin(2 * math.pi * t)) for t in (k / 48 for k in range(48 * TURNS + 1))]
    for a, b in zip(fine, fine[1:], strict=False):
        (p, z), (q, zz) = at(a), at(b)
        parts.append(((z + zz) / 2 - 0.01, lambda p=p, q=q, z=(z + zz) / 2: c.segment(p, q, color="#3F6A2C" if z > 0 else "#9DB88E", width=3.0)))
    for u in UNITS:
        p, z = at(u)
        parts.append((z + 1.5, lambda p=p, z=z: c.circle(p, 0.22, n=32, fill="#6FA053" if z > 0 else "#C9DABF", color="#33561F" if z > 0 else "#8FA982", width=0.8)))
    for u in ATOMS:
        p, z = at(u)
        parts.append((z, lambda p=p: c.circle(p, 0.34, n=32, fill="#7B3F8C", color="#3B1447", width=0.8)))
    for _, draw in sorted(parts, key=lambda part: part[0]):
        draw()
    c.text((2.6, 0.5), STRUT + "green: units of glucose", color="#33561F")
    c.text((8.3, 0.5), STRUT + "violet: atoms of iodine", color="#5B2A6B")
