"""Q1, Chapter 1, fig:col-squeeze-the-room. The still picture of the moving figure: a room of 53 pm and the curve of its price."""

import math

from _q1 import GREY, KINETIC, PLUS, page, tint
from _q1_01 import A0, graph, price

from chb.figlib import FULL, figure

R = 53
assert round(price(R), 1) == 13.6 and round(2 * math.pi * R) == 333 and round(math.sqrt(price(1) / 100), 1) == 19.5 and A0 < R


@figure("q1-01-squeeze-the-room", size=(FULL, 2.6), kind="graph", aspect="auto",
        alt="Left, a round room with the radius r of 53 picometres and a wave that goes once round it. The wavelength is 333 "
            "picometres, and the energy is 13.6 electronvolts. Right, the curve of the energy against r, steep near zero, with a "
            "point at 53 picometres.")
def squeeze(c):
    page(c, FULL, 2.6)
    q, s = (2.9, 3.6), 1.75
    c.circle(q, s, color=tint(GREY, 0.3), width=0.8, dash="dashed")
    pts = []
    for k in range(241):
        t = 2 * math.pi * k / 240
        r = s + 0.33 * math.sin(t)
        pts.append((q[0] + r * math.cos(t), q[1] + r * math.sin(t)))
    c.path(pts, color=PLUS, width=1.7)
    c.segment(q, (q[0] + s, q[1]), color="ink", width=0.8, arrow="->")
    c.text((q[0] + s / 2, q[1]), "$r$ = 53 pm", pos="above", gap=3, size="footnotesize")
    c.text((2.9, 0.95), "once round: 333 pm", pos="center")
    c.text((2.9, 0.35), "price: 13.6 eV", pos="center", color=KINETIC)
    f = graph(c, (0, 200), (0, 120), (7.1, 1.25, 13.0, 5.6), (0, 50, 100, 150, 200), (0, 40, 80, 120), "size of the room in pm",
              "price in eV")
    f.curve(price, math.sqrt(price(1) / 120), 200, color=KINETIC, width=1.8)
    c.points([f(R, price(R))], color="ink", r=2.8)
    c.segment(f(R, 0), f(R, price(R)), color=GREY, width=0.7, dash="dotted")
