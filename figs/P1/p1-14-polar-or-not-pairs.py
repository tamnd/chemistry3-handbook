"""P1, Chapter 14, fig:sti-polar-or-not-pairs. Seven pairs of nearly equal mass, one molecule of each with a larger dipole."""

from _p1_14 import HOT, PAIRS, PULL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-14-polar-or-not-pairs", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Seven rows on one scale of the boiling point in degrees Celsius. Each row joins a molecule without a dipole to a "
            "polar one of the same mass, which always boils higher. N2 and CO differ by 4 degrees, SiH4 and PH3 by 24, F2 "
            "and HCl by 103, GeH4 and AsH3 by 26, ethane and formaldehyde by 69, propane and dimethyl ether by 17, butane "
            "and acetone by 57.")
def pairs(c):
    f = ph.Frame(c, (-250, 150), (0, 7.6))
    f.axes(r"t_\mathrm{b}", "", r"\mathrm{°C}", "", xticks=range(-200, 101, 50), yticks=(), grid=False)
    for i, (a, ta, b, tb, mu) in enumerate(PAIRS):
        y, ta, tb = 7 - i, ta - 273.15, tb - 273.15
        c.path([f(ta, y), f(tb, y)], color="muted", width=1.6)
        f.point(ta, y, color=PULL, hollow=True)
        f.point(tb, y, color=HOT)
        c.label(f(ta, y), rf"\mathrm{{{a}}}", pos="left", color=PULL, gap=5)
        c.label(f(tb, y), rf"\mathrm{{{b}}},\ {mu:.3g}\ \mathrm{{D}}" if mu != 0.2 and mu != 1.3 else
                rf"\mathrm{{{b}}},\ {mu:.2f}\ \mathrm{{D}}", pos="right", color=HOT, gap=5)
