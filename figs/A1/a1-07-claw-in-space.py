"""A1, Chapter 7, fig:edt-claw-in-space. One EDTA round a cobalt ion, from the crystal in entry 1551607 of the Crystallography Open
Database, with one of its rings of five atoms on a light patch. The still twin of interactive/claw-in-space."""

import math

from _a1_07 import CA, STRUT, page, tint

from chb.figlib import WIDE, elements, figure, models
from chb.figlib.tikz import FILL

COLOURS = "real"
# The places in angstroms from cobalt. The hydrogens are left out.
ATOMS = {"Co1": (0.0, 0.0, 0.0), "N1": (-0.897, 0.971, 1.408), "C1": (-2.282, 1.224, 0.88), "C2": (-2.142, 1.609, -0.575),
         "N2": (-1.377, 0.507, -1.243), "C3": (-0.8, 0.097, 2.603), "C4": (0.579, -0.54, 2.588), "O1": (1.171, -0.559, 1.446),
         "O2": (1.049, -1.007, 3.625), "C5": (-0.157, 2.258, 1.639), "C6": (0.959, 2.451, 0.654), "O3": (1.037, 1.564, -0.282),
         "O4": (1.724, 3.409, 0.764), "C7": (-2.237, -0.695, -1.511), "C8": (-1.987, -1.794, -0.502), "O5": (-0.977, -1.588, 0.302),
         "O6": (-2.677, -2.8, -0.493), "C9": (-0.656, 0.893, -2.481), "C10": (0.5, -0.101, -2.641), "O7": (0.848, -0.736, -1.561),
         "O8": (1.026, -0.29, -3.743)}
TEETH = ("N1", "N2", "O1", "O3", "O5", "O7")
RINGS = (("N1", "C1", "C2", "N2"), ("N1", "C3", "C4", "O1"), ("N1", "C5", "C6", "O3"), ("N2", "C7", "C8", "O5"), ("N2", "C9", "C10", "O7"))
TURN, TILT, SCALE, AT = 60, 80, 0.86, (4.9, 3.75)
EYE = 16.0
NAMES = list(ATOMS)
BONDS = [(a, b) for i, a in enumerate(NAMES) for b in NAMES[i + 1:] if math.dist(ATOMS[a], ATOMS[b]) < (2.2 if a == "Co1" else 1.7)]
assert sorted(b for a, b in BONDS if a == "Co1") == sorted(TEETH) and len(BONDS) == 25
for ring in RINGS:
    way = ("Co1", *ring, "Co1")
    assert all((a, b) in BONDS or (b, a) in BONDS for a, b in zip(way, way[1:], strict=False))


def between(a, b, short, long):
    """The part of the stick from a to b that is outside the two balls, in angstroms."""
    u, v = ATOMS[a], ATOMS[b]
    far = math.dist(u, v)
    return tuple(tuple(p + (q - p) * k / far for p, q in zip(u, v, strict=True)) for k in (short / SCALE, far - long / SCALE))


def spot(p):
    q = models.view(p, TURN, TILT)
    f = EYE / (EYE - q[2])
    return AT[0] + SCALE * f * q[0], AT[1] + SCALE * f * q[1], float(q[2])


@figure("a1-07-claw-in-space", size=(WIDE, 2.95), aspect="auto", kind="molecule-3d",
        alt="A model of balls and sticks. A cobalt ion is in the middle, and one EDTA is wrapped round it. Two nitrogens and four oxygens hold the ion from six sides. A light "
            "patch marks one of the rings: cobalt, nitrogen, carbon, carbon, oxygen.")
def space(c):
    page(c, WIDE, 2.95)
    at = {n: spot(p) for n, p in ATOMS.items()}
    kind = {n: n.rstrip("0123456789") for n in NAMES}
    size = {n: 0.4 if n == "Co1" else 0.27 if n in TEETH else 0.21 if kind[n] == "C" else 0.23 for n in NAMES}
    lit = ("Co1", *RINGS[1])
    c.polygon([at[n][:2] for n in lit], fill=tint(CA, 0.72), color=CA, width=5.0, layer=FILL)
    parts = []
    for a, b in BONDS:
        held = a == "Co1"
        p, q = (spot(e) for e in between(a, b, size[a] * 0.9, size[b] * 0.9))
        parts.append(((p[2] + q[2]) / 2, lambda p=p, q=q, held=held: c.segment(p[:2], q[:2], color="muted" if held else "ink", width=3.0 if held else 1.5)))
    for n in NAMES:
        parts.append((at[n][2], lambda n=n: elements.atom(c, at[n][:2], kind[n], size[n], "symbol" if size[n] > 0.22 else "none")))
    for _, paint in sorted(parts, key=lambda q: q[0]):
        paint()
    c.text((5.4, 0.2), STRUT + "blue patch: one ring of five atoms", color=CA)
