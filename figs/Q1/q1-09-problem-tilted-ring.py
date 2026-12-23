"""Q1, Chapter 9, fig:nud-problem-ring. A ring with a short arc on which the energy is higher."""

from _q1_09 import GREY, INK, KINETIC, TOTAL, WIDE, math, page, text

from chb.figlib import figure

H = 2.4
SPREAD = 40                                                        # degrees; the arc of 0.2 rad of the problem is drawn wider


@figure("q1-09-problem-tilted-ring", size=(WIDE, H), kind="drawing",
        alt="A ring. On a short arc at the right it is thick and red, with the letter h beside it. Two dashed lines from the middle go to the ends of the arc, and w stands between them. An arrow along the ring has the letter phi.")
def ring(c):
    page(c, WIDE, H)
    x, y, r = 4.6, 3.05, 2.3
    at = lambda t, q=r: (x + q * math.cos(math.radians(t)), y + q * math.sin(math.radians(t)))
    c.path([at(t) for t in range(SPREAD // 2, 361 - SPREAD // 2, 4)], color=TOTAL, width=2.0)
    c.path([at(t) for t in range(-SPREAD // 2, SPREAD // 2 + 1, 2)], color=KINETIC, width=6.0)
    for t in (-SPREAD / 2, SPREAD / 2):
        c.segment((x, y), at(t), color=GREY, width=0.9, dash="dashed")
    c.path([at(t, 1.3) for t in range(-SPREAD // 2, SPREAD // 2 + 1, 2)], color=INK, width=0.8)
    text(c, *at(0, 1.02), "$w$", INK)
    text(c, *at(0, r + 0.15), "higher by $h$", KINETIC, "right", gap=3)
    c.path([at(t, r + 0.35) for t in range(60, 121, 4)], color=INK, width=1.0, arrow="->")
    text(c, *at(122, r + 0.4), r"$\varphi$", INK, "left", gap=3)
    c.circle((x, y), 0.05, n=16, color=None, fill=INK)
