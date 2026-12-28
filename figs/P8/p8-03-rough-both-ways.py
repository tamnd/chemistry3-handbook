import math

from _p8_03 import EDGE, GREY, LEAF, STRUT, cos, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
R, F = 1.8, 0.10


def full(th):
    return math.degrees(math.acos(max(-1.0, min(1.0, R * cos(th)))))


def tops(th):
    return math.degrees(math.acos(F * (1 + cos(th)) - 1))


@figure("p8-03-rough-both-ways", size=(0.95 * FULL, 2.9), kind="graph",
        alt="The angle that is seen, from 0 to 180 degrees, against the angle on a smooth piece. A straight grey line is the smooth floor. A "
            "steeper curve crosses it at 90 degrees: below 90 it lies lower, above 90 it lies higher. Near the top a third line starts at "
            "154 degrees for a smooth angle of 90 and rises slowly.")
def rough(c):
    page(c, 0.95 * FULL, 2.9)
    f = ph.Frame(c, (0, 180), (0, 180), box=(1.35, 1.15, 9.0, 6.75))
    f.axes(r"\text{angle on a smooth piece, degrees}", r"\text{angle that is seen, degrees}", xticks=[0, 30, 60, 90, 120, 150, 180],
           yticks=[0, 30, 60, 90, 120, 150, 180])
    f.curve(lambda x: x, 0, 180, color=GREY, width=1.2)
    a = math.degrees(math.acos(1 / R))
    f.curve(full, a, 180 - a, color=EDGE, width=2.2)
    f.curve(tops, 90, 180, color=LEAF, width=2.2, dash="dashed")
    c.text((9.25, f(0, tops(180))[1] - 0.05), STRUT + r"on the tops, $f=0.10$", pos="right", color=LEAF)
    x, y = f(112, full(112))
    c.segment((x + 0.1, y), (9.2, y), color=GREY, width=0.5, dash="dotted")
    c.text((9.25, y), STRUT + r"valleys full, $r_\mathrm{w}=1.8$", pos="right", color=EDGE)
    x, y = f(105, 105)
    c.segment((x + 0.1, y), (9.2, y), color=GREY, width=0.5, dash="dotted")
    c.text((9.25, y), STRUT + "smooth", pos="right", color=GREY)
    c.text(f(38, 135), STRUT + "above the grey line:", color=GREY)
    c.text(f(38, 120), STRUT + "drier when rough", color=GREY)
    c.text(f(138, 45), STRUT + "below the grey line:", color=GREY)
    c.text(f(138, 30), STRUT + "wetter when rough", color=GREY)
