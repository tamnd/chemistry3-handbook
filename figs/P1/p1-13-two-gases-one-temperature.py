"""P1, Chapter 13, fig:gas-two-gases-one-temperature. The speed and the mean energy of five gases at 25 degrees Celsius."""

from _p1_13 import AIR, PUSH, tint
from _p1_13_law import R
from _p1_13_speed import MASS, ROOM, rms

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TEX = {"H2": r"\mathrm{H_2}", "He": r"\mathrm{He}", "N2": r"\mathrm{N_2}", "O2": r"\mathrm{O_2}", "CO2": r"\mathrm{CO_2}"}
NA = 6.02214076e23


def energy(M):
    """The mean energy of motion of one molecule in 1e-21 J, from its mass and its speed."""
    return 0.5 * M * 1e-3 / NA * rms(M, ROOM) ** 2 * 1e21


assert all(round(energy(M), 2) == 6.17 for M in MASS.values()) and round(1.5 * R * ROOM / 1000, 2) == 3.72


@figure("p1-13-two-gases-one-temperature", size=(FULL, 2.3), kind="graph",
        alt="Bars for five gases at 25 degrees Celsius. The speeds fall with the mass of the molecule: hydrogen 1921 "
            "metres per second, helium 1363, nitrogen 515, oxygen 482, carbon dioxide 411. The mean energies of motion "
            "are the same for all five, 6.17 times ten to the minus 21 joule.")
def two_gases_one_temperature(c):
    for x0, wide, top, fill, value, words, head in (
            (0, 13, 2000, AIR, lambda M: rms(M, ROOM), lambda x: f"{x:.0f}", "speed in m/s"),
            (16, 7.4, 8, PUSH, energy, lambda x: f"{x:.2f}", r"mean energy in $10^{-21}$ J")):
        f = ph.Frame(c, (0, top), (0, 5), box=(x0, 0, x0 + wide, 8.2))
        c.segment(f(0, 0), f(0, 5), width=1.0)
        for i, (gas, M) in enumerate(MASS.items()):
            y, v = 4.5 - i, value(M)
            c.polygon(list(f.pts([0, v, v, 0], [y - 0.32, y - 0.32, y + 0.32, y + 0.32])), fill=tint(fill, 0.55), width=0.8)
            if x0 == 0:
                c.text((x0 - 0.35, f(0, y)[1]), f"${TEX[gas]}$", pos="left")
            c.text((f(v, y)[0] + 0.25, f(0, y)[1]), words(v), pos="right", size="footnotesize")
        c.text((x0 + wide / 2, -0.9), head)
    c.view(-2.2, 25.2, -1.5, 8.5)
