"""P4, Chapter 11, fig:hel-error-one-hill-sinks. The wrong picture of one hill that sinks, and the two ways. Invented heights."""

from _p4_11 import BACK, FULL, NEW, OLD, hills, page

from chb.figlib import figure


@figure("p4-11-error-one-hill-sinks", size=(FULL, 2.4), kind="energy-profile",
        alt="Left, crossed out: a dashed hill, an arrow down, and the same hill lower. Right: a high grey hill stays, and a green line with three low "
            "hills goes from the same start to the same end.")
def two(c):
    page(c, FULL, 2.4)
    y = lambda e: 1.7 + 0.036 * e
    for x, words in ((0.3, "wrong: the hill sinks"), (7.0, "two ways, side by side")):
        c.path([(x, 0.6), (x + 6.1, 0.6)], arrow="->", width=0.9)
        c.path([(x, 0.6), (x, 5.2)], arrow="->", width=0.9)
        c.text((x + 3.1, 5.7), words, pos="center")
        for x0, x1, e in ((x + 0.3, x + 0.9, 0), (x + 5.1, x + 5.8, -25)):
            c.path([(x0, y(e)), (x1, y(e))], width=2.0)
        c.label((x + 0.55, y(0) - 0.05), "\\mathrm{A}", pos="below", gap=2)
        c.label((x + 5.5, y(-25) + 0.05), "\\mathrm{B}", pos="above", gap=2)
    draw = lambda x, levels, xs, **kw: c.path(
        [(x + p, y(e)) for p, e in zip(*hills(levels, xs), strict=True)], **kw)
    draw(0.3, (0, 88, -25), (0.9, 3.0, 5.1), color=OLD, width=1.4, dash="dashed")
    draw(0.3, (0, 45, -25), (0.9, 3.0, 5.1), color="ink", width=2.0)
    c.path([(3.3, y(84)), (3.3, y(49))], arrow="->", width=1.4, color=BACK)
    for a, b in (((5.55, 4.2), (6.15, 4.8)), ((5.55, 4.8), (6.15, 4.2))):
        c.segment(a, b, color=BACK, width=2.6)
    draw(7.0, (0, 88, -25), (0.9, 3.0, 5.1), color=OLD, width=1.8)
    draw(7.0, (0, 38, 12, 36, 5, 32, -25), (0.9, 1.75, 2.35, 3.0, 3.6, 4.2, 5.1), color=NEW, width=2.1)
