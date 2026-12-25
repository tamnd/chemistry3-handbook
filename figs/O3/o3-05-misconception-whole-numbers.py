"""O3, Chapter 5, fig:hid-misconception-whole-numbers. Three slopes along one bend."""

from _o3 import IN, STRUT, tint
from _o3_05 import bend, graph, lg, model, order, page

from chb.figlib import FULL, figure


@figure("o3-05-misconception-whole-numbers", size=(FULL, 2.35), kind="graph",
        alt="A bent curve on two logarithmic axes with three small triangles. Their slopes are 0.8, 0.6 and 0.3 from left to right.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.8, 1.35, 10.6, 4.85), (-2.3, 0), (-0.8, 0.4), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, $\mathrm{s^{-1}}$", (-2, -1, 0), (lg(0.2), lg(0.5), 0, lg(2)),
              ["0.01", "0.1", "1"], ["0.2", "0.5", "1", "2"], grid=False)
    f.curve(lambda u: lg(bend(10 ** u)), -2.2, 0, color="ink", width=1.6)
    for b, n in ((0.0125, 0.8), (0.033, 0.6), (0.12, 0.3)):
        u, v = lg(b), lg(bend(b))
        assert round(order(b), 1) == n
        s = order(b)
        d = 0.17
        c.path([tuple(f(u - d, v - s * d)), tuple(f(u + d, v - s * d)), tuple(f(u + d, v + s * d))], closed=True, color=IN, width=1.0, fill=tint(IN, 0.85))
        c.circle(tuple(f(u, v)), 0.08, fill="white", color="ink", width=1.0)
        q = f(u + d, v)
        c.text((q[0] + 0.12, q[1] - 0.12), STRUT + f"slope {n}", pos="right", gap=0, color=IN)
    model(c, 13.3, 0.25)
