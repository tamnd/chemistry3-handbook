"""P1, Chapter 5, fig:lin-ladder-to-zero. The levels of hydrogen on one true scale of energy, with zero for the electron
that is free and at rest."""

from _p1_05 import E1, MOLAR, level

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

assert round(E1 * MOLAR) == 1312


@figure("p1-05-ladder-to-zero", size=(WIDE, 3.5), kind="energy-profile",
        alt="A scale of energy from minus 14 to plus 2 electronvolts. The levels of hydrogen lie at minus 13.598, minus "
            "3.400, minus 1.511, minus 0.850 and minus 0.544, and crowd toward zero. Above zero a shaded region stands for "
            "a free electron with any energy. An arrow of 13.598 electronvolts leads from the lowest level to zero.")
def ladder_to_zero(c):
    k = 0.4

    def y(e):
        return k * (e + 14)

    c.arrow((0, 0), (0, y(2.6)), color="ink", width=0.8)
    c.text((0, y(2.6)), "energy in eV", pos="right", gap=5)
    for e in range(-14, 3, 2):
        c.segment((-0.08, y(e)), (0, y(e)), color="ink", width=0.6)
        c.text((-0.08, y(e)), f"{e}".replace("-", "−"), pos="left", gap=3, size="footnotesize")
    c.polygon([(0.5, y(0)), (6.2, y(0)), (6.2, y(2)), (0.5, y(2))], color=None, fill="#DBEAFE", layer=BACK)
    c.text((3.35, y(1)), "free: any energy", pos="center")
    c.segment((0.5, y(0)), (6.2, y(0)), color="ink", width=0.8, dash="dashed")
    for n in range(1, 30):
        c.segment((0.5, y(level(n))), (6.2, y(level(n))), color="accent", width=1.6 if n < 4 else 0.9 if n < 6 else 0.35)
    for n, dy in ((1, 0), (2, 0), (3, -0.04)):
        c.label((6.2, y(level(n)) + dy), f"n = {n}", pos="right", gap=5, size="footnotesize")
        c.text((7.7, y(level(n)) + dy), f"{level(n):.3f}".replace("-", "−"), pos="right", gap=0, size="footnotesize")
    c.text((6.2, y(0)), "0: apart and at rest", pos="right", gap=5, size="footnotesize")
    c.text((3.35, y(-8.5)), "between the levels: nothing", pos="center", color="mutedtext")
    ph.dimension(c, (9.9, y(-E1)), (9.9, y(0)), None)
    for i, t in enumerate(("to free the", "electron:", "13.598 eV")):
        c.text((10.05, y(-6) - 0.42 * i), t, pos="right", gap=2, size="footnotesize")
    c.segment((9.5, y(-E1)), (10.1, y(-E1)), color="muted", width=0.4)
