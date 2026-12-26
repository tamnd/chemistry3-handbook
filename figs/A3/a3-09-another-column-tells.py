"""A3, Chapter 9, fig:clm-another. One hill on the first column, two on the second one."""

from _a3_09 import FIRST, GREY, SECOND, UNDER, hills, lines, model, np, page, plot, tint, total, words
from chb.figlib import FULL, figure

H = 2.8


@figure("a3-09-another-column-tells", size=(FULL, H), kind="graph",
        alt="Two traces. On the first column one hill stands at 5.0 minutes. On the second column, with another filling, two hills stand at 3.6 and "
            "6.1 minutes, and the second one is half as large.")
def draw(c):
    page(c, FULL, H)
    runs = (("first column", [(5.0, 0.1, 1, 0, FIRST), (5.16, 0.1, 0.5, 0, SECOND)]),
            ("second column", [(3.6, 0.09, 1.1, 0, FIRST), (6.1, 0.13, 0.385, 0, SECOND)]))
    for k, (name, peaks) in enumerate(runs):
        y = 4.3 - 2.95 * k
        f = plot(c, (3.0, y, 10.6, y + 2.1), (0, 8), (0, 1.35), range(0, 9), x="minutes" if k else "")
        hills(c, f, (0, 8), [(1.2, 0.05, 0.25, 0, GREY), *peaks], fill=bool(k), width=1.4)
        if not k:
            c.polygon(f.pts(np.linspace(4.5, 5.7, 90), total(np.linspace(4.5, 5.7, 90), peaks)), fill=tint(GREY, 0.6), color=None, layer=UNDER)
        words(c, 0.3, y + 1.0, name, pos="right")
    lines(c, 10.9, 5.6, ["one hill:", "one or two?"], "mutedtext", "right")
    lines(c, 10.9, 2.7, ["two hills:", "two substances"], "mutedtext", "right")
    model(c, 13.0, 6.75)
