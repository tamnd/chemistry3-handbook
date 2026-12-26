"""F7, Chapter 10, fig:cmb-cannot-meet. A round cloud beside a p cloud that stands across the line."""

from _f7_10 import EDGE, FLAT, MIRROR, atom, p_cloud, page, paint, s_cloud

from chb.figlib import FULL, figure


@figure("f7-10-touches-but-cannot-meet", size=(FULL, 2.3), kind="orbital",
        alt="At the left an upright p cloud with plus above and minus below, and a round cloud with plus that lies partly in it. A broken line passes through both atoms. Above it a small field is marked plus times plus, below it the mirror field is marked plus times minus. At the right the sum: plus and minus are equally large, and the sum is zero.")
def cannot(c):
    page(c, FULL, 2.3)
    v = (*FLAT, 1.75, (2.9, 2.95))
    paint([*p_cloud(c, v, (0, 0, 0), (0, 0, 1), 1.45, wide=0.42), *[(3, d) for _, d in s_cloud(c, v, (0, 1.0, 0), 1.0, 1, opacity=0.5, size=None)],
           *atom(c, v, (0, 0, 0), lift=9), *atom(c, v, (0, 1.0, 0), lift=9)])
    c.label((5.5, 2.95 + 0.4), "+", pos="center", color="white")
    c.segment((0.4, 2.95), (7.3, 2.95), color=MIRROR, width=1.2, dash="dashed")
    c.text((7.4, 2.95), "a mirror", pos="right", gap=0, size="small", color=MIRROR)
    for s, words in ((1, "$(+)\\cdot(+)$: plus"), (-1, "$(+)\\cdot(-)$: minus")):
        p = (3.62, 2.95 + s * 1.25)
        c.circle(p, 0.15, fill="#F59E0B" if s > 0 else "white", color=EDGE[1], width=1.2)
        c.segment((p[0] + 0.15, p[1] + 0.02 * s), (7.3, 2.95 + s * 1.45), color="muted", width=0.8)
        c.text((7.4, 2.95 + s * 1.45), words, pos="right", gap=0, size="small")
    c.text((11.9, 3.35), "the sum over")
    c.text((11.9, 2.9), "all space is")
    c.text((11.9, 2.35), "zero")
    c.path([(10.35, 4.45), (10.55, 4.45), (10.55, 1.45), (10.35, 1.45)], color="muted", width=0.9)
