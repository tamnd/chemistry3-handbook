"""Q1, Chapter 4, fig:vib-levels-of-a-rotor. The levels J(J+1) with one short line for each of the 2J+1 states."""

from _q1_04 import GREY, INK, KINETIC, MOST, TOTAL, frame, page, text

from chb.figlib import figure

H = 3.3


@figure("q1-04-levels-of-a-rotor", size=(MOST, H), kind="graph",
        alt="Five levels at 0, 2, 6, 12 and 20. They have 1, 3, 5, 7 and 9 short lines. Arrows between them carry the steps 2, 4, 6 and 8.")
def levels(c):
    page(c, MOST, H)
    f = frame(c, (-5, 5), (0, 21.5), (1.2, 0.6, 10.0, 7.35))
    c.path([f(-5, 0), f(-5, 22.4)], color=INK, width=0.7, arrow="->")
    text(c, *f(-5, 22.4), r"$E$ in units of $\hbar^2/2I$", INK, "right", gap=4)
    for e in (0, 5, 10, 15, 20):
        c.tick(f(-5, e), (-1, 0))
        text(c, *f(-5, e), str(e), INK, "left", gap=5)
    for j in range(5):
        e = j * (j + 1)
        for m in range(-j, j + 1):
            x = f(0.86 * m, 0)[0]
            c.segment((x - 0.29, f(0, e)[1]), (x + 0.29, f(0, e)[1]), color=TOTAL, width=2.0)
        text(c, *f(4.2, e), f"$J = {j}$, {2 * j + 1}" + (" state" if j == 0 else " states"), INK, "right", gap=2)
        if j:
            x = -4.35
            c.arrow(f(x, e - 2 * j), f(x, e), color=KINETIC, width=1.0)
            text(c, *f(x, e - j), str(2 * j), KINETIC, "right", gap=3)
    for m in range(-4, 5):
        text(c, f(0.86 * m, 0)[0], f(0, 20)[1], f"−{-m}" if m < 0 else "0" if m == 0 else f"+{m}", GREY, "above", gap=3)
    text(c, f(0.86 * -4, 0)[0] - 0.45, f(0, 20)[1] + 0.02, "$M$", GREY, "above left", gap=2)
