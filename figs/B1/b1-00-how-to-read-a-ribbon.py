"""B1, How to use this book, fig:b1-how-to-read-a-ribbon. One protein, ubiquitin (1UBQ), in one view three times: the atoms, the line through its chain, and the ribbon."""

import numpy as np
from _b1 import PROTEIN, STRUT, page, scalebar
from _b1_04 import HELIX, STRAND, backbone, spline, turned
from _b1_05 import tube
from chb.figlib import FULL, elements, figure, tint

TURN, TILT, S = 0.0, -90.0, 0.125             # S: centimetres of paper for 1 Å
STRANDS, HELICES = ((1, 7), (10, 17), (40, 45), (48, 49), (64, 72)), ((23, 34), (56, 59))
AT, _ = backbone()
N = len(AT)
MID = np.mean([AT[i]["CA"] for i in AT], axis=0)
BODY = np.array([AT[i]["CA"] - MID for i in range(1, 72)])           # without the loose end
VIEW = np.linalg.svd(BODY - BODY.mean(axis=0))[2]                    # its long way goes to the right, its short way to the reader
VIEW[2] = np.cross(VIEW[0], VIEW[1])
AT = {i: {k: VIEW @ (v - MID) for k, v in a.items()} for i, a in AT.items()}
CA = np.array([AT[i]["CA"] for i in range(1, N + 1)])
UP = np.array([AT[i]["O"] - AT[i]["C"] for i in range(1, N + 1)])
LOOP = "#6B7280"


def kind_of(i):
    return "helix" if any(a <= i <= b for a, b in HELICES) else "strand" if any(a <= i <= b and b - a > 2 for a, b in STRANDS) else "loop"


def atoms(c, x, y):
    """Each atom of the backbone as a disc, from back to front."""
    parts, last = [], None
    for i in range(1, N + 1):
        p = {k: turned(v, TURN, TILT) for k, v in AT[i].items()}
        for a, b in ((last, p["N"]), (p["N"], p["CA"]), (p["CA"], p["C"]), (p["C"], p["O"])):
            if a is not None:
                parts.append((min(a[2], b[2]) - 0.01, "bond", a, b))
        parts += [(q[2], k[0], q, q) for k, q in p.items()]
        last = p["C"]
    low, high = min(t[0] for t in parts), max(t[0] for t in parts)
    for z, what, a, b in sorted(parts, key=lambda t: t[0]):
        u = 0.45 * (1 - (z - low) / (high - low))
        p, q = (x + S * a[0], y + S * a[1]), (x + S * b[0], y + S * b[1])
        if what == "bond":
            c.segment(p, q, color=tint("#4B5563", u), width=1.3)
        else:
            c.circle(p, 0.075, n=14, fill=tint(elements.colour(what), u), color=tint("#374151", u), width=0.4)


def widths(n):
    """The width of the band in Å along the spline with n steps for each residue: wide in a helix, an arrow at the end of a strand, narrow in a loop."""
    out = []
    for k in range((N - 1) * n + 1):
        t = 1 + k / n
        w = 0.5
        for a, b in HELICES:
            if a - 0.5 <= t <= b + 0.5:
                w = 2.6
        for a, b in STRANDS:
            if b - a > 2 and a <= t <= b:
                w = 1.7 if t < b - 1.6 else 3.3 * (b - t) / 1.6 + 0.3
        out.append(w)
    return np.array(out)


def ribbon(c, x, y, n=10):
    ca, d = CA.copy(), UP / np.linalg.norm(UP, axis=1, keepdims=True)
    for i in range(2, N):
        if kind_of(i) == "strand":                                   # a strand goes up and down; its band goes through the middle
            ca[i - 1] = (CA[i - 2] + 2 * CA[i - 1] + CA[i]) / 4
    for k in range(1, N):
        if d[k] @ d[k - 1] < 0:
            d[k] = -d[k]
    line, side, w = spline(ca, n), spline(d, n), widths(n)
    go = np.gradient(line, axis=0)
    side = side - np.sum(side * go, axis=1, keepdims=True) / np.sum(go * go, axis=1, keepdims=True) * go
    side /= np.linalg.norm(side, axis=1, keepdims=True)
    p, q = turned(line - w[:, None] / 2 * side, TURN, TILT), turned(line + w[:, None] / 2 * side, TURN, TILT)
    m = turned(line, TURN, TILT)
    low, high = m[:, 2].min(), m[:, 2].max()
    for k in sorted(range(len(m) - 1), key=lambda k: m[k, 2] + m[k + 1, 2]):
        what = kind_of(min(int(1 + (k + 0.5) / n + 0.5), N))
        far = 0.35 * (1 - (m[k, 2] - low) / (high - low))
        a, b = max(k - 1, 0), min(k + 2, len(m) - 1)
        if what == "loop":
            c.path([(x + S * t[0], y + S * t[1]) for t in m[k:k + 2]], color="white", width=4.2)
            c.path([(x + S * t[0], y + S * t[1]) for t in m[a:b + 1]], color=tint(LOOP, far), width=2.4)
            continue
        ink = HELIX if what == "helix" else STRAND
        four = np.array([p[k], p[k + 1], q[k + 1], q[k]])
        v = np.cross(four[1] - four[0], four[3] - four[0])
        light = abs(v[2]) / (np.linalg.norm(v) or 1)
        flat = [(x + S * t[0], y + S * t[1]) for t in four]
        shade = tint(ink, min(0.85, (0.3 if v[2] > 0 else 0.55) + 0.15 * light + 0.5 * far))
        c.polygon(flat, fill=shade, color=shade, width=0.4)
        for edge in (p, q):
            c.path([(x + S * t[0], y + S * t[1]) for t in edge[a:b + 1]], color=tint(ink, far), width=0.8)


@figure("b1-00-how-to-read-a-ribbon", size=(FULL, 2.55), kind="molecule-3d",
        alt="One small protein, ubiquitin, three times in the same view. Left: the atoms of its backbone as some three hundred small balls with sticks. Middle: one smooth line through the chain. "
            "Right: the same line as a ribbon. The two helices are wound bands, four strands are flat arrows side by side, and what lies between is a thin line.")
def read(c):
    page(c, FULL, 2.55)
    xs, y = (2.05, 6.55, 10.98), 3.45
    atoms(c, xs[0], y)
    tube(c, CA, xs[1], y, TURN, TILT, S, PROTEIN, 2.8, n=8)
    ribbon(c, xs[2], y)
    for x, a, b in zip(xs, ("atoms", "line", "ribbon"), ("where each atom is", "how the chain runs", "helix, strand, loop"), strict=True):
        c.text((x, 0.95), STRUT + r"\textbf{" + a + "}")
        c.text((x, 0.5), STRUT + b, size="small", color="mutedtext")
    scalebar(c, 0.25, 6.0, 10 * S, "1 nm")
