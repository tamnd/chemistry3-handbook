"""P4, Chapter 3, fig:hon-too-short-to-know. Order one and order two through ten points of a short run."""

from _p4_03 import FORMED, FORWARD, FULL, frame, law, left_over, np, page, rings

from chb.figlib import figure

T = np.linspace(0, 6, 10)
C = np.array([100.3, 96.9, 92.6, 87.4, 86.1, 82.3, 78.1, 76.2, 73.0, 70.1])      # invented: k 0.06 per minute, scatter 1
ONE, TWO = law(1, T, C), law(2, T, C)
assert f"{ONE.s:.2f} {TWO.s:.2f}" == "0.70 0.77" and round(ONE.f(30)) == 17 and round(TWO.f(30)) == 32


@figure("p4-03-too-short-to-know", size=(FULL, 2.5), kind="graph",
        alt="Left, ten invented rings between 0 and 6 minutes, and two curves through them. The curves lie on top of each other there and part later: at "
            "30 minutes order one is at 17 and order two at 32. Right, the residuals of both laws, two flat rows of noise.")
def short(c):
    page(c, FULL, 2.5)
    f = frame(c, (0, 32), (0, 108), (1.0, 0.95, 7.2, 5.6))
    f.axes("t", "c", "min", "", xticks=(0, 10, 20, 30), yticks=(0, 50, 100), over=0.2)
    f.curve(TWO.f, 0, 31.5, color=FORMED)
    f.curve(ONE.f, 0, 31.5, color=FORWARD)
    rings(c, f, T, C, color="ink", r=1.5)
    for law_, colour, pos in ((ONE, FORWARD, "below left"), (TWO, FORMED, "above right")):
        f.point(30, law_.f(30), color=colour, r=2.2)
        c.label(f(30, law_.f(30)), f"{law_.f(30):.0f}", pos=pos, color=colour)
    c.text(f(17.5, 62), "order two", pos="center", color=FORMED)
    c.text(f(10.5, 33), "order one", pos="center", color=FORWARD)
    for y, law_, colour, name in ((3.75, ONE, FORWARD, "order one, left over"), (0.95, TWO, FORMED, "order two, left over")):
        g = frame(c, (0, 6.4), (-3, 3), (9.55, y, 13.0, y + 1.75))
        g.axes("", "", xticks=(0, 2, 4, 6), yticks=(-2, 0, 2), over=0.1)
        left_over(c, g, T, law_.r, color=colour, hollow=True, r=1.5)
        c.text((9.4, y + 2.05), name, pos="right", gap=0, color=colour)
