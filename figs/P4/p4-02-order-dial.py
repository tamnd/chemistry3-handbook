"""P4, Chapter 2, fig:fad-order-dial. The still picture of interactive/order-dial: the dial stands at order 3/2."""

from _p4_02 import FORMED, FULL, frame, left, page

from chb.figlib import figure

N = 1.5


@figure("p4-02-order-dial", size=(FULL, 2.4), kind="graph",
        alt="A curve of order three halves that starts at 100 and is at 50 after one half-life and at 30 after two. In grey lie the curves of the "
            "orders 0, 1 and 3. All meet at 50 after one half-life. On the right a scale from 0 to 3 has its pointer at 1.5, and below it "
            "stands that the second half-life is 1.41 times the first.")
def dial(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 5), (0, 100), (1.05, 0.9, 7.9, 5.5))
    f.axes("t/t_{1/2}", "\\text{left}", xticks=range(0, 6), yticks=(0, 25, 50, 75, 100), over=0.25)
    for n in (0, 1, 3):
        f.curve(lambda x, n=n: 100 * left(n, x), 0, 5 if n else 2, color="#A3ABB8", width=0.8)
        x = {0: 1.62, 1: 3.0, 3: 4.2}[n]
        c.text(f(x, 100 * left(n, x)), str(n), pos={0: "below left", 1: "below left", 3: "above"}[n], gap=2, color="muted")
    f.curve(lambda x: 100 * left(N, x), 0, 5, color=FORMED, width=2.0)
    c.point(f(1, 50), color=FORMED, r=2.4)
    at = lambda n: 9.3 + 3.6 * n / 3                   # noqa: E731
    c.segment((at(0), 4.3), (at(3), 4.3), color="muted", width=1.6)
    for n in range(4):
        c.segment((at(n), 4.18), (at(n), 4.42), color="muted", width=0.8)
        c.text((at(n), 3.85), str(n), pos="center", tick=True)
    c.circle((at(N), 4.3), 0.17, n=36, color=FORMED, width=1.0, fill=FORMED)
    c.text((11.1, 5.0), "order 1.5", pos="center", color=FORMED)
    c.text((11.1, 2.75), "second half-life", pos="center")
    c.text((11.1, 2.3), "over the first: 1.41", pos="center")
    c.text((11.1, 1.45), "it never ends", pos="center", color="muted")
