"""P4, Chapter 6, fig:nev-map-of-fairness. Where the steady state and the short way give the constant to 5 percent."""

from _p4_06 import FORWARD, FULL, HIDDEN, THREE, exact, fairness, lg, page, short, steady

from chb.figlib import figure

for m, both in zip(THREE, ((True, True), (True, False), (True, False)), strict=True):
    assert (steady(*m) / exact(*m) < 1.05, short(*m) / exact(*m) < 1.05) == both


@figure("p4-06-map-of-fairness", size=(FULL, 3.0), kind="map",
        alt="A map with two logarithmic axes: across, the way back over the way on from 0.001 to 1000; up, k1 over the sum of the two ways out of B "
            "from 0.0001 to 1. The lower part is shaded: the steady state is good. Its border lies at 0.05 on the right and climbs to 1 on the left. "
            "A darker corner at the lower right, from a ratio of 20 on, is where the short way is good too. Three points are marked P, Q and R.")
def fair_map(c):
    page(c, FULL, 3.0)
    f = fairness(c, (1.7, 0.95, 12.6, 6.8))
    for (k1, km, k2), name, pos in zip(THREE, "PQR", ("above", "right", "below"), strict=True):
        p = f(lg(km / k2), lg(k1 / (km + k2)))
        c.point(p, color=HIDDEN, r=2.8)
        c.label(p, "\\mathrm{" + name + "}", pos=pos, gap=4, color=HIDDEN)
    c.text(f(-1.5, -2.5), "the steady state is good", pos="center", color=FORWARD)
    c.text(f(2.2, -3.4), "the short way too", pos="center", color="ink")
    c.text(f(1.4, -0.55), "B is not small: neither is good", pos="center")
