"""P1, Chapter 5, fig:lin-hydrogen-and-ion. The levels of the atom H and of the ion He+ on one scale of energy."""

from _p1_05 import EHE, level

from chb.figlib import WIDE, figure

for _n in range(1, 5):
    assert abs(level(2 * _n, 2) - level(_n)) < 1e-9
    assert abs(level(_n, 2) + EHE / _n ** 2) < 0.03


@figure("p1-05-hydrogen-and-ion", size=(WIDE, 3.3), kind="energy-profile",
        alt="Two ladders of levels beside one scale from minus 60 to 0 electronvolts. Hydrogen has its lowest level at minus "
            "13.6. The ion He plus has its lowest level at minus 54.4 and its second at minus 13.6, at the height of the "
            "lowest level of hydrogen. A dashed line joins the two.")
def hydrogen_and_ion(c):
    k = 0.1

    def y(e):
        return k * (e + 58)

    c.arrow((0, 0), (0, y(3)), color="ink", width=0.8)
    c.text((0, y(3)), "energy in eV", pos="right", gap=5)
    for e in range(-50, 1, 10):
        c.segment((-0.08, y(e)), (0, y(e)), color="ink", width=0.6)
        c.text((-0.08, y(e)), f"{e}".replace("-", "−"), pos="left", gap=3, size="footnotesize")
    for x0, z, name in ((1.9, 1, r"\mathrm{H}"), (6.0, 2, r"\mathrm{He^{+}}")):
        for n in range(1, 25):
            c.segment((x0, y(level(n, z))), (x0 + 1.9, y(level(n, z))), color="accent", width=1.6 if n < 5 else 0.4)
        c.label((x0 + 0.95, y(-58)), name, pos="center")
        for n in (1, 2) if z == 1 else (1, 2, 3):
            c.label((x0 + 1.9, y(level(n, z))), f"n = {n}", pos="right", gap=4, size="footnotesize")
            if (z, n) != (2, 2) and n != 3:
                c.text((x0, y(level(n, z))), f"{level(n, z):.1f}".replace("-", "−"), pos="left", gap=4, size="footnotesize")
    c.segment((4.85, y(level(1))), (5.95, y(level(1))), color="muted", width=0.7, dash="dashed")
    c.text((8.9, y(-30)), "every step of the ion", pos="center", size="footnotesize")
    c.text((8.9, y(-34)), "is four times as large", pos="center", size="footnotesize")
