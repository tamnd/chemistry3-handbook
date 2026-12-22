"""F3, Chapter 12, fig:awt-problem-two-waters. A bottle of juice between two waters on the ruler of the deltas."""

from _f3_12 import DELTA, HEAVY, JUICE, MEAN, WATER, tint, tumbler
from _f3_12_end import BOTTLE

from chb.figlib import WIDE, figure

MADE_UP = 2.0
assert BOTTLE != MADE_UP


@figure("f3-12-problem-two-waters", size=(WIDE, 2.0), kind="drawing",
        alt="A ruler of delta from minus 20 to plus 20 per mill. A glass of tap water stands at minus 16.8, a glass of fresh juice at plus 16.2, and a "
            "paler glass with a question mark at plus 2.")
def two_waters(c):
    at = lambda d: 0.3 * d      # noqa: E731
    c.segment((at(-21), 0), (at(21), 0), width=0.9)
    for t in (-20, -10, 0, 10, 20):
        c.tick((at(t), 0), (0, 1))
        c.text((at(t), -0.5), f"{t:+d}".replace("-", "−") if t else "0", size="footnotesize")
    c.text((0, -1.2), "$\\delta$ of hydrogen in ‰")
    for d, fill, words, colour in ((DELTA["tap"], WATER, "tap water", "ink"), (MADE_UP, "#F8DDB2", "from the shop", HEAVY), (DELTA["juice"], JUICE, "fresh juice", "ink")):
        c.segment((at(d), 0), (at(d), 0.55), color=MEAN, width=1.0)
        tumbler(c, at(d), 0.6, 1.5, 2.0, fill)
        c.text((at(d), 3.05), words, color=colour)
    c.text((at(MADE_UP), 1.4), "?", size="large", color=HEAVY)
    assert tint
