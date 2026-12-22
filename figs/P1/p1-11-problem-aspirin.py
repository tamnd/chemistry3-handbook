"""P1, Chapter 11, fig:sha-problem-aspirin. The molecule of aspirin drawn flat, with five atoms marked for a problem."""

import collections

import numpy as np

from chb.figlib import FULL, figure, tint

# The atoms at places of a flat drawing. The bonds are those of the record 2244 of PubChem: CC(=O)OC1=CC=CC=C1C(=O)O.
S = np.sqrt(3) / 2
# The ester stands on C6 and goes up, the acid group stands on C5 and goes to the right.
AT = {"C1": (0, 0.5), "C2": (0, -0.5), "C3": (S, -1), "C4": (2 * S, -0.5), "C5": (2 * S, 0.5), "C6": (S, 1),
      "O1": (S, 2), "C7": (0, 2.5), "O2": (-S, 2), "C8": (0, 3.5), "C9": (3 * S, 1), "O3": (3 * S, 2), "O4": (4 * S, 0.5),
      "Ha": (-0.95, 3.5), "Hb": (0.95, 3.5), "Hc": (0, 4.45), "H1": (-0.8, 0.95), "H2": (-0.8, -0.95), "H3": (S, -1.95), "H4": (2 * S + 0.8, -0.95),
      "H5": (4 * S + 0.8, 0.95)}
BONDS = (("C1", "C2", 2), ("C2", "C3", 1), ("C3", "C4", 2), ("C4", "C5", 1), ("C5", "C6", 2), ("C6", "C1", 1), ("C6", "O1", 1),
         ("O1", "C7", 1), ("C7", "O2", 2), ("C7", "C8", 1), ("C5", "C9", 1), ("C9", "O3", 2), ("C9", "O4", 1), ("C8", "Ha", 1),
         ("C8", "Hb", 1), ("C8", "Hc", 1), ("C1", "H1", 1), ("C2", "H2", 1), ("C3", "H3", 1), ("C4", "H4", 1), ("O4", "H5", 1))
COUNT = collections.Counter(name[0] for name in AT)
assert COUNT == {"C": 9, "H": 8, "O": 4}
_VALENCE = collections.Counter()
for _a, _b, _n in BONDS:
    _VALENCE[_a] += _n
    _VALENCE[_b] += _n
assert all(_VALENCE[k] == {"C": 4, "O": 2, "H": 1}[k[0]] for k in AT)
MARKS = {"C8": ("a", (0.4, 0.34)), "C7": ("b", (0.5, 0.12)), "O1": ("c", (0.45, 0.2)), "C2": ("d", (-0.5, 0.1)), "O4": ("e", (0.1, -0.5))}


@figure("p1-11-problem-aspirin", size=(FULL, 2.8), kind="structure",
        alt="The molecule of aspirin with all its atoms and bonds, drawn flat. Five atoms have a circle: (a) the carbon of the "
            "methyl group, (b) the carbon between two oxygens beside it, (c) the oxygen between this carbon and the ring, "
            "(d) a carbon of the ring that holds an H, and (e) the oxygen of the acid group that holds an H.")
def problem_aspirin(c):
    k = 1.0
    at = {n: k * np.array(p) for n, p in AT.items()}
    middle = np.mean([at[f"C{i}"] for i in range(1, 7)], axis=0)
    for n in MARKS:
        c.circle(at[n], 0.27, n=40, fill=tint("accent", 0.85), color="accent", width=0.8, layer=0)
    for a, b, n in BONDS:
        d = at[b] - at[a]
        u = d / np.linalg.norm(d)
        p, q = at[a] + 0.25 * u, at[b] - 0.25 * u
        side = 0.06 * np.array([-u[1], u[0]])
        if n == 1:
            c.segment(p, q, width=1.0)
        else:
            ring = a in ("C1", "C3", "C5") and b in ("C2", "C4", "C6")
            if ring:
                w = side if np.dot(side, middle - (p + q) / 2) > 0 else -side
                c.segment(p, q, width=1.0)
                c.segment(p + 2 * w + 0.05 * u, q + 2 * w - 0.05 * u, width=1.0)
            else:
                c.segment(p + side, q + side, width=1.0)
                c.segment(p - side, q - side, width=1.0)
    for n, p in at.items():
        c.text(p, n[0], pos="center")
    for n, (letter, shift) in MARKS.items():
        c.text(at[n] + np.array(shift), f"({letter})", pos="center", color="accent")
    c.fixed = 1.0
