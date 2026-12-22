"""P1, Chapter 14, fig:sti-chloromethanes. Methane with zero to four chlorine atoms: the dipole falls, the boiling point climbs."""

from _p1_14 import HOT, PULL, celsius

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FORMULAS = ("CH_4", "CH_3Cl", "CH_2Cl_2", "CHCl_3", "CCl_4")
DIPOLES = (0, 1.87, 1.60, 1.01, 0)                       # debye (Nelson, Lide and Maryott 1967)
BOILS = (celsius("methane"), celsius("chloromethane"), 40, 61.2, celsius("tetrachloromethane"))
assert [round(t, 1) for t in BOILS] == [-161.5, -24.2, 40, 61.2, 76.7]


@figure("p1-14-chloromethanes", size=(FULL, 2.5), panels=2, share=False, aspect="auto", kind="graph",
        alt="Two graphs against the number of chlorine atoms in the molecule, 0 to 4. Left: the dipole moment is 0, 1.87, "
            "1.60, 1.01 and 0 debye, a hill. Right: the boiling point climbs all the way, from minus 161.5 through minus "
            "24.2, 40 and 61.2 to 76.7 degrees Celsius.")
def chloromethanes(left, right):
    f = ph.Frame(left, (-1.3, 5.0), (0, 2.4), box=(0, 0, 9, 6.4))
    f.axes(r"\mathrm{Cl\ atoms}", r"\mu", "", r"\mathrm{D}", xticks=(0, 1, 2, 3, 4), yticks=(1, 2), grid=False)
    g = ph.Frame(right, (-1.3, 5.0), (-190, 125), box=(0, 0, 9, 6.4))
    g.axes(r"\mathrm{Cl\ atoms}", r"t_\mathrm{b}", "", "°C", xticks=(0, 1, 2, 3, 4), yticks=(-150, -100, -50, 0, 50, 100), grid=False)
    for frame, c, values, colour in ((f, left, DIPOLES, HOT), (g, right, BOILS, PULL)):
        c.path([frame(n, v) for n, v in enumerate(values)], color=colour, width=1.0, dash="dashed")
        for n, v in enumerate(values):
            frame.point(n, v, color=colour)
    for n, name in enumerate(FORMULAS):
        left.label(f(n, DIPOLES[n]), rf"\mathrm{{{name}}}", pos="above left" if n == 0 else "above right", gap=4)
    left.caption, right.caption = "the dipole moment", "the boiling point"
