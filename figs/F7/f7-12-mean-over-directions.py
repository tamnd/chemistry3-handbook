"""F7, Chapter 12, fig:brk-over. Three long octahedra seen from above, and all three on top of each other."""

from _f7_12 import DARK, SIX, TURN, WARM, WARM_EDGE, page

from chb.figlib import FULL, figure

NEAR, FAR = 197, 236


@figure("f7-12-mean-over-directions", size=(FULL, 2.7), kind="structure",
        alt="Four pictures seen from above. In the first the two ligands on x stand far out, in the second the two on y, in the third the two on z, which lie over the middle and under it, so that the four others make a small square. The fourth picture has all marks together: in each of the four directions one mark far out and two near ones on top of each other.")
def mean(c):
    page(c, FULL, 2.7)
    s = 1.05 / FAR

    def one(at, k, ghost):
        parts = []
        for q in SIX:
            r = FAR if q[k] else NEAR
            if not q[2]:
                p = (at[0] + s * r * q[1], at[1] - s * r * q[0])
                c.segment(at, p, color="#94A3B8", width=1.4)
                parts.append((p, k != 2 and q[k]))
        for p, far in parts:
            c.circle(p, 0.2, fill=WARM, color=TURN if far else WARM_EDGE, width=1.8 if far else 0.9, opacity=0.5 if ghost else 1)
        if not ghost:
            c.circle(at, 0.24, fill=WARM, color=TURN if k == 2 else WARM_EDGE, width=1.8 if k == 2 else 0.9)
    for k, n in enumerate("xyz"):
        x = 1.6 + 3.1 * k
        one((x, 3.6), k, False)
        c.text((x, 1.0), f"long along {n}", size="small", tick=True)
        c.text((x + (1.46, 1.66, 1.47)[k], 3.6), "+" if k < 2 else "=")
    at = (11.75, 3.6)
    for k in range(3):
        one(at, k, True)
    c.circle(at, 0.24, fill=WARM, color=WARM_EDGE, width=0.9)
    c.text((at[0], 1.0), "all three", size="small", tick=True)
    c.arrow((0.35, 5.95), (0.95, 5.95), color=DARK, width=1.0)
    c.arrow((0.35, 5.95), (0.35, 5.35), color=DARK, width=1.0)
    c.label((1.1, 5.95), "y", pos="center", size="small")
    c.label((0.35, 5.15), "x", pos="center", size="small")
