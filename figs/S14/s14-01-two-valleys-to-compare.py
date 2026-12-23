"""S14, Chapter 1, fig:tie-two-valleys. The curves of H2 and Cl2 on one pair of axes."""

from _s14_01 import CL_LENGTH, MARK, PUSH, chlorine, hydrogen, page, well

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("s14-01-two-valleys-to-compare", size=(WIDE, 2.6), kind="graph",
        alt="Two valleys on one pair of axes. The one of hydrogen has its lowest point at 74 pm and 4.75 eV below zero. The one of chlorine has it at 199 "
            "pm and 2.51 eV below zero, and it is drawn with a dashed line.")
def two_valleys(c):
    page(c, WIDE, 2.6)
    f = ph.Frame(c, (0, 400), (-5, 1), box=(1.0, 0.75, 9.4, 5.9))
    f.axes("d", "E", "pm", "eV", xticks=(0, 50, 100, 150, 200, 250, 300, 350, 400), yticks=(-5, -4, -3, -2, -1, 0, 1))
    well(f, hydrogen, 30, 400, length=74)
    well(f, chlorine, 120, 400, colour=PUSH, length=CL_LENGTH, dash="dashed")
    c.label(f(90, -4.6), r"\mathrm{H_2}", pos="right", color=MARK)
    c.label(f(212, -2.75), r"\mathrm{Cl_2}", pos="right", color=PUSH)
