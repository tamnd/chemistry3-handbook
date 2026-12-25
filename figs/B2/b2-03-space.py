"""B2, Chapter 3, fig:adp-turn-atp. ATP and two magnesium ions from the crystal 4DH3 of the Protein Data Bank. The still twin of
interactive/turn-atp. The places are those of data/B2/atp-in-a-crystal, turned so that the long axis of the molecule lies across."""

import math

from _b2_03 import DATA, FULL, GREY, METAL, PHOSPHATE, _rows, figure, near, page, tint, words
from chb.figlib import elements, models
from chb.figlib.tikz import FILL

COLOURS = "real"
# The places in angstroms from the middle. The hydrogens are left out.
ATOMS = {"Mg1": (6.018, -1.562, 0.736), "Mg2": (3.598, 1.662, 1.545), "PG": (6.384, 1.291, 0.119), "O1G": (6.925, 2.333, -0.835),
         "O2G": (6.108, 1.879, 1.487), "O3G": (7.356, 0.156, 0.174), "PB": (4.519, -0.306, -1.717), "O1B": (4.694, -1.702, -1.25),
         "O2B": (5.178, 0.121, -2.99), "O3B": (4.906, 0.751, -0.474), "PA": (1.686, -0.417, -0.818), "O1A": (1.366, -1.886, -0.822),
         "O2A": (1.931, 0.235, 0.493), "O3A": (2.907, -0.113, -1.885), "O5'": (0.465, 0.382, -1.506), "C5'": (0.65, 1.754, -1.852),
         "C4'": (-0.589, 2.578, -1.533), "O4'": (-1.783, 1.988, -2.094), "C3'": (-0.915, 2.761, -0.046), "O3'": (-0.048, 3.717, 0.592),
         "C2'": (-2.366, 3.159, -0.157), "O2'": (-2.478, 4.548, -0.529), "C1'": (-2.907, 2.278, -1.258), "N9": (-3.486, 0.978, -0.783),
         "C8": (-2.837, -0.177, -0.438), "N7": (-3.708, -1.15, -0.063), "C5": (-4.943, -0.618, -0.165), "C6": (-6.34, -1.06, 0.064),
         "N6": (-6.595, -2.321, 0.495), "N1": (-7.356, -0.168, -0.165), "C2": (-7.136, 1.097, -0.595), "N3": (-5.894, 1.572, -0.831),
         "C4": (-4.783, 0.787, -0.639)}
KIND = {n: "Mg" if n.startswith("Mg") else n[0] for n in ATOMS}
NAMES = list(ATOMS)
BONDS = [(a, b) for i, a in enumerate(NAMES) for b in NAMES[i + 1:] if "Mg" not in KIND[a] + KIND[b] and math.dist(ATOMS[a], ATOMS[b]) < 1.75]
HOLD = [(a, b) for a in ("Mg1", "Mg2") for b in NAMES[2:] if math.dist(ATOMS[a], ATOMS[b]) < 2.7]
assert len(BONDS) == 33 and len(HOLD) == 5
REAL = {r["atom"]: tuple(float(r[k]) for k in "xyz") for r in _rows("atp-in-a-crystal/extract/atoms.csv") if r["part"] == "ATP"}
for _a, _b in (("PG", "N6"), ("PA", "O2'"), ("O1G", "C2")):
    near(math.dist(ATOMS[_a], ATOMS[_b]) - math.dist(REAL[_a], REAL[_b]), 0, 2)
CHAIN = [n for n in NAMES if n[0] == "P" or (n[0] == "O" and n[-1] in "GBA")]
assert len(CHAIN) == 12 and DATA.exists()
TURN, TILT, SCALE, AT, EYE = 0, 0, 0.72, (6.6, 3.55), 14.0


def spot(p):
    q = models.view(p, TURN, TILT)
    f = EYE / (EYE - q[2])
    return AT[0] + SCALE * f * q[0], AT[1] + SCALE * f * q[1], float(q[2])


@figure("b2-03-turn-atp", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="A model of balls and sticks. At the left a flat system of two rings with nitrogen atoms, in the middle a ring of five with oxygen, the sugar, and at the right three "
            "phosphorus atoms in a bent row with oxygen atoms around them, on a light patch. Two magnesium ions stand beside the chain, with dashed lines to oxygen atoms.")
def space(c):
    page(c, FULL, 2.9)
    at = {n: spot(p) for n, p in ATOMS.items()}
    size = {n: 0.36 if KIND[n] == "Mg" else 0.25 if KIND[n] == "P" else 0.2 for n in NAMES}
    for n in CHAIN:
        c.circle(at[n][:2], 0.5, fill=tint(PHOSPHATE, 0.82), color=None, layer=FILL)
    parts = []
    for a, b in BONDS + HOLD:
        far = math.dist(ATOMS[a], ATOMS[b])
        ends = [spot(tuple(p + (q - p) * k for p, q in zip(ATOMS[a], ATOMS[b], strict=True))) for k in (0.9 * size[a] / SCALE / far, 1 - 0.9 * size[b] / SCALE / far)]
        held = (a, b) in HOLD
        parts.append((min(at[a][2], at[b][2]) - 0.4 if held else (at[a][2] + at[b][2]) / 2,
                      lambda p=ends[0], q=ends[1], held=held: c.segment(p[:2], q[:2], color=METAL if held else "ink", width=1.1 if held else 1.5, dash="dashed" if held else "solid")))
    for n in NAMES:
        parts.append((at[n][2], lambda n=n: elements.atom(c, at[n][:2], KIND[n], size[n], "symbol")))
    for _, paint in sorted(parts, key=lambda q: q[0]):
        paint()
    words(c, 2.0, 0.5, "ring system", GREY)
    words(c, 5.6, 0.5, "sugar", GREY)
    words(c, 10.4, 0.5, "three phosphates and magnesium", PHOSPHATE)
