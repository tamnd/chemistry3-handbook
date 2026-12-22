"""P2, Chapter 7, fig:cat-enzyme-pocket. Human catalase, Protein Data Bank entry 1DGB: one chain with its heme, and the pocket.

The places are those of the entry (data/P2/catalase-1dgb). The chain is drawn through the alpha carbon atoms and smoothed a
little. The dashed outline in the pocket is a molecule of peroxide at its true size; the entry has no peroxide."""

import csv

import numpy as np
from _p2_07 import PEROXIDE, YEAST

from chb.figlib import FULL, elements, figure, tint


def rows(path):
    with open(path, encoding="utf-8") as f:
        return [((r["residue"], int(r["number"]), r["atom"]), r["element"], np.array([float(r[k]) for k in "xyz"]))
                for r in csv.DictReader(f)]


CHAIN = np.array([p for _, _, p in rows("data/P2/catalase-1dgb/extract/chain.csv")])
ATOMS = {k: (e, p) for k, e, p in rows("data/P2/catalase-1dgb/extract/pocket.csv")}
HEME = {k: v for k, v in ATOMS.items() if k[0] == "HEM"}
IRON = ATOMS["HEM", 1200, "FE"][1]
SIDE = {"TYR": "OH", "HIS": "NE2", "ASN": "ND2"}
FAR = {r: float(np.linalg.norm(ATOMS[k][1] - IRON)) for r, a in SIDE.items() for k in ATOMS if k[0] == r and k[2] == a}
assert len(CHAIN) == 498 and round(FAR["TYR"], 1) == 1.7 and round(FAR["HIS"], 1) == 4.7, FAR

# The frame of the pocket: up is away from the plane of the heme, on the side of the histidine.
_ring = np.array([ATOMS["HEM", 1200, a][1] for a in ("NA", "NB", "NC", "ND")])
UP = np.linalg.svd(_ring - _ring.mean(0))[2][2]
UP *= np.sign(UP @ (ATOMS["HIS", 75, "NE2"][1] - IRON))
_across = ATOMS["HEM", 1200, "NC"][1] - ATOMS["HEM", 1200, "NA"][1]
_across -= UP * (UP @ _across)
ACROSS = _across / np.linalg.norm(_across)
FRAME = np.array([ACROSS, UP, np.cross(ACROSS, UP)])


def seen(p, turn, tilt):
    """A point in the frame of the pocket after a turn about UP and a tilt, as x, y and the depth toward the reader."""
    x, y, z = FRAME @ (np.asarray(p) - IRON)
    a, b = np.radians((turn, tilt))
    x, z = x * np.cos(a) + z * np.sin(a), z * np.cos(a) - x * np.sin(a)
    return np.array([x, y * np.cos(b) - z * np.sin(b), y * np.sin(b) + z * np.cos(b)])


def through(ps, n):
    """The points of a smooth curve (Catmull and Rom) through ps, with n steps from one to the next."""
    p = np.vstack([2 * ps[0] - ps[1], ps, 2 * ps[-1] - ps[-2]])
    out = [(2 * p[i] + (p[i + 1] - p[i - 1]) * t + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t ** 2
            + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * t ** 3) / 2
           for i in range(1, len(ps)) for t in np.arange(n) / n]
    return np.array([*out, ps[-1]])


def bonds(atoms):
    """Two atoms are bonded when they are nearer than 1.9 angstrom, or 2.1 with the iron."""
    keys = list(atoms)
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            if np.linalg.norm(atoms[a][1] - atoms[b][1]) < (2.1 if "FE" in (a[2], b[2]) else 1.9):
                yield a, b


assert len(list(bonds(HEME))) == 50                    # 43 atoms, 4 small rings, one large ring and four small ones with iron


def hue(symbol):
    return "ink" if symbol == "C" else "#B4552D" if symbol == "Fe" else elements.colour(symbol)


@figure("p2-07-enzyme-pocket", size=(FULL, 3.2), panels=2, share=False, kind="molecule-3d",
        alt="Left: one chain of human catalase as a thick thread that is folded many times into a lump, with the flat heme deep "
            "inside. Right: the pocket. The heme is seen nearly from its edge, with an iron atom in its middle. A tyrosine holds the "
            "iron from below. Above the iron is room for a molecule of peroxide, with a histidine and an asparagine over it.")
def enzyme_pocket(whole, near):
    # the chain, from back to front
    smooth = CHAIN.copy()
    smooth[1:-1] = (CHAIN[:-2] + 2 * CHAIN[1:-1] + CHAIN[2:]) / 4
    path = np.array([seen(p, 60, 10) for p in through(smooth, 2)])
    lo, hi = path[:, 2].min(), path[:, 2].max()
    parts = [((path[i][2] + path[i + 1][2]) / 2, path[i][:2], path[i + 1][:2], None) for i in range(len(path) - 1)]
    for a, b in bonds(HEME):
        p, q = seen(HEME[a][1], 60, 10), seen(HEME[b][1], 60, 10)
        parts.append(((p[2] + q[2]) / 2 + 8, p[:2], q[:2], "heme"))
    for z, p, q, what in sorted(parts, key=lambda t: t[0]):
        if what:
            whole.segment(p, q, color="#A3123A", width=2.2)
            continue
        k = (z - lo) / (hi - lo)
        whole.segment(p + (q - p) / 4, q - (q - p) / 4, color="white", width=3.4)
        whole.segment(p - (q - p) / 6, q + (q - p) / 6, color=tint(YEAST, 0.8 * (1 - k)), width=2.0)
    whole.caption = "one chain, 498 links"
    # the pocket
    show = {k: v for k, v in ATOMS.items() if k[0] == "HEM" or k[2] not in ("N", "C", "O")}
    spot = {k: seen(p, 25, 12) for k, (_, p) in show.items()}
    parts = []
    for a, b in bonds(show):
        p, q = spot[a], spot[b]
        m = (p + q) / 2
        parts += [((p + m)[2] / 2, p[:2], m[:2], hue(show[a][0])), ((q + m)[2] / 2, q[:2], m[:2], hue(show[b][0]))]
    for _, p, q, colour in sorted(parts, key=lambda t: t[0]):
        near.segment(p + (q - p) / 4, q - (q - p) / 4, color="white", width=4.0)
        near.segment(p - (q - p) / 12, q + (q - p) / 12, color=colour, width=2.4)
    iron = spot["HEM", 1200, "FE"][:2]
    near.circle(iron, 0.55, color="ink", width=0.6, fill="#B4552D")
    # peroxide: O-O 1.475 angstrom, drawn with radii of 1.0 angstrom, over the iron
    for dx in (-0.74, 0.74):
        near.circle((iron[0] + 0.2 + dx, iron[1] + 2.6), 0.75, color=PEROXIDE, width=1.0, dash="dashed")
    near.caption = "the pocket"
    ends = {r: spot[k][:2] for r, a in (("TYR", "CA"), ("HIS", "CA"), ("ASN", "CA")) for k in show if k[0] == r and k[2] == a}
    near.text(ends["TYR"], "tyrosine", pos="below", gap=4)
    near.text(ends["HIS"], "histidine", pos="above", gap=4)
    high = max(spot[k][1] for k in show if k[0] == "ASN")
    near.text((ends["ASN"][0], high), "asparagine", pos="above", gap=4)
    near.text((iron[0] - 0.7, iron[1] - 0.6), "iron", pos="below left", gap=2)
