"""F1, Chapter 2, fig:lgs-low-points. The same error of 1 mg around a decay, on ordinary and on semi-logarithmic paper."""

from _f1_02 import GREEN, RED, lg, log_lines

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def decay(t):
    return 100 * 10 ** (-t / 10)


@figure("f1-02-low-points", size=(FULL, 2.6), kind="graph",
        alt="A decay from 100 to 2 mg in 17 hours, with a band of 1 mg above and below it. On the left, on even axes, the band is as thin as "
            "the line everywhere. On the right, on semi-logarithmic paper, the band is invisible at the start and opens like a trumpet at the "
            "end, where it goes from 1 to 3 mg.")
def low_points(c):
    assert round(decay(17), 1) == 2.0
    f = ph.Frame(c, (0, 17), (0, 100), box=(0, 0, 8.4, 7.0))
    g = ph.Frame(c, (0, 17), (0, 2), box=(11.4, 0, 19.8, 7.0))
    for fr, y in ((f, lambda v: v), (g, lg)):
        up = fr.fn(lambda t, y=y: y(decay(t) + 1) if t > 0 else y(100), 0, 17, n=120)
        down = fr.fn(lambda t, y=y: y(max(decay(t) - 1, 1)), 0, 17, n=120)
        c.polygon([*up, *reversed(list(down))], fill=tint(RED, 0.65), color="none", width=0, layer=0)
        c.curve(fr.fn(lambda t, y=y: y(decay(t)), 0, 17, n=200), color=GREEN, width=0.9)
    f.axes("t", "", r"\mathrm{h}", "", xticks=(0, 5, 10, 15), yticks=(0, 25, 50, 75, 100), over=0.3)
    log_lines(c, g, 0, 2)
    g.axes("t", "", r"\mathrm{h}", "", xticks=(0, 5, 10, 15), yticks=(0, 1, 2), yticklabels=("1", "10", "100"), over=0.3)
    for x in (0.3, 11.7):
        c.text((x, 7.7), "left, in mg", pos="right", gap=0)
    c.text(f(5.4, 40), "1 mg up or down", pos="right", gap=0, color=RED)
    c.text(g(17, lg(3)), "3 mg", pos="right", gap=4, color=RED)
    c.text(g(15.4, lg(1.35)), "down to 1 mg", pos="left", gap=0, color=RED)
