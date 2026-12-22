"""F3, Chapter 13, fig:con-gravity-disagrees. Sixteen values of the constant of gravitation. Data: Mohr and others 2025, Table XXX."""

from _f3_13 import FIXED, G_RB, G_Z, GRAVITY, READ, tint

from chb.figlib import BACK, FULL, figure

G, U = 6.67430, 0.00015
assert f"{G_RB:.1f}" == "3.6" and sum(abs(z) < 1 for z in G_Z) == 5 and [r[0] for r, z in zip(GRAVITY, G_Z, strict=True) if abs(z) > 5] == ["BIPM 2014", "JILA 2018"]


@figure("f3-13-gravity-disagrees", size=(FULL, 3.5), kind="graph",
        alt="Sixteen points with bars, in the order of their years from 1982 to 2018, on an axis from 6.671 to 6.676. They lie between 6.672 and "
            "6.676, and many bars do not reach each other. A band at 6.6743 shows the value of the table with its widened uncertainty.")
def gravity_disagrees(c):
    def x(v):
        return 4.2 + 1650 * (v - 6.6708)

    top = 7.0
    c.polygon([(x(G - U), 0), (x(G + U), 0), (x(G + U), top), (x(G - U), top)], fill=tint(FIXED, 0.7), color="none", width=0, layer=BACK)
    c.segment((x(G), 0), (x(G), top), color=FIXED, width=0.8)
    c.segment((x(6.6708), 0), (x(6.6761), 0), width=0.8)
    for k in range(6):
        v = 6.671 + 0.001 * k
        c.segment((x(v), 0), (x(v), -0.1), width=0.6)
        c.label((x(v), -0.1), f"{v:.3f}", pos="below", size="footnotesize", tick=True)
    c.label((x(6.6735), -0.95), r"G,\ 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}", pos="center")
    for i, (name, v, u) in enumerate(GRAVITY):
        y = 6.75 - 0.43 * i
        c.text((0, y), name, pos="right", gap=0, size="footnotesize")
        c.segment((x(v - u), y), (x(v + u), y), color=READ, width=1.5)
        for e in (v - u, v + u):
            c.segment((x(e), y - 0.09), (x(e), y + 0.09), color=READ, width=0.8)
        c.point((x(v), y), color=READ, r=2.0)
