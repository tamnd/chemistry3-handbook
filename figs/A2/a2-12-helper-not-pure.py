"""A2, Chapter 12, fig:hnd-not-pure. The excess that one reads against the true excess, for three helpers, and the last corner enlarged."""

from _a2_12 import FULL, GREY, ONE, OTHER, figure, page, tint, words

HELPERS = ((1.00, "ink", "solid"), (0.98, ONE, "solid"), (0.50, OTHER, "dashed"))


def frame(c, box, low, ticks):
    x0, x1, y0, y1 = box
    at = lambda v, a, b: a + (v - low) / (1 - low) * (b - a)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.7)
    for t in ticks:
        c.tick((at(t, x0, x1), y0), (0, 1), length=5)
        c.label((at(t, x0, x1), y0), f"{100 * t:.0f}", pos="below", gap=3.4, tick=True)
        c.tick((x0, at(t, y0, y1)), (1, 0), length=5)
        c.label((x0, at(t, y0, y1)), f"{100 * t:.0f}", pos="left", gap=3.4, tick=True)
    return lambda v: at(v, x0, x1), lambda v: at(v, y0, y1)


@figure("a2-12-helper-not-pure", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Two graphs of the reading against the true excess, both in percent. The left one goes from 0 to 100 and has three straight lines from zero, for helpers of 100, 98 and "
            "50 percent excess. The right one enlarges the corner from 80 to 100: the line of the 98 percent helper ends at 98, and a mark shows 90 read as 88.2.")
def not_pure(c):
    page(c, FULL, 2.85)
    x, y = frame(c, (1.0, 6.0, 1.45, 6.45), 0.0, (0, 0.2, 0.4, 0.6, 0.8, 1.0))
    for h, ink, dash in HELPERS:
        c.segment((x(0), y(0)), (x(1), y(h)), color=ink, width=1.5, dash=dash)
    c.path([(x(0.8), y(0.76)), (x(1), y(0.76)), (x(1), y(1)), (x(0.8), y(1))], closed=True, color=GREY, width=0.8, fill=tint(GREY, 0.9), layer=0)
    words(c, x(0.42), y(0.60), r"100 and 98 \%", pos="left")
    words(c, x(0.66), y(0.17), r"helper 50 \%", OTHER)
    x, y = frame(c, (7.9, 12.9, 1.45, 6.45), 0.8, (0.8, 0.85, 0.9, 0.95, 1.0))
    for h, ink, dash in HELPERS[:2]:
        start = max(0.8, 0.8 / h)
        c.segment((x(start), y(start * h)), (x(1), y(h)), color=ink, width=1.5, dash=dash)
    assert abs(0.90 * 0.98 - 0.882) < 1e-12
    c.path([(x(0.9), y(0.8)), (x(0.9), y(0.882)), (x(0.8), y(0.882))], color=ONE, width=0.9, dash="dotted")
    c.circle((x(0.9), y(0.882)), 0.1, color=ONE, fill=ONE)
    words(c, x(0.80) + 0.2, y(0.882) + 0.28, "read 88.2", ONE, pos="right")
    words(c, x(0.935), y(0.965), r"helper 100 \%", pos="left")
    words(c, x(0.976), y(0.925), r"98 \%", ONE)
    for m in (3.5, 10.4):
        words(c, m, 0.4, r"true excess in \%")
    words(c, 0.2, 6.85, r"excess that one reads in \%", pos="right")
    words(c, 7.9, 6.85, "the grey corner, larger", "mutedtext", pos="right")
