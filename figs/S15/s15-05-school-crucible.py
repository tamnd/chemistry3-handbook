"""S15, Chapter 5, fig:pct-school-crucible. A small closed pot on a scale before and after, and the difference. No amounts and no steps."""

from _s15 import MARK, page
from _s15_05 import scale, words

from chb.figlib import FULL, figure, tint


def pot(c, x, y):
    """A small pot with its lid, the middle of its foot at (x, y)."""
    c.path([(x - 0.75, y + 0.95), (x - 0.45, y), (x + 0.45, y), (x + 0.75, y + 0.95)], closed=True, width=1.0, fill=tint("ink", 0.9))
    c.path([(x - 0.85, y + 0.95), (x + 0.85, y + 0.95), (x + 0.5, y + 1.2), (x - 0.5, y + 1.2)], closed=True, width=1.0, fill=tint("ink", 0.8))
    c.circle((x, y + 1.29), 0.1, width=0.9, fill=tint("ink", 0.8))


@figure("s15-05-school-crucible", size=(FULL, 1.8), kind="drawing",
        alt="A closed pot on a scale with the word before, and the same pot on a scale with the word after. Between them an arrow: the teacher does it. On the right: after minus before is the oxygen that came in.")
def f(c):
    page(c, FULL, 1.8)
    for x, word, name in ((1.9, "before", "pot and metal"), (7.0, "after", "pot and white oxide")):
        pot(c, x, scale(c, x, 0.85, word, w=3.0, name=name))
    c.arrow((3.7, 2.2), (5.3, 2.2), color=MARK, width=1.2)
    words(c, 4.5, 3.25, ["the teacher", "does it"], color=MARK)
    c.rounded_rect(9.2, 1.15, 13.1, 3.35, 0.12, color=MARK, width=1.0, fill=tint(MARK, 0.93))
    words(c, 11.15, 2.9, ["after minus before", "is the mass of the", "oxygen that came in"], step=0.6)
