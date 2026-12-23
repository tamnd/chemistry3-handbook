"""P4, Chapter 10, fig:whl-trace. Product against time, free and with a trace of an inhibitor. Computed for an invented chain."""

from _p4_10 import BACK, FORWARD, FULL, frame, lines, math, page

from chb.figlib import figure

START, IN0, KEND, FREE = 1.0e-9, 3.6e-6, 1.0e7, 2.0e-7  # mol/(L s), mol/L, L/(mol s), mol/(L s)
FULLN = math.sqrt(START / KEND)
WAIT = IN0 / (2 * START)
assert round(WAIT) == 1800


def held(end=3600.0, h=0.5):
    """The product (mol/L) and the part of the free speed, with the carriers at their steady level at each moment."""
    left, made, out = IN0, 0.0, []
    for i in range(round(end / h) + 1):
        b = KEND * left
        n = (-b + math.sqrt(b * b + 16 * KEND * START)) / (4 * KEND)
        out.append((i * h, made, n / FULLN))
        left = max(0.0, left - h * KEND * n * left)
        made += h * FREE * n / FULLN
    return out


RUN = held()
assert round(100 * RUN[0][2], 1) == 0.6 and RUN[-1][2] > 0.99


@figure("p4-10-trace-stops-it", size=(FULL, 2.8), kind="graph",
        alt="Product in micromol per litre against the time from 0 to 60 minutes. Without a brake a straight line from zero to 720. With a trace of "
            "the inhibitor almost nothing for 30 minutes, then a bend, and then a line that is as steep as the first and ends near 370.")
def trace(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 60), (0, 800), (1.15, 0.95, 10.2, 6.1))
    f.axes("t", "\\text{product}", "min", "\\text{µmol/L}", xticks=range(0, 61, 10), yticks=range(0, 801, 200), over=0.25)
    f.curve(lambda t: FREE * 60 * t * 1e6, 0, 60, color=FORWARD, dash="dashed")
    some = RUN[::40]
    f.curve(([t / 60 for t, *_ in some], [m * 1e6 for _, m, _ in some]), color=BACK)
    c.text(f(60, 720), "without a brake", pos="right", gap=5, color=FORWARD)
    c.text(f(60, RUN[-1][1] * 1e6), "with a trace", pos="right", gap=5, color=BACK)
    y = f(0, 70)[1]
    c.path([(f(0, 0)[0] + 0.05, y), (f(30, 0)[0] - 0.05, y)], width=0.8, arrow="<->")
    c.text((f(15, 0)[0], y), "the wait", pos="above", gap=3)
    lines(c, f(60, 0)[0] + 0.18, 2.35, "computed,", "invented", pos="right", color="muted")
