"""I2, Chapter 2, fig:lig-cannot-reach. The two pairs of en look to one point, the two pairs of pyrazine look away from each other."""

import math

from _i2_02 import HUE, atom, bond, chelate, metal, page, pair, panel

from chb.figlib import FULL, figure

SCALE = 0.0102


@figure("i2-02-cannot-reach", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Above, ethane-1,2-diamine on nickel: arrows from both nitrogen atoms meet at the metal, and the nitrogen atoms are 280 pm apart. "
            "Below, pyrazine, a ring of six atoms with nitrogen on the left and on the right, 278 pm apart: the arrow of each nitrogen looks "
            "outward to a metal of its own.")
def cannot_reach(c):
    page(c, FULL, 3.3)
    panel(c, 0.1, 4.45, 13.35, 8.2)
    panel(c, 0.1, 0.15, 13.35, 4.3)
    o = (5.0, 4.95)
    ring = [(o[0] - SCALE * y, o[1] + SCALE * x) for x, y in chelate(213.2, 81.9, (148, 152, 148))]
    for i, (p, q) in enumerate(zip(ring, ring[1:], strict=False)):
        bond(c, p, q, 0.27 if i == 0 else 0, 0.27 if i == 2 else 0)
    for p in (ring[0], ring[-1]):
        way = math.degrees(math.atan2(o[1] - p[1], o[0] - p[0]))
        m = pair(c, p, way, 0.42)
        q = (o[0] + 0.45 * (p[0] - o[0]) / math.dist(p, o), o[1] + 0.45 * (p[1] - o[1]) / math.dist(p, o))
        c.arrow((m[0] + 0.12 * math.cos(math.radians(way)), m[1] + 0.12 * math.sin(math.radians(way))), q, color=HUE["N"], width=1.4)
        atom(c, p, "N", r=0.27)
    metal(c, o, "Ni", 0.34)
    c.segment((ring[-1][0] - 0.32, ring[0][1]), (ring[0][0] + 0.32, ring[0][1]), color="muted", width=0.9, dash="dashed")
    c.label((o[0], ring[0][1] + 0.02), r"280\,\mathrm{pm}", pos="above", gap=3)
    c.text((8.0, 6.9), r"\strut\textbf{en}", pos="right", gap=0)
    c.text((8.0, 6.3), r"\strut both pairs look to one point:", pos="right", gap=0)
    c.text((8.0, 5.8), r"\strut one metal, a ring", pos="right", gap=0)
    o, r = (5.0, 2.55), SCALE * 139
    six = [(o[0] + r * math.cos(math.radians(60 * k)), o[1] + r * math.sin(math.radians(60 * k))) for k in range(6)]
    for k in range(6):
        p, q = six[k], six[(k + 1) % 6]
        bond(c, p, q, 0.27 if k in (0, 3) else 0, 0.27 if k in (2, 5) else 0)
    for k in (1, 3, 5):
        p, q = six[k], six[(k + 1) % 6]
        i, j = (tuple(z + 0.15 * (w - z) for z, w in zip(s, o, strict=True)) for s in (p, q))
        bond(c, i, j, 0.3 if k == 3 else 0.06, 0.3 if k == 5 else 0.06)
    for k, way in ((0, 0), (3, 180)):
        s = 1 if k == 0 else -1
        m = pair(c, six[k], way, 0.42)
        c.arrow((m[0] + 0.12 * s, m[1]), (six[k][0] + s * 1.05, m[1]), color=HUE["N"], width=1.4)
        atom(c, six[k], "N", r=0.27)
        metal(c, (six[k][0] + s * 1.5, o[1]), "M", 0.34)
    c.segment((six[3][0], 0.95), (six[0][0], 0.95), color="muted", width=0.9, dash="dashed")
    c.label((o[0], 0.95), r"278\,\mathrm{pm}", pos="below", gap=3)
    c.text((8.9, 3.05), r"\strut\textbf{pyrazine}", pos="right", gap=0)
    c.text((8.9, 2.45), r"\strut the pairs look away:", pos="right", gap=0)
    c.text((8.9, 1.95), r"\strut two metals, no ring", pos="right", gap=0)
