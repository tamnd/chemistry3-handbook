"""E1, Chapter 12, fig:pil-problem-cut-axis. An invented advertisement whose axis begins at 26."""

from _e1 import page
from _e1_12 import block, tint, words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

OLD, NEW, START = 30, 28, 26
assert (OLD - START) / (NEW - START) == 2 and round(100 * (OLD - NEW) / OLD) == 7


@figure("e1-12-problem-cut-axis", size=(WIDE, 2.5), kind="graph",
        alt="An advertisement with the words: works twice as fast. Two bars of minutes on an axis that begins at 26 and ends at 31. The bar of the old tablet reaches 30 and the bar of the new one 28, "
            "so the first looks twice as long.")
def cut(c):
    page(c, WIDE, 2.5)
    w = WIDE * 2.54
    c.rounded_rect(0.1, 0.1, w - 0.1, 6.25, 0.15, color="muted", width=0.8)
    words(c, w / 2, 5.75, "Works twice as fast!", color="#B91C1C", size="large")
    f = ph.Frame(c, (0, 10), (START, 31), box=(1.4, 1.0, w - 0.9, 4.75))
    f.axes("", "", "", "", xticks=(), yticks=range(START, 32), over=(0.1, 0.2))
    for x, v, t, col in ((2.8, OLD, "the old tablet", "#6B7280"), (7.2, NEW, "the new tablet", "#B91C1C")):
        a, b = f(x - 1.2, START), f(x + 1.2, v)
        block(c, a[0], a[1], b[0], b[1], color=col, width=0.9, fill=tint(col, 0.5))
        words(c, f(x, 0)[0], 0.6, t)
    words(c, 0.35, 5.15, "minutes", pos="right")
