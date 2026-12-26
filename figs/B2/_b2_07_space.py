"""The two shapes of citrate synthase in one frame, for the figure and for interactive/synthase-closes. The places come from
data/B2/citrate-synthase (1CTS and 2CTS), laid on each other at the 292 residues that hardly move.

    balls, citrate, coenzyme = shape("open")      # arrays of places in angstrom; coenzyme is empty for the open shape

The third direction is the axis around which the small part, residues 276 to 378, turns. The second one goes from the large part to the small one.
"""

import csv
from functools import cache

import numpy as np

FOLDER = "data/B2/citrate-synthase/extract/"
SMALL = range(276, 379)
ENTRY = {"open": "1CTS", "closed": "2CTS"}


def fit(p, q):
    """The turn X and the shift s with X p + s near q."""
    p, q = np.asarray(p), np.asarray(q)
    a, b = p.mean(0), q.mean(0)
    u, _, v = np.linalg.svd((p - a).T @ (q - b))
    x = v.T @ np.diag([1, 1, np.sign(np.linalg.det(v.T @ u.T))]) @ u.T
    return x, b - x @ a


def _read(name, entry, residues=None):
    with open(FOLDER + name, encoding="utf-8") as f:
        return np.array([[float(r[k]) for k in "xyz"] for r in csv.DictReader(f) if r["entry"] == entry and (residues is None or r["residue"] == residues)])


@cache
def both():
    a, b = _read("chain.csv", "1CTS"), _read("chain.csv", "2CTS")
    use = np.arange(len(a))
    for _ in range(60):
        x, s = fit(a[use], b[use])
        new = np.flatnonzero(np.linalg.norm(a @ x.T + s - b, axis=1) < 1.0)
        if len(new) == len(use) and (new == use).all():
            break
        use = new
    assert len(use) == 292
    part = np.array(SMALL) - 1
    a = a @ x.T + s
    y, _ = fit(a[part], b[part])
    w, v = np.linalg.eig(y)
    axis = np.real(v[:, int(np.argmax(np.real(w)))])
    assert abs(np.degrees(np.arccos((np.trace(y) - 1) / 2)) - 18.6) < 0.1
    mid = b.mean(0)
    up = b[part].mean(0) - b[use].mean(0)
    up = up - np.dot(up, axis) * axis
    up /= np.linalg.norm(up)
    turn = np.stack([np.cross(up, axis), up, axis])
    put = lambda p: (p - mid) @ turn.T if len(p) else p
    return {"open": (put(a), put(_read("pocket.csv", "1CTS", "CIT") @ x.T + s), np.zeros((0, 3))),
            "closed": (put(b), put(_read("pocket.csv", "2CTS", "CIT")), put(_read("pocket.csv", "2CTS", "COA")))}


def shape(which):
    return both()[which]
