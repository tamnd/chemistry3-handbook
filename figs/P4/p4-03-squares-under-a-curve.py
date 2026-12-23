"""P4, Chapter 3, fig:hon-squares-under-a-curve. The squares of the gaps for a bad guess and for the best curve."""

from _p4_03 import BACK, C26, FORWARD, FULL, NOTE2, T26, dots, frame, left, page, tint

from chb.figlib import FILL, figure

BAD = (331.0, 0.060)
Q_BAD = float(((C26 - left(T26, *BAD)) ** 2).sum())
assert round(NOTE2.Q, 1) == 2.8


@figure("p4-03-squares-under-a-curve", size=(FULL, 2.45), kind="graph",
        alt="Two plots of what is left against the time with the 16 dots of run 26. Left, a curve that falls too slowly; from each dot a square "
            "reaches up to the curve, and the squares are large in the middle. Right, the best curve goes through all dots and no square can be "
            "seen.")
def squares(c):
    page(c, FULL, 2.45)
    for x0, b, colour, q in ((1.1, BAD, BACK, f"{Q_BAD:.0f}"), (7.9, tuple(NOTE2.b), FORWARD, "2.8")):
        f = frame(c, (0, 40), (0, 350), (x0, 0.95, x0 + 4.7, 5.45))
        f.axes("t", "c", "min", "mmHg", xticks=(0, 10, 20, 30, 40), yticks=(0, 100, 200, 300), over=0.2)
        for t, y in zip(T26, C26, strict=True):
            p, q0 = f(t, y), f(t, float(left(t, *b)))
            s = abs(q0[1] - p[1])
            if s > 0.03:
                lo = min(p[1], q0[1])
                c.path([(p[0], lo), (p[0] + s, lo), (p[0] + s, lo + s), (p[0], lo + s)], closed=True, color=colour, width=0.6,
                       fill=tint(colour, 0.8), layer=FILL)
        f.curve(lambda t, b=b: float(left(t, *b)), 0, 39, color=colour)
        dots(c, f, T26, C26)
        c.label((x0 + 3.2, 4.75), f"k = {b[1]:.3f}" if b[1] == 0.06 else "k = 0.0914", pos="center", color=colour)
        c.label((x0 + 3.2, 4.15), f"Q = {q}\\ \\mathrm{{mmHg}}^2", pos="center", color=colour)
