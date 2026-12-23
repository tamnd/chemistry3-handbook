"""Q1, Chapter 2, fig:box-problem-two-currents. An invented needle: the current at six distances. It falls to 0.21 with each 75 pm."""

from _q1_02 import INK, WIDE, frame, math, page, text

from chb.figlib import figure

H = 2.7


@figure("q1-02-problem-two-currents", size=(WIDE, H), kind="graph",
        alt="The current as a share on a logarithmic scale from 1 down to 0.0001 against the way of the needle from 0 to 375 picometres. Six open rings lie on a straight line and fall to 0.21 with each step of 75 "
            "picometres: 1, 0.21, 0.044, 0.0093, 0.0019, 0.0004.")
def currents(c):
    page(c, WIDE, H)
    f = frame(c, (0, 375), (-4, 0), (1.6, 1.0, 9.7, 5.8))
    c.path([f(0, -4), f(375, -4) + (0.35, 0)], color=INK, width=0.5, arrow="->")
    c.path([f(0, -4), f(0, 0) + (0, 0.35)], color=INK, width=0.5, arrow="->")
    for x in range(0, 376, 75):
        c.tick(f(x, -4), (0, 1))
        c.path([f(x, -4), f(x, 0)], color="light", width=0.4)
        text(c, *f(x, -4), str(x), INK, "below", gap=3)
        c.point(f(x, x / 75 * math.log10(0.21)), color=INK, r=2.8, hollow=True)
    for p in range(-4, 1):
        c.tick(f(0, p), (1, 0))
        c.path([f(0, p), f(375, p)], color="light", width=0.4)
        text(c, *f(0, p), "1" if p == 0 else f"$10^{{{p}}}$", INK, "left", gap=3)
    text(c, *f(187, -4) - (0, 0.72), "way of the needle in pm", INK)
    text(c, *f(0, 0) + (0, 0.4), "current, as a share", INK, "right", gap=4)
    text(c, *f(375, -0.35), "invented", INK, "left", gap=2)
