"""T6, Chapter 1, section 2. The balance of A around a stirred tank."""

from _t6 import A, TANK, box_line, page, words
from _t6_01 import FULL, figure
from _vessels import tank

H = 2.6


@figure("t6-01-box-of-a", size=(FULL, H), kind="drawing",
        alt="A dotted box around a stirred tank. An arrow brings in the volume flow times the concentration of the feed, an arrow takes out the volume flow times the concentration in the tank. Inside, the rate times the volume is used up. In the tank and in the outlet stands the same concentration c.")
def way(c):
    page(c, FULL, H)
    t = tank(c, 6.6, 1.3, w=2.9, h=2.6, reach=2.2)
    box_line(c, 4.5, 0.6, 8.7, 6.2)
    words(c, 6.6, 0.3, "the line of the balance", colour="mutedtext")
    words(c, 1.4, t["in"][1] + 0.75, [r"in", r"$\dot V c_0$"], colour=A, line=0.5)
    words(c, 11.6, t["out"][1] + 0.75, [r"out", r"$\dot V c$"], colour=A, line=0.5)
    words(c, 5.85, 2.55, r"$c$", colour=A)
    words(c, 9.35, t["out"][1] - 0.45, r"$c$", colour=A)
    words(c, 7.5, 2.55, r"$c$", colour=A)
    words(c, 2.1, 1.9, ["used up inside", r"$r\,V$"], colour=TANK, line=0.5)
    c.arrow((3.35, 1.8), (5.15, 1.8), color=TANK, width=1.1)
