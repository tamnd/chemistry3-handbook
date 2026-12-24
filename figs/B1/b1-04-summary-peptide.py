"""B1, Chapter 4, fig:pep-summary. The chapter on one card: link, angles, helix, sheet, bridge."""

import numpy as np
from _b1 import STRUT, page, tint
from _b1_03 import CUT, _go, bond, write
from _b1_04 import HELIX, OPEN, STRAND, dots, ribbon
from chb.figlib import FULL, figure

SULFUR = "#A16207"


@figure("b1-04-summary-peptide", size=(FULL, 3.2), kind="drawing",
        alt="A card with five small drawings. The link: a flat diamond with C, O, N and H between two alpha carbons. The two angles: an alpha carbon between N and C with the arrows phi and psi. The helix: a "
            "violet band, with 3.6 residues in a turn and 1.5 angstrom for each. The sheet: two bands side by side in opposite directions with dotted "
            "lines between them, 3.3 angstrom for each residue. The bridge: two chains that are joined by S-S.")
def draw(c):
    page(c, FULL, 3.2)
    b = 1.05                                                                             # the link
    a = (0.95, 6.05)
    k = _go(a, 30, b)
    n = _go(k, -30, b)
    z = _go(n, 30, b)
    o, h = _go(k, 90, 0.85), _go(n, 270, 0.8)
    m = ((a[0] + z[0]) / 2, (a[1] + z[1]) / 2)
    c.polygon([a, (o[0] - 0.05, o[1] + 0.35), z, (2 * m[0] - o[0] + 0.05, 2 * m[1] - o[1] - 0.35)], fill=tint(OPEN, 0.86), color=OPEN, width=0.9)
    for p, q, order, cut in ((a, k, 1, (0, CUT)), (k, n, 1, (CUT, CUT)), (n, z, 1, (CUT, 0)), (k, o, 2, (CUT, CUT)), (n, h, 1, (CUT, CUT))):
        bond(c, p, q, order, cut)
    for p, w in ((k, "C"), (n, "N"), (o, "O"), (h, "H")):
        write(c, p, w)
    for p in (a, z):
        c.circle(p, 0.09, n=24, fill="ink", color=None)
    c.text((m[0], 4.35), STRUT + "the link is flat", color="mutedtext")
    q = (6.75, 6.0)                                                                      # the two angles
    u, v = _go(q, 210, 1.35), _go(q, 330, 1.35)
    bond(c, q, u, 1, (0, CUT), width=1.6)
    bond(c, q, v, 1, (0, CUT), width=1.6)
    write(c, u, "N")
    write(c, v, "C")
    c.segment(q, _go(q, 90, 0.75), color="ink", width=1.2)
    c.circle(_go(q, 90, 0.9), 0.2, n=36, fill="#9CA3AF", color="ink", width=0.8)
    c.circle(q, 0.1, n=30, fill="ink", color=None)
    for e, word in ((u, "φ"), (v, "ψ")):
        s, t = np.array(q), np.array(e)
        d = (t - s) / np.linalg.norm(t - s)
        w = np.array([-d[1], d[0]])
        mid = s + 0.45 * (t - s)
        c.path([mid + 0.28 * np.cos(f) * w + 0.1 * np.sin(f) * d for f in np.radians(np.arange(-60, 241, 10))], color="#7C2D12", width=1.3, arrow="->")
        c.text(mid + (0.52 if w[1] > 0 else -0.52) * w, word, color="#7C2D12")
    c.text((6.75, 4.35), STRUT + "two bonds turn", color="mutedtext")
    x = 11.3                                                                             # the bridge
    for y in (5.15, 6.95):
        c.path([(x - 1.35 + 0.45 * j, y + (0.16 if j % 2 else -0.16)) for j in range(7)], color="ink", width=1.8)
    top, low = (x, 6.95 + 0.16), (x, 5.15 + 0.16)
    s1, s2 = (x, 6.42), (x, 5.78)
    c.segment(top, (x, 6.62), color=SULFUR, width=1.6)
    c.segment(low, (x, 5.6), color=SULFUR, width=1.6)
    c.segment((x, 6.22), (x, 5.98), color=SULFUR, width=2.2)
    for p in (s1, s2):
        c.label(p, r"\mathrm{S}", pos="center", color=SULFUR)
    c.text((x, 4.35), STRUT + "a bridge of cysteine", color="mutedtext")
    t = np.arange(0, 10.01, 0.25)                                                                  # the helix
    ca = np.stack([1.53 * (t - 5), 2.3 * np.cos(np.radians(100 * t)), 2.3 * np.sin(np.radians(100 * t))], axis=1)
    ribbon(c, ca, ca + [2.0, 0, 0], 3.35, 2.35, 12, 0, 0.33, wide=2.4, colour=HELIX, n=2)
    c.text((3.35, 0.85), STRUT + "α helix: 3.6 residues in a turn,", color="mutedtext")
    c.text((3.35, 0.35), STRUT + "1.5 Å for each", color="mutedtext")
    for y, back in ((1.75, False), (3.0, True)):                                         # the sheet
        i = np.arange(6)
        ca = np.stack([3.3 * (i - 2.5), 0.45 * (-1.0) ** i, 0.8 * (-1.0) ** i], axis=1)
        ribbon(c, ca, ca + [0, 2.0, 0], 10.0, y, 0, 0, 0.27, wide=2.2, colour=STRAND)
        e = 10.0 + (-2.35 if back else 2.35)
        c.arrow((e, y), (e + (-0.6 if back else 0.6), y), color=STRAND, width=2.4)
    for k in (-1.7, -1.2, 0.05, 0.55, 1.75):
        dots(c, (10.0 + k, 2.05), (10.0 + k, 2.7), step=0.11)
    c.text((10.0, 0.85), STRUT + "β sheet: strands side by side,", color="mutedtext")
    c.text((10.0, 0.35), STRUT + "3.3 Å for each residue", color="mutedtext")
