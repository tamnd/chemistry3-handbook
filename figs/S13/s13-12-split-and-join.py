"""S13, Chapter 12, fig:dec-split-and-join. Fission of uranium-235 and fusion of two light nuclei."""

from _s13 import page
from _s13_12 import GAMMA, heap, neutron, proton, ray

from chb.figlib import FULL, figure

assert 235 + 1 == 141 + 92 + 3 and 92 == 56 + 36 and 2 + 1 == 3


@figure("s13-12-split-and-join", size=(FULL, 2.7), kind="particles",
        alt="On the left, fission: a neutron hits a nucleus of uranium-235. It breaks into barium-141, krypton-92 and three neutrons. "
            "On the right, fusion: a nucleus of hydrogen-2 and one of hydrogen-1 become a nucleus of helium-3, and a gamma ray "
            "leaves.")
def two(c):
    page(c, FULL, 2.7)
    c.text((3.3, 6.4), "fission")
    r = 0.075
    neutron(c, 0.35, 3.6, 0.12)
    c.arrow((0.55, 3.6), (1.0, 3.6), color="ink", width=0.9)
    a = heap(c, 2.3, 3.6, 92, 143, r)
    c.text((2.3, 1.95), "uranium-235", size="footnotesize")
    c.arrow((2.3 + a + 0.1, 3.6), (4.3, 3.6), color="ink", width=1.0)
    heap(c, 5.5, 4.65, 56, 85, r)
    c.text((5.5, 5.8), "barium-141", size="footnotesize")
    heap(c, 5.5, 2.2, 36, 56, r)
    c.text((5.5, 1.2), "krypton-92", size="footnotesize")
    for y in (3.05, 3.4, 3.75):
        neutron(c, 6.9, y, 0.12)
    c.text((7.0, 2.6), "3 neutrons", size="footnotesize")
    c.segment((7.85, 0.6), (7.85, 6.5), color="light", width=0.7)
    c.text((10.7, 6.4), "fusion")
    q = 0.26
    proton(c, 8.7, 4.75, q)
    neutron(c, 8.7 + 1.9 * q, 4.75, q)
    c.text((8.95, 5.35), "hydrogen-2", size="footnotesize")
    proton(c, 8.95, 2.5, q)
    c.text((8.95, 1.9), "hydrogen-1", size="footnotesize")
    c.arrow((9.6, 4.5), (10.5, 3.95), color="ink", width=1.0)
    c.arrow((9.4, 2.75), (10.5, 3.35), color="ink", width=1.0)
    for (u, v), ball in zip(((0, 1.1), (-0.96, -0.56), (0.96, -0.56)), (proton, neutron, proton), strict=True):
        ball(c, 11.3 + u * q, 3.6 + v * q, q)
    c.text((11.3, 2.75), "helium-3", size="footnotesize")
    ray(c, (11.9, 3.9), (13.0, 5.0), GAMMA, waves=4)
    c.text((12.4, 5.35), "gamma ray", size="footnotesize", color=GAMMA)
