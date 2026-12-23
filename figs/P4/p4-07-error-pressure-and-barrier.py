"""P4, Chapter 7, fig:hit-error-pressure. One gas at 1 and at 10 bar: more meetings, and the same curve of the energies."""

from _p4_07 import FULL, INK, ONE, READY, area, ball, bar, crowd, frame, label, math, np, page, share

from chb.figlib import figure

H = 2.45


@figure("p4-07-error-pressure-and-barrier", size=(FULL, H), kind="drawing",
        alt="Two boxes with the same gas at one temperature: a box with five molecules at 1 bar and a box with fifty at 10 bar. Beside each box is the "
            "curve of the energy along the line, and the two curves with their filled tails are the same.")
def error_pressure_and_barrier(c):
    page(c, FULL, H)
    for x0, n, head in ((0.4, 5, "1 bar"), (7.0, 50, "10 bar")):
        c.rounded_rect(x0, 1.3, x0 + 2.75, 4.75, 0.05, color=INK, width=1.0)
        for u, v in crowd(n, (x0 + 0.05, 1.35, x0 + 2.7, 4.7), 0.08, 2, 0.08):
            ball(c, u, v, 0.08, ONE, 0.3, 0.5)
        label(c, x0 + 1.37, 5.2, head, INK, "center", size="")
        f = frame(c, (0, 5), (0, 1), (x0 + 3.3, 1.55, x0 + 5.8, 4.3))
        area(c, f, [(2.2, 0), *[(y, math.exp(-y)) for y in np.linspace(2.2, 5, 40)], (5, 0)], READY, 0.45)
        c.arrow(f(0, 0), (x0 + 6.05, 1.55), width=0.8)
        c.arrow(f(0, 0), (x0 + 3.3, 4.6), width=0.8)
        f.curve(lambda y: math.exp(-y), 0, 5, color=INK, width=1.6)
        label(c, x0 + 4.6, 5.2, "share", "muted", "center")
        label(c, x0 + 4.6, 1.15, "energy", "muted", "center")
    label(c, 6.7, 0.35, "a hundred times as many meetings in each litre, and the same share of good ones", INK, "center")
