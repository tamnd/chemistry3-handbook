"""I2, Chapter 2, fig:lig-oxalate-acac. Two flat rings: oxalate with five atoms and acetylacetonate with six."""

import math

from _i2_02 import atom, bond, chelate, letter, metal, page, panel, unit

from chb.figlib import FULL, figure

SCALE = 0.0083


@figure("i2-02-oxalate-and-acac", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Left oxalate on a metal: a flat ring of five atoms, the metal, two oxygen and two carbon atoms, with one more oxygen on each carbon. "
            "Right acetylacetonate, short acac, on a metal: a flat ring of six atoms, the metal, two oxygen and three carbon atoms, with a methyl group "
            "on both sides. Broken lines show that the double bonds and the charge are spread evenly.")
def oxalate_and_acac(c):
    page(c, FULL, 2.45)
    for x0, x1, title in ((0.1, 6.65, "oxalate, a ring of 5"), (6.8, 13.35, "acetylacetonate, a ring of 6")):
        panel(c, x0, 0.15, x1, 6.05, title)
    o = (1.75, 3.1)
    ring = [(o[0] + SCALE * x, o[1] + SCALE * y) for x, y in chelate(201.0, 80.5, (128, 155, 128))]
    for i, (p, q) in enumerate(zip(ring, ring[1:], strict=False)):
        bond(c, p, q, 0.25 if i == 0 else 0, 0.25 if i == 2 else 0)
    for i, s in ((1, 1), (2, -1)):
        q = (ring[i][0] + SCALE * 122 * math.cos(math.radians(52)), ring[i][1] + s * SCALE * 122 * math.sin(math.radians(52)))
        bond(c, ring[i], q, 0, 0.17, order=2, gap=0.06)
        letter(c, q, "O", "O")
    for p in (ring[0], ring[-1]):
        bond(c, o, p, 0.36, 0.25)
        atom(c, p, "O", r=0.25)
    metal(c, o, "M", 0.36)
    c.label((5.6, 3.1), "2-", pos="center", tick=True, gap=0)
    o = (8.4, 3.1)
    ring = [(o[0] + SCALE * x, o[1] + SCALE * y) for x, y in chelate(188.6, 96.7, (127, 139, 139, 127))]
    m = (o[0] + SCALE * 175, o[1])
    for i, (p, q) in enumerate(zip(ring, ring[1:], strict=False)):
        a, b = 0.25 if i == 0 else 0, 0.25 if i == 3 else 0
        bond(c, p, q, a, b)
        inner = [tuple(z + 0.13 * (w - z) for z, w in zip(r, m, strict=True)) for r in (p, q)]
        bond(c, *inner, 0.25 if i == 0 else 0.06, 0.25 if i == 3 else 0.06, dash="dashed", width=1.0)
    for i, s in ((1, 1), (3, -1)):
        u, v = unit(ring[i], ring[i - 1]), unit(ring[i], ring[i + 1])
        w = SCALE * 150 / math.hypot(u[0] + v[0], u[1] + v[1])
        q = (ring[i][0] - w * (u[0] + v[0]), ring[i][1] - w * (u[1] + v[1]))
        bond(c, ring[i], q)
        c.text((q[0] + 0.02, q[1] + 0.12 * s), r"$\mathrm{CH_3}$", pos="right", gap=0)
    for p in (ring[0], ring[-1]):
        bond(c, o, p, 0.36, 0.25)
        atom(c, p, "O", r=0.25)
    metal(c, o, "M", 0.36)
    c.label((12.6, 3.1), "-", pos="center", tick=True, gap=0)
    c.text((3.4, 0.6), r"\strut stiff and flat", gap=0, color="mutedtext")
    c.text((10.1, 0.6), r"\strut both bonds to M are alike", gap=0, color="mutedtext")
