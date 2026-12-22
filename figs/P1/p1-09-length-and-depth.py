"""P1, Chapter 9, fig:bon-length-and-depth. The bond energy of eleven molecules of two atoms against the bond length."""

from _p1_09 import ENERGY, LENGTH, MARK, PULL, PUSH

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FAMILIES = ((("HF", "HCl", "HBr", "HI"), PULL, "solid"), (("F2", "Cl2", "Br2", "I2"), PUSH, "dashed"))
SIDE = {"HF": "above right", "HCl": "right", "HBr": "right", "HI": "right", "F2": "below", "H2": "left",
        "Cl2": "above right", "Br2": "above right", "I2": "above right", "N2": "right", "O2": "above right"}


def words(name):
    """The formula in upright letters, with its number below the line."""
    return rf"\mathrm{{{name.rstrip('2')}}}" + ("_2" if name.endswith("2") else "")


@figure("p1-09-length-and-depth", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph of the bond energy against the bond length for eleven molecules. From HF to HBr and HI the energy "
            "falls from 571 to 298 kJ/mol while the length grows from 92 to 161 pm. Chlorine, bromine and iodine fall "
            "in the same way, but fluorine lies far below the line of its family. Nitrogen is the highest, at 945.")
def length_and_depth(c):
    f = ph.Frame(c, (50, 290), (0, 1000))
    f.axes("d", "D", "pm", "kJ/mol", xticks=range(50, 291, 50), yticks=range(0, 1001, 200), grid=False, over=(8, 60))
    for names, colour, dash in FAMILIES:
        f.curve(([LENGTH[n] for n in names], [ENERGY[n] for n in names]), color=colour, width=0.9, dash=dash)
        for n in names:
            f.point(LENGTH[n], ENERGY[n], color=colour)
            c.label((LENGTH[n], ENERGY[n]), words(n), pos=SIDE[n], color=colour, gap=3)
    for n in ("H2", "N2", "O2"):
        f.point(LENGTH[n], ENERGY[n], color=MARK)
        c.label((LENGTH[n], ENERGY[n]), words(n), pos=SIDE[n], color=MARK, gap=4)
