"""S13, Chapter 12, fig:dec-gamma-leaves. The levels of radon-222 after the decay of radium-226, with the gamma ray between them."""

from _s13 import page
from _s13_12 import ALPHA, GAMMA, ray

from chb.figlib import FULL, figure

STEP, HIGH, LOW, FEW = 186.2, 4601, 4784, 6      # thousands of eV, and the share in percent (IAEA, read on 2026-12-23)
assert abs((LOW - HIGH) - STEP * 222 / 226) < 1.0      # the two alpha energies differ by the step, but for the recoil


@figure("s13-12-gamma-leaves", size=(FULL, 2.3), kind="energy-profile",
        alt="Levels of energy. At the upper left the level of radium-226. Two arrows of alpha decay go down from it to the right: 94 "
            "of 100 go to the lowest level of radon-222, and 6 of 100 go to a level that is higher by 186 thousand electronvolts. "
            "From this level a wave, the gamma ray, goes down to the lowest level.")
def levels(c):
    page(c, FULL, 2.3)
    c.segment((0.6, 5.1), (3.6, 5.1), color="ink", width=1.8)
    c.text((2.1, 5.45), "radium-226")
    c.segment((6.6, 1.0), (11.2, 1.0), color="ink", width=1.8)
    c.segment((6.6, 2.9), (11.2, 2.9), color="ink", width=1.8)
    c.text((8.9, 0.6), "radon-222")
    c.label((11.4, 1.0), "0", pos="right")
    c.label((11.4, 2.9), f"{STEP:.0f}", pos="right")
    c.text((11.9, 3.75), "Energy", pos="center", size="footnotesize")
    c.text((11.9, 3.4), "(1000 eV)", pos="center", size="footnotesize")
    c.arrow((2.4, 5.0), (6.5, 1.05), color=ALPHA, width=1.6)
    c.arrow((3.2, 5.0), (6.5, 2.95), color=ALPHA, width=1.0)
    c.text((2.45, 2.95), "94 of 100", color=ALPHA)
    c.text((6.0, 4.35), f"{FEW} of 100", color=ALPHA)
    ray(c, (9.4, 2.85), (9.4, 1.05), GAMMA, waves=5)
    c.text((8.2, 1.95), "gamma ray", color=GAMMA)
