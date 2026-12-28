"""Q2, Chapter 9, fig:spr-check-term. Three molecules, each with one term that is high."""

from _q2_09 import FULL, acos, bonds_of, cos, degrees, dist, molecule, np, page, radians, record, shape, sin, turned, words

from chb.figlib import figure


@figure("q2-09-check-which-term", size=(FULL, 2.4), kind="molecule-3d",
        alt="Three models. A: ethane with its two carbon atoms far apart. B: propane whose three carbon atoms make a sharp angle of 85 "
            "degrees. C: butane seen along its middle bond, with the two end groups in line one before the other.")
def fig(c):
    page(c, FULL, 2.4)
    a = turned(record("ethane"), 0, 1, 2)
    long = [(s, (x + (0.22 if x > 0 else -0.22), y, z)) for s, (x, y, z) in a]
    p = record("propane")
    centre = next(i for i, (s, _) in enumerate(p) if s == "C" and sum(p[j][0] == "C" for b in bonds_of(p) if i in b for j in b if j != i) == 2)
    ends = [i for i, (s, _) in enumerate(p) if s == "C" and i != centre]
    u, v = (np.array(p[i][1]) - np.array(p[centre][1]) for i in ends)
    n = np.cross(u, v) / np.linalg.norm(np.cross(u, v))
    full = degrees(acos(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))
    moved = []
    for i, (s, q) in enumerate(p):
        w = np.array(q) - np.array(p[centre][1])
        for e, sign in zip(ends, (1, -1)):
            if i == e or (s == "H" and dist(q, p[e][1]) < 1.3):
                g = radians(sign * (full - 85) / 2)
                w = w * cos(g) + np.cross(n, w) * sin(g) + n * (n @ w) * (1 - cos(g))
        moved.append((s, tuple(float(x) for x in w)))
    w = [np.array(moved[i][1]) for i in ends]
    assert round(degrees(acos(w[0] @ w[1] / np.linalg.norm(w[0]) / np.linalg.norm(w[1])))) == 85
    sharp = [(s, (float(np.dot(q, (w[1] - w[0])) / np.linalg.norm(w[1] - w[0])), float(-np.dot(q, w[0] + w[1]) / np.linalg.norm(w[0] + w[1])), float(np.dot(q, n)))) for s, q in moved]
    raw = shape("butane-0")
    inner = [i for i, (s, _) in enumerate(raw) if s == "C" and sum(raw[j][0] == "C" for b in bonds_of(raw) if i in b for j in b if j != i) == 2]
    outer = next(j for b in bonds_of(raw) if inner[0] in b for j in b if raw[j][0] == "C" and j not in inner)
    line = turned(raw, *inner, outer, along="z")
    odd = ((long, 12, -14, 1.0, bonds_of(a)), (sharp, 16, -12, 1.0, None), (line, 13, -9, 1.0, None))
    for i, (atoms, turn, tilt, scale, bonds) in enumerate(odd):
        x = 2.3 + 4.4 * i
        molecule(c, atoms, (x, 3.4), scale=scale, turn=turn, tilt=tilt, size=0.85, bonds=bonds)
        words(c, x, 0.7, "ABC"[i])
