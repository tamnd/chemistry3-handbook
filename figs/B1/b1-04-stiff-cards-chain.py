"""B1, Chapter 4, fig:pep-cards. A chain as a row of stiff cards that hang together at the α carbons."""

import numpy as np
from _b1 import STRUT, page, tint
from _b1_04 import OPEN, RED, build, turned
from chb.figlib import FULL, figure

ANGLES = [(-150, 120), (-100, 130), (-150, 120), (-100, 130), (-150, 120), (-100, 130)]
INK = {"C": "ink", "N": "#0353C9", "O": RED, "H": "#6B7280"}


@figure("b1-04-stiff-cards-chain", size=(FULL, 2.75), kind="structure",
        alt="Five pale cards with the shape of a diamond hang together at their corners, each turned against the one before. On each card are the letters C, O, N and H. At each of the "
            "corners is a dark dot, the alpha carbon, with a short line to a grey ball, the side chain. At one corner two round arrows show the turn "
            "phi, on the side of the card before, and the turn psi, on the side of the card after.")
def draw(c):
    page(c, FULL, 2.75)
    at = build(ANGLES)
    p = np.array([at[i]["CA"] for i in at])
    mid = p.mean(axis=0)
    _, _, axes = np.linalg.svd(p - mid)
    if (p[-1] - p[0]) @ axes[0] < 0:
        axes[0] = -axes[0]
    axes[2] = np.cross(axes[0], axes[1])

    def see(q):
        return turned((np.asarray(q) - mid) @ axes.T, 0, 120)

    s = 12.0 / (see(p[-1])[0] - see(p[0])[0])
    x0, y0 = 0.7 - s * see(p[0])[0], 3.55
    def on(q):
        r = see(q)
        return (x0 + s * r[0], y0 + s * r[1])
    parts = []
    for i in range(1, len(at)):
        a, b = at[i], at[i + 1]
        m, o = (a["CA"] + b["CA"]) / 2, a["O"] - b["H"]
        up = m + 0.62 * o
        low = 2 * m - up
        parts.append((see(m)[2], i, [a["CA"], up, b["CA"], low]))
    for _, i, four in sorted(parts, key=lambda t: t[0]):
        a, b = at[i], at[i + 1]
        n = np.cross(see(four[1]) - see(four[0]), see(four[3]) - see(four[0]))
        light = abs(n[2]) / np.linalg.norm(n)
        c.polygon([on(q) for q in four], fill=tint(OPEN, 0.62 + 0.3 * light), color=OPEN, width=0.9)
        line = [(a["CA"], a["C"]), (a["C"], a["O"]), (a["C"], b["N"]), (b["N"], b["H"]), (b["N"], b["CA"])]
        for u, v in line:
            c.segment(on(u), on(v), color="ink", width=1.3)
        for q, w in ((a["C"], "C"), (a["O"], "O"), (b["N"], "N"), (b["H"], "H")):
            c.circle(on(q), 0.17, n=32, fill="white", color=INK[w], width=0.7)
            c.label(on(q), rf"\mathrm{{{w}}}", pos="center", size="footnotesize", color=INK[w])
    for i in at:
        a = at[i]
        c.segment(on(a["CA"]), on(a["CB"]), color="ink", width=1.6)
        c.circle(on(a["CB"]), 0.2, n=36, fill="#9CA3AF", color="ink", width=0.8)
        c.circle(on(a["CA"]), 0.12, n=36, fill="ink", color=None)
    i = 4
    for q, word in ((at[i]["N"], "φ"), (at[i]["C"], "ψ")):
        u, v = np.array(on(at[i]["CA"])), np.array(on(q))
        d = (v - u) / np.linalg.norm(v - u)
        n = np.array([-d[1], d[0]])
        m = u + 0.5 * (v - u)
        c.path([m + 0.3 * np.cos(t) * n + 0.1 * np.sin(t) * d for t in np.radians(np.arange(-60, 241, 10))], color="#7C2D12", width=1.3, arrow="->")
        c.text(m + (0.5 if n[1] > 0 else -0.5) * n, word, color="#7C2D12")
    c.text((0.7, 0.35), STRUT + "one card: six atoms of one link", pos="right", color="mutedtext", gap=0)
