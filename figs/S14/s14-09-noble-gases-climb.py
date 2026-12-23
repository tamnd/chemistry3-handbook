"""S14, Chapter 9, fig:gec-noble-gases-climb. The boiling points of the six noble gases above their number of electrons."""

from _s14 import MARK, page
from _s14_09 import celsius, deg

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

SIX = (("helium", 2), ("neon", 10), ("argon", 18), ("krypton", 36), ("xenon", 54), ("radon", 86))
assert [round(celsius(n)) for n, _ in SIX] == [-269, -246, -186, -153, -108, -62]


@figure("s14-09-noble-gases-climb", size=(FULL, 2.75), kind="graph",
        alt="Six columns that stand on the lowest temperature, -273 °C, and reach up to the boiling point: helium -269, neon -246, argon -186, krypton -153, xenon -108 "
            "and radon -62 °C. The numbers of electrons under the names are 2, 10, 18, 36, 54 and 86.")
def climb(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 6), (-273.15, -20), box=(1.7, 1.5, 13.0, 6.3))
    for t in (-250, -200, -150, -100, -50):
        c.segment(f(0, t), f(6, t), color="light", width=0.6)
        c.text(f(0, t), f"$-${-t} °C", pos="left", size="small")
    c.segment(f(0, -273.15), f(6, -273.15), width=1.0)
    for k, (name, electrons) in enumerate(SIX):
        t = celsius(name)
        p, q = f(k + 0.24, -273.15), f(k + 0.76, t)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(MARK, 0.55), color=MARK, width=0.9)
        c.text(((p[0] + q[0]) / 2, q[1] + 0.28), deg(t, False), color=MARK)
        c.text(((p[0] + q[0]) / 2, 1.1), r"\strut " + name, size="small")
        c.text(((p[0] + q[0]) / 2, 0.55), r"\strut " + str(electrons), size="small")
    c.text((1.55, 0.55), r"\strut electrons", pos="left", gap=0, size="small")
