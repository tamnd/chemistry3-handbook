"""F1, Chapter 2, fig:lgs-lin-log. A decay and a reaction of order two on ordinary and on semi-logarithmic paper."""

from _f1_02 import BLUE, GREEN, RED, lg, log_lines

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def decay(t):
    return 100 * 10 ** (-t / 10)


def square(t):
    return 100 / (1 + 0.9 * t)


@figure("f1-02-lin-log", size=(FULL, 2.75), kind="graph",
        alt="Two graphs of the same two substances against the time from 0 to 14 hours. On the left the axis goes evenly from 0 to 100 mg, and "
            "both are falling curves which meet at the start and at 10 hours. On the right the axis goes in powers of ten. One is a "
            "straight line, and the other falls steeply and then bends to the level. Two steps of 3.0 hours are marked on the straight line.")
def lin_log(c):
    assert decay(0) == square(0) == 100 and abs(decay(10) - 10) < 1e-9 and abs(square(10) - 10) < 1e-9
    f = ph.Frame(c, (0, 14), (0, 100), box=(0, 0, 8.4, 7.4))
    f.axes("t", "", r"\mathrm{h}", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 25, 50, 75, 100), over=0.3)
    c.text((0.3, 8.1), "left, in mg", pos="right", gap=0)
    g = ph.Frame(c, (0, 14), (0, 2), box=(11.4, 0, 19.8, 7.4))
    log_lines(c, g, 0, 2)
    g.axes("t", "", r"\mathrm{h}", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 1, 2), yticklabels=("1", "10", "100"), over=0.3)
    c.text((11.7, 8.1), "left, in mg", pos="right", gap=0)
    for fr, y in ((f, lambda v: v), (g, lg)):
        c.curve(fr.fn(lambda t, y=y: y(square(t)), 0, 14, n=300), color=BLUE, width=1.6)
        c.curve(fr.fn(lambda t, y=y: y(decay(t)), 0, 14, n=300), color=GREEN, width=1.9)
        c.points([fr(0, y(100)), fr(10, y(10))], color="ink", r=2.4)
    c.text(f(4.6, 41), "one", pos="right", gap=0, color=GREEN)
    c.text(f(0.4, 10), "the other", pos="right", gap=0, color=BLUE)
    half = 10 * lg(2)
    for a, m in ((0, 100), (half, 50)):
        c.path([g(a, lg(m)), g(a + half, lg(m)), g(a + half, lg(m / 2))], color=RED, width=0.9, dash="dashed")
        c.label(g(a + half, lg(m) - 0.08), r"3.0\,\mathrm{h}", pos="right", gap=4, color=RED, size="footnotesize")
    c.text(g(10.6, 0.98), "straight", pos="above right", gap=1, color=GREEN)
    c.text(g(3.4, lg(square(3.4))), "bent", pos="below left", gap=3, color=BLUE)
