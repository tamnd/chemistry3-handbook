"""Q1, Chapter 4, fig:vib-summary-two-ladders. The ladder of a spring and the ladder of a turning molecule, each with what light sees of it."""

from _q1_04 import FULL, GREY, INK, KINETIC, POTENTIAL, TOTAL, frame, math, page, rungs, text

from chb.figlib import figure

H = 3.3


@figure("q1-04-summary-two-ladders", size=(FULL, H), kind="graph",
        alt="Left, a parabola with five equal steps; the lowest rung lies half a step above the bottom. Below it one line, for light sees one step. Right, the levels 0, 2, 6, 12 and 20 with 1, 3, 5, 7 and 9 short lines; below "
            "them four lines at equal distances.")
def ladders(c):
    page(c, FULL, H)
    f = frame(c, (-3.4, 3.4), (0, 5.2), (0.8, 2.5, 5.4, 7.6))
    f.curve(lambda q: q * q / 2, -3.22, 3.22, color=POTENTIAL, width=1.6)
    for v in range(5):
        e = v + 0.5
        half = math.sqrt(2 * e)
        rungs(c, f(-half, 0)[0], f(half, 0)[0], [f(0, e)[1]], width=1.8)
        text(c, f(half, 0)[0], f(0, e)[1], str(v), INK, "right", gap=5)
        if v:
            c.arrow(f(0, e - 1), f(0, e), color=KINETIC, width=1.0)
    c.arrow(f(-0.55, 0), f(-0.55, 0.5), color=INK, width=0.8, both=True)
    text(c, 3.1, 8.0, "shaking", INK, size="normalsize")
    g = frame(c, (-5, 5), (0, 21), (7.4, 2.5, 12.2, 7.6))
    for j in range(5):
        for m in range(-j, j + 1):
            x = g(m, 0)[0]
            c.segment((x - 0.17, g(0, j * (j + 1))[1]), (x + 0.17, g(0, j * (j + 1))[1]), color=TOTAL, width=1.8)
        text(c, g(4.5, 0)[0], g(0, j * (j + 1))[1], str(j), INK, "right", gap=5)
        if j:
            c.arrow(g(0, j * (j - 1)), g(0, j * (j + 1)), color=KINETIC, width=1.0)
    text(c, 9.8, 8.0, "turning", INK, size="normalsize")
    for x0, x1, marks in ((0.8, 5.4, (0.55,)), (7.4, 12.2, (0.2, 0.4, 0.6, 0.8))):
        c.path([(x0, 1.05), (x1, 1.05)], color=INK, width=0.7, arrow="->")
        for s in marks:
            c.segment((x0 + s * (x1 - x0), 1.05), (x0 + s * (x1 - x0), 1.85), color=KINETIC, width=2.0)
        text(c, (x0 + x1) / 2, 0.55, "lines in the spectrum", GREY)
