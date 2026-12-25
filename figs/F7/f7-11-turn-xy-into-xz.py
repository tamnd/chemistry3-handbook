"""F7, Chapter 11, fig:oct-turn-xy. A quarter turn about x carries xy into xz."""

from _f7_11 import TURN, WARM_EDGE, arc3, axes, d_cloud, page, paint, spot3

from chb.figlib import FULL, figure


@figure("f7-11-turn-xy-into-xz", size=(FULL, 2.4), kind="orbital",
        alt="Two clover leaves with the axes x, y and z. The left one lies in the plane of x and y and has the name xy. A bent arrow goes round the x axis from y to z. The right one lies in the plane of x and z and has the name xz. The plus lobes have turned with the plane.")
def turned(c):
    page(c, FULL, 2.4)
    for k, n in enumerate(("xy", "xz")):
        v = (38, 22, 1.45, (3.0 + 7.4 * k, 3.1))
        more = arc3(c, v, (1, 0, 0), (0, 1, 0), 90, 0.42, high=1.3, color=WARM_EDGE) if k == 0 else []
        paint(axes(c, v, 1.3, off=0.42 if k == 0 else 0.2) + d_cloud(c, v, n, 1.1, size="") + more)
        if k == 0:
            a, b = spot3((-1.3, 0, 0), v)[0], spot3((1.3, 0, 0), v)[0]
            c.segment(a, b, color=WARM_EDGE, width=1.4)
        c.label((v[3][0], 0.5), n, pos="center")
    c.arrow((5.75, 3.1), (7.35, 3.1), color=TURN, width=1.6)
    c.label((6.55, 3.55), r"y \to z", pos="center", size="small")
    c.label((6.55, 2.65), r"xy \to xz", pos="center", size="small")
