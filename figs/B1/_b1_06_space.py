"""The two shapes of haemoglobin in one frame, for the figures of B1, Chapter 6, and for the numbers of interactive/two-shapes-of-blood.

    shape("T")                 # {"balls": {"A": {1: place, ...}, ...}, "haems": {"A": (iron, four corners), ...}}, in Å

The origin is the middle of the molecule without oxygen. The third direction is its axis, with the β chains in front. The shape with
oxygen is turned so that its first pair of chains, A and B, lies on that of the other shape. Both come from data/B1/haemoglobin-two-shapes.
"""

from functools import cache

import numpy as np
from _b1_06 import atoms, spot

CORNERS = ("CHA", "CHB", "CHC", "CHD")
PARTNER = {"A": "C", "B": "D"}


def fit(p, q):
    """The turn X and the shift s with X p + s near q, for two arrays of n points."""
    p, q = np.asarray(p), np.asarray(q)
    a, b = p.mean(0), q.mean(0)
    u, _, v = np.linalg.svd((p - a).T @ (q - b))
    x = v.T @ np.diag([1, 1, np.sign(np.linalg.det(v.T @ u.T))]) @ u.T
    return x, b - x @ a


def _read(entry, chain):
    balls = {n: p for _, n, a, p in atoms("chains", entry, chain) if a == "CA"}
    return balls, (spot("near-iron", entry, chain, "FE", "HEM"), *(spot("near-iron", entry, chain, a, "HEM") for a in CORNERS))


def _move(part, f):
    balls, haem = part
    return {n: f(p) for n, p in balls.items()}, tuple(f(p) for p in haem)


@cache
def shape(which):
    t = {ch: _read("2DN2", ch) for ch in "ABCD"}
    first = [t[ch][0][n] for ch in "AB" for n in sorted(t[ch][0])]
    second = [t[PARTNER[ch]][0][n] for ch in "AB" for n in sorted(t[ch][0])]
    x, _ = fit(first + second, second + first)                      # the half turn that maps the one half on the other
    w, v = np.linalg.eig(x)
    axis = np.real(v[:, int(np.argmax(np.real(w)))])
    mid = np.mean(first + second, axis=0)
    if np.dot(t["B"][1][0] - mid, axis) < 0:
        axis = -axis
    across = t["D"][1][0] - t["B"][1][0]
    across = across - np.dot(across, axis) * axis
    across /= np.linalg.norm(across)
    turn = np.stack([across, np.cross(axis, across), axis])
    if which == "R":
        r = {ch: _read("2DN1", ch) for ch in "AB"}
        for ch in "AB":                                             # the symmetry of the crystal: x, y, z goes to y, x, -z
            r[PARTNER[ch]] = _move(r[ch], lambda p: np.array([p[1], p[0], -p[2]]))
        keys = [(ch, n) for ch in "AB" for n in sorted(r[ch][0]) if n in t[ch][0]]
        y, s = fit([r[ch][0][n] for ch, n in keys], [t[ch][0][n] for ch, n in keys])
        t = {ch: _move(r[ch], lambda p: y @ p + s) for ch in "ABCD"}
    t = {ch: _move(t[ch], lambda p: turn @ (p - mid)) for ch in "ABCD"}
    return {"balls": {ch: t[ch][0] for ch in "ABCD"}, "haems": {ch: t[ch][1] for ch in "ABCD"}}


def iron_gap(which, a, b):
    h = shape(which)["haems"]
    return float(np.linalg.norm(h[a][0] - h[b][0]))


for _w, _ac, _bd in (("T", 34.1, 39.5), ("R", 34.1, 34.9)):
    assert abs(iron_gap(_w, "A", "C") - _ac) < 0.06 and abs(iron_gap(_w, "B", "D") - _bd) < 0.06


def sticks(c, items, at, colour, width=1.8, r=0.13, balls=(), far=1.85, bare=False):
    """A piece of a crystal as sticks. items is a list of (atom, place), at gives the place on the page and the height towards the reader.
    A bond stands between two atoms that are nearer than far (in Å). Atoms N and O get a ball, and so do the names in balls."""
    paint = []
    seen = [at(p) for _, p in items]
    for i, (a, p) in enumerate(items):
        for j in range(i + 1, len(items)):
            if np.linalg.norm(p - items[j][1]) < far:
                paint.append(((seen[i][2] + seen[j][2]) / 2 - 0.01, "line", seen[i][:2], seen[j][:2], None))
        kind = {"N": "#1D4ED8", "O": "#C81E1E"}.get(a[0])
        if kind and not bare or a in balls:
            paint.append((seen[i][2], "ball", seen[i][:2], None, kind or colour))
    for _, what, p, q, fill in sorted(paint, key=lambda e: e[0]):
        if what == "line":
            c.segment(p, q, color="white", width=width + 1.6)
            c.segment(p, q, color=colour, width=width)
        else:
            c.circle(p, r, fill=fill, color="white", width=0.6)
