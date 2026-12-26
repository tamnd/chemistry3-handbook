"""A3, Chapter 9, fig:clm-speeds. One pair of peaks at three speeds."""

from _a3_09 import FIRST, RIGHT, SECOND, WRONG, cross, hills, hook, model, page, plot, words
from chb.figlib import FULL, figure

H = 3.4


@figure("a3-09-slow-right-fast", size=(FULL, H), kind="graph",
        alt="Three traces of the same pair, with the times as parts of the time of the first peak. Too slow: two wide peaks that lie over each "
            "other. About right: two narrow peaks with a clean valley. Too fast: two wide peaks that lie over each other again.")
def draw(c):
    page(c, FULL, H)
    for k, (name, note, s) in enumerate((("too slow", "wandering", 0.055), ("about right", "", 0.022), ("too fast", "slow to let go", 0.062))):
        y = 5.95 - 2.3 * k
        last = k == 2
        marks, name_x = ((0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4), "time divided by the time of the first peak") if last else ((), "")
        f = plot(c, (3.3, y, 12.9, y + 1.9), (0.75, 1.45), (0, 1.15), marks, x=name_x)
        h = min(1.0, 0.022 / s * 1.25)
        hills(c, f, (0.75, 1.45), [(1.0, s, h, 0, FIRST), (1.13, s * 1.1, h / 1.1, 0, SECOND)])
        words(c, 0.2, y + 1.1, name, RIGHT if k == 1 else WRONG, "right")
        if note:
            words(c, 0.2, y + 0.62, note, "mutedtext", "right")
        (hook if k == 1 else cross)(c, 2.75, y + 1.1)
    model(c, 12.9, 8.35)
