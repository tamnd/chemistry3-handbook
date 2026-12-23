"""S13, Chapter 12, fig:dec-beta-leaves. Hydrogen-3 becomes helium-3, and an electron leaves."""

from _s13 import electron, page
from _s13_12 import BETA, neutron, proton

from chb.figlib import FULL, figure


def three(c, x, y, r, kinds):
    for (u, v), ball in zip(((0, 1.1), (-0.96, -0.56), (0.96, -0.56)), kinds, strict=True):
        ball(c, x + u * r, y + v * r, r)


@figure("s13-12-beta-leaves", size=(FULL, 1.6), kind="particles",
        alt="A nucleus of hydrogen-3 with one proton and two neutrons. An arrow leads to a nucleus of helium-3 with two protons and "
            "one neutron. The ball that was a neutron is a proton now, and it has a ring. An electron flies away to the right.")
def leaves(c):
    page(c, FULL, 1.6)
    y, r = 2.4, 0.42
    three(c, 1.9, y, r, (proton, neutron, neutron))
    c.text((1.9, 0.85), "hydrogen-3")
    c.text((1.9, 0.35), "1 proton, 2 neutrons", size="footnotesize")
    c.arrow((3.2, y), (5.3, y), color="ink", width=1.0)
    three(c, 6.7, y, r, (proton, neutron, proton))
    c.circle((6.7 + 0.96 * r, y - 0.56 * r), 1.2 * r, color="ink", width=1.0, dash="dashed")
    c.text((6.7, 0.85), "helium-3")
    c.text((6.7, 0.35), "2 protons, 1 neutron", size="footnotesize")
    c.arrow((8.1, y), (10.8, y), color=BETA, width=1.4)
    electron(c, 11.3, y, 0.2)
    c.text((11.3, 0.85), "electron", color=BETA)
    c.text((11.3, 0.35), "the beta particle", size="footnotesize")
