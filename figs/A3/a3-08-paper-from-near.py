"""A3, Chapter 8, fig:ppr-paper. Fibres with their own water, the gaps with the climbing water, and the guests."""

from _a3_08 import FIRST, SECOND, THIRD, UNDER, WATER, field, math, np, page, tint, words

from chb.figlib import FULL, figure

H = 3.2


@figure("a3-08-paper-from-near", size=(FULL, H), kind="drawing",
        alt="Four long fibres, each with a pale layer of water on both sides. In the gaps between them arrows show water that climbs. Two blue molecules sit in the"
            " layers at the fibres and two ochre ones float in the gaps.")
def paper(c):
    page(c, FULL, H)
    xs = (1.3, 4.0, 6.7, 9.4)
    field(c, 0.55, 0.5, 10.15, 7.6, tint(WATER, 0.9))
    for j, x in enumerate(xs):
        side = lambda w, x=x, j=j: [(x + w + 0.16 * math.sin(0.9 * z + 1.7 * j), z) for z in np.linspace(0.5, 7.6, 40)]
        c.polygon([*side(-0.62), *side(0.62)[::-1]], fill=tint(WATER, 0.62), color=None, layer=UNDER)
        c.polygon([*side(-0.3), *side(0.3)[::-1]], fill=tint("#8B7355", 0.55), color="#8B7355", width=1.0)
        for k in range(9):
            z = 0.9 + 0.8 * k
            m = x + 0.16 * math.sin(0.9 * z + 1.7 * j)
            s = 1 if k % 2 else -1
            c.segment((m + 0.3 * s, z), (m + 0.46 * s, z), color=THIRD, width=1.3)
            c.circle((m + 0.5 * s, z), 0.06, fill=THIRD, color=THIRD, width=0.4)
    for j, x in enumerate((2.65, 5.35, 8.05)):
        for z in (1.0, 5.2):
            c.arrow((x, z + 0.3 * j), (x, z + 1.0 + 0.3 * j), color=WATER, width=1.6)
    for x, z in ((1.98, 3.7), (7.35, 2.5)):
        c.circle((x, z), 0.24, fill=FIRST, color=FIRST, width=0.8)
    for x, z in ((2.75, 4.3), (5.35, 3.6)):
        c.circle((x, z), 0.24, fill=tint(SECOND, 0.7), color=SECOND, width=1.4)
        c.arrow((x, z + 0.26), (x, z + 0.8), color=SECOND, width=1.1)
    for z, t, ink in ((7.0, "fibre", "#8B7355"), (5.75, "OH group", THIRD), (4.5, "its own water", WATER), (3.25, "climbing water", WATER), (2.0, "held", FIRST), (0.95, "on its way", SECOND)):
        words(c, 10.95, z, t, pos="right")
        if t in ("held", "on its way"):
            c.circle((10.6, z), 0.17, fill=ink if t == "held" else tint(ink, 0.7), color=ink, width=1.2)
        elif t == "OH group":
            c.segment((10.4, z), (10.6, z), color=ink, width=1.3)
            c.circle((10.66, z), 0.06, fill=ink, color=ink, width=0.4)
        elif t == "climbing water":
            c.arrow((10.6, z - 0.3), (10.6, z + 0.3), color=ink, width=1.6)
        else:
            field(c, 10.42, z - 0.17, 10.78, z + 0.17, tint(ink, 0.55 if t == "fibre" else 0.62))
