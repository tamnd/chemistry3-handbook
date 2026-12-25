"""P5, Chapter 4, fig:shk-check-strong. Check question: the dipoles of three invented molecules against the length."""

from _p5_04 import (
    FULL,
    GREY,
    JUMP,
    SHAKE,
    TURN,
    Frame,
    across,
    figure,
    page,
    say,
    says,
    upright,
)

WIDE = 0.9 * FULL
H = 2.3


@figure("p5-04-check-strong-or-weak", size=(WIDE, H), kind="graph",
        alt="One graph with three straight lines. Line A stays near 3 debye. Line B rises from minus 0.1 to 0.5 debye. Line C rises from 1.05 to 1.35 debye. All lengths run from minus 10 to plus 10 picometres from rest.")
def draw(c):
    page(c, WIDE, H)
    f = Frame(c, (-10, 10), (-0.3, 3.4), (1.2, 1.35, 8.6, 5.1))
    across(c, f, (-10, -5, 0, 5, 10), "length from rest, pm")
    upright(c, f, (0, 1, 2, 3), "dipole, D", grid=True)
    c.segment(f(0, -0.3), f(0, 3.4), color=GREY, width=0.8, dash="dotted")
    for name, at, slope, colour, dash in (("A", 3.0, 0.002, TURN, "solid"), ("C", 1.2, 0.015, JUMP, "dotted"), ("B", 0.2, 0.03, SHAKE, "dashed")):
        c.segment(f(-10, at - 10 * slope), f(10, at + 10 * slope), color=colour, width=1.8, dash=dash)
        say(c, *(f(10, at + 10 * slope) + (0.15, 0)), f"{name}: {1000 * slope:g} mD per pm", color=colour)
    says(c, 3.4, 0.35, "invented numbers")
