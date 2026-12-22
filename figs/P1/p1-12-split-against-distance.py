"""P1, Chapter 12, fig:mag-split-against-distance. The two energies of H2+ against the distance of the nuclei."""

from _p1_12 import DOWN, UP, ion

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-12-split-against-distance", size=(FULL, 3.0), kind="graph",
        alt="Two curves of energy against the distance of the nuclei of H2 plus, from 0 to 420 pm. Far away both are at "
            "zero. The curve of the difference rises all the way to the left. The curve of the sum falls to minus 1.76 eV "
            "at 132 pm and then goes up. A dot shows the measured ion: 105 pm and minus 2.65 eV.")
def split(c):
    f = ph.Frame(c, (0, 420), (-3.3, 8.6), box=(0, 0, 9.8, 6.0))
    f.axes("d", "E", "pm", "eV", xticks=range(0, 401, 50), yticks=range(-2, 9, 2), grid=False)
    c.path([f(0, 0), f(420, 0)], color="muted", width=0.7, dash="dashed")
    for sign, col in ((1, DOWN), (-1, UP)):
        ds = [d for d in range(55, 421) if ion(d, sign) < 8.4]
        f.curve((ds, [ion(d, sign) for d in ds]), color=col)
    c.path([f(150, 0), f(150, ion(150, -1))], color=UP, width=1.0, arrow="->")
    c.path([f(150, 0), f(150, ion(150))], color=DOWN, width=1.0, arrow="->")
    c.label(f(150, 2.1), f"+{ion(150, -1):.1f}", pos="right", gap=3, color=UP)
    c.label(f(150, -0.8), f"{ion(150):.1f}", pos="right", gap=3, color=DOWN)
    c.text(f(190, 3.4), "difference: apart is cheaper", pos="right", gap=0, color=UP)
    c.text(f(250, -1.6), "sum: a valley", pos="right", gap=0, color=DOWN)
    c.point(f(105.2, -2.65), hollow=True, r=2.2)
    c.text(f(105.2, -2.65), "measured ion", pos="right", gap=5)
    assert round(ion(150, -1), 1) == 4.2 and round(ion(150), 1) == -1.7
