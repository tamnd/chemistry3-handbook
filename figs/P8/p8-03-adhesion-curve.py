from _p8_03 import EDGE, GREY, STRUT, cos, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
SOLIDS = [("glass", 43.7, "right"), ("acrylic glass", 77.6, "right"), ("nylon", 91.0, "right"), ("Teflon", 107.2, "right")]


@figure("p8-03-adhesion-curve", size=(0.95 * FULL, 2.6), kind="graph",
        alt="The work of adhesion of water against the contact angle. The curve falls from 145 millijoules for each square metre at 0 degrees "
            "to 0 at 180 degrees. On it lie glass at 44 degrees and 125, acrylic glass at 78 and 88, nylon at 91 and 71, and Teflon at 107 "
            "and 51.")
def adhesion(c):
    page(c, 0.95 * FULL, 2.6)
    f = ph.Frame(c, (0, 180), (0, 150), box=(1.35, 1.15, 12.0, 6.0))
    f.axes(r"\text{contact angle, degrees}", r"\text{work of adhesion, mJ/m}^2", xticks=[0, 30, 60, 90, 120, 150, 180], yticks=[0, 30, 60, 90, 120, 150])
    c.segment(f(90, 0), f(90, 72.5), color=GREY, width=0.8, dash="dashed")
    c.segment(f(0, 72.5), f(90, 72.5), color=GREY, width=0.8, dash="dashed")
    f.curve(lambda x: 72.5 * (1 + cos(x)), 0, 180, color=EDGE, width=2.0)
    for name, th, pos in SOLIDS:
        w = 72.5 * (1 + cos(th))
        dot(c, f(th, w), r=0.09)
        x, y = f(th, w)
        c.text((x + 0.2, y + 0.18), STRUT + f"{name}, {w:.0f}", pos=pos)
    x, y = f(45, 72.5)
    c.text((x, y - 0.25), STRUT + "half of the full hold", color=GREY)
