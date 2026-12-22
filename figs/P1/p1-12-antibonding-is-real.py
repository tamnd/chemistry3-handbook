"""P1, Chapter 12, fig:mag-antibonding-is-real. One photon lifts the electron of H2+, and the ion comes apart."""

import math

from _p1_12 import D, DOWN, UP, level

from chb.figlib import FULL, figure, tint


@figure("p1-12-antibonding-is-real", size=(FULL, 1.75), kind="energy-profile",
        alt="Three frames of the ion H2 plus. First the electron is in the lower level and a photon arrives. Then the "
            "electron is in the upper level, at the same distance of the nuclei, and arrows on the nuclei point apart. "
            "Last a hydrogen atom and a bare proton fly away from each other.")
def real(c):
    c.fixed = 1.0
    s = 0.0095
    for i, (word, d) in enumerate((("a photon arrives", D), ("the electron is up", D), ("the ion is gone", 260))):
        x = 4.55 * i
        col = UP if i == 1 else DOWN
        for q in (-1, 1):
            if i < 2 or q < 0:
                c.circle((x + q * s * d / 2, 0), 0.5, fill=tint(col if i < 2 else "ink", 0.8), color=None)
        if i == 1:
            c.polygon([(x - 0.1, -0.52), (x + 0.1, -0.52), (x + 0.1, 0.52), (x - 0.1, 0.52)], fill="white", color=None)
        for q in (-1, 1):
            c.point((x + q * s * d / 2, 0), r=2.2)
            if i:
                a = x + q * (s * d / 2 + (0.0 if i == 1 else 0.0))
                c.arrow((a + 0.08 * q, 0), (a + 0.85 * q, 0), color="ink", width=1.3)
        c.text((x, -2.75), word, pos="center")
        if i < 2:
            level(c, x, -2.05, 0.4, DOWN, "u" if i == 0 else "", 0.46)
            level(c, x, -0.95, 0.4, UP, "u" if i == 1 else "", 0.46)
        else:
            c.label((x - s * d / 2, -0.6), r"\mathrm{H}", pos="below", gap=1)
            c.label((x + s * d / 2, -0.6), r"\mathrm{H^+}", pos="below", gap=1)
    wave = [(-2.0 + 0.02 * k, 0.95 - 0.35 * 0.02 * k + 0.11 * math.sin(0.02 * k * 2 * math.pi / 0.3)) for k in range(70)]
    c.path(wave, color="accent", width=1.2)
    c.arrow(wave[-1], (-0.42, 0.41), color="accent", width=1.2)
    c.arrow((4.55, -1.95), (4.55, -1.45), color="accent", width=1.2)
