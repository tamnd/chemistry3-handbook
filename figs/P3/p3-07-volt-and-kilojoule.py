"""P3, Chapter 7, fig:pot-volt-and-kilojoule. The energy of a mole of ions that crosses a voltage."""

from _p3_07 import FAR, STOCK, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


def energy(z, millivolt):
    return z * FAR * millivolt / 1e6                          # kJ/mol


assert round(energy(1, 100), 2) == 9.65 and round(energy(1, 70), 1) == 6.8 and round(energy(2, 70), 1) == 13.5


@figure("p3-07-volt-and-kilojoule", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two straight lines from zero: the energy of one mole of ions against the voltage. At 100 mV the line for charge "
            "number 1 is at 9.65 kJ/mol and the line for 2 at 19.3. A band from 40 to 100 mV marks the walls of cells.")
def lines(c):
    ph.plot_frame(c, 0, 150, 0, 30, x=r"\text{voltage}", xunit="mV", y=r"zF\,\Delta\varphi", yunit="kJ/mol", xticks=[0, 25, 50, 75, 100, 125, 150],
                  yticks=[0, 5, 10, 15, 20, 25, 30])
    c.path([(40, 0), (100, 0), (100, 30), (40, 30)], closed=True, color=None, fill=tint("#B45309", 0.8), layer=BACK)
    c.text((70, 27.6), "walls of cells", color="mutedtext")
    for z in (1, 2):
        c.function(lambda v, z=z: energy(z, v), 0, 150, color=STOCK, width=1.7)
        c.text((134, energy(z, 134)), f"$z = {z}$", pos="above left", color=STOCK, gap=3)
    c.point((100, energy(1, 100)), r=2.4)
    c.text((100, energy(1, 100)), "9.65", pos="below right", gap=4)
