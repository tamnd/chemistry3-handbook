"""F1, Chapter 7, fig:req-tank. A stirred tank with a flow through it, in section."""

from _f1_07 import A, B, C

from chb.figlib import FULL, figure, tint

LIQUID = tint(A, 0.72)


@figure("f1-07-tank", size=(FULL, 3.1), kind="apparatus",
        alt="A tank in section, three quarters full, with a stirrer. A pipe from the upper left lets a solution drop in, and a pipe on the right side "
            "lets it run out. Labels: comes in, goes out, is used by the reaction; the volume and the concentration are the same everywhere.")
def tank(c):
    c.path([(6.0, 0.6), (13.0, 0.6), (13.0, 5.6), (6.0, 5.6)], closed=True, color=None, fill=LIQUID)
    # the pipe that brings the solution, and the falling stream
    c.path([(0.4, 7.7), (7.3, 7.7), (7.3, 7.0), (6.7, 7.0), (6.7, 7.2), (0.4, 7.2)], closed=True, color=None, fill=tint(A, 0.45))
    c.path([(6.85, 7.0), (7.15, 7.0), (7.1, 5.6), (6.9, 5.6)], closed=True, color=None, fill=tint(A, 0.45))
    c.path([(0.4, 7.7), (7.3, 7.7), (7.3, 7.0)], width=1.2)
    c.path([(0.4, 7.2), (6.7, 7.2), (6.7, 7.0)], width=1.2)
    # the pipe that takes it away, at the height of the surface
    c.path([(13.0, 5.6), (18.6, 5.6), (18.6, 5.1), (13.0, 5.1)], closed=True, color=None, fill=LIQUID)
    c.path([(13.0, 7.2), (13.0, 6.2), (18.6, 6.2)], width=1.6)
    c.path([(18.6, 5.1), (13.0, 5.1), (13.0, 0.6), (6.0, 0.6), (6.0, 6.7)], width=1.6)
    c.path([(6.0, 5.6), (13.0, 5.6)], color=A, width=0.8)
    # the stirrer
    c.segment((9.8, 9.0), (9.8, 1.7), width=1.6)
    c.polygon([(8.7, 1.45), (9.8, 1.6), (10.9, 1.45), (10.9, 1.95), (9.8, 1.8), (8.7, 1.95)], fill="#9AA0A6", width=0.8)
    c.path([(9.35, 8.5), (9.45, 8.2), (9.95, 8.15), (10.3, 8.35), (10.2, 8.65)], width=0.9, arrow="->", smooth=True)
    c.arrow((1.0, 8.2), (4.2, 8.2), color=A, width=1.6)
    c.arrow((14.4, 6.8), (17.6, 6.8), color=B, width=1.6)
    c.text((0.4, 6.5), "comes in:", pos="right", gap=0, color=A)
    c.label((0.4, 5.7), r"\dot V\,c_\mathrm{in}", pos="right", gap=0, color=A)
    c.text((14.4, 7.6), "goes out:", pos="right", gap=0, color=B)
    c.label((17.0, 7.6), r"\dot V\,c", pos="right", gap=0, color=B)
    c.text((14.4, 2.9), "is used:", pos="right", gap=0, color=C)
    c.label((16.7, 2.9), r"k\,c\,V", pos="right", gap=0, color=C)
    c.helper((14.2, 2.9), (12.0, 2.9))
    c.label((7.6, 3.4), r"V,\ c", pos="center")
    c.view(0, 20.4, 0.2, 9.3)
