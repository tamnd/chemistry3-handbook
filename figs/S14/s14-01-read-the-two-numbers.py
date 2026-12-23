"""S14, Chapter 1, fig:tie-read-two-numbers. The two numbers of a bond on the curve of H2."""

from _s14_01 import MARK, PULL, PUSH, hydrogen, page, well

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("s14-01-read-the-two-numbers", size=(WIDE, 2.7), kind="graph",
        alt="The curve of two hydrogen atoms with two arrows. One arrow goes along the lower axis from zero to 74 pm: the bond length. The other goes up "
            "from the lowest point to zero: the depth of 4.75 eV.")
def two_numbers(c):
    page(c, WIDE, 2.7)
    f = ph.Frame(c, (0, 300), (-6, 1), box=(1.1, 0.75, 9.4, 6.1))
    f.axes("d", "E", "pm", "eV", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(-6, -5, -4, -3, -2, -1, 0, 1))
    well(f, hydrogen, 30, 300, marks=False)
    low = hydrogen(74)
    f.point(74, low, color=MARK, r=2.6)
    c.arrow(f(74, low + 0.08), f(74, 0), color=PUSH, width=1.7)
    c.text(f(78, -1.55), "how deep:", pos="right", color=PUSH)
    c.label(f(78, -2.1), r"4.75\ \mathrm{eV}", pos="right", color=PUSH)
    c.path([f(74, low - 0.1), f(74, -5.45)], color="muted", width=0.7, dash="dashed")
    c.arrow(f(0, -5.45), f(74, -5.45), color=PULL, width=1.7)
    c.text(f(80, -5.45), r"how far apart: 74 pm", pos="right", color=PULL)
