"""F1, Chapter 13, fig:num-hare-and-tortoise. The lifetimes in one mechanism of the air, from seconds to weeks (rastigejev2007)."""

from _f1_13 import FOURTH, MINUS, PLUS, ROOT

from chb.figlib import FULL, figure

# the powers of ten of the seconds; the source gives only the kind of unit: seconds, minutes, hours, weeks or more
MARKS = ((0, "1 s"), (1.778, "1 min"), (3.556, "1 h"), (4.937, "1 day"), (5.782, "1 week"), (7.499, "1 year"))
BARS = ((0.0, 1.2, PLUS, "OH radicals"), (1.778, 3.0, FOURTH, "peroxy radicals"), (3.556, 4.6, MINUS, "other pieces of propene"),
        (5.782, 7.3, ROOT, "carbon monoxide"))


@figure("f1-13-hare-and-tortoise", size=(FULL, 2.4), kind="drawing",
        alt="A scale of times with equal factors, from one second to one year. Bars show the lifetimes in one mechanism: OH radicals live for seconds, peroxy radicals for minutes, "
            "other pieces of the molecule propene for hours, and carbon monoxide for weeks or more.")
def hare_and_tortoise(c):
    def at(x):
        return 0.6 + 2.35 * x
    c.arrow((0.0, 0), (19.4, 0))
    for x, words in MARKS:
        c.path([(at(x), -0.12), (at(x), 0.12)], width=1.0)
        c.path([(at(x), 0.12), (at(x), 5.0)], color="light", width=0.6)
        c.text((at(x), -0.15), words, pos="below", gap=3)
    for i, (a, b, col, words) in enumerate(BARS):
        y = 4.4 - 1.1 * i
        c.polygon([(at(a), y - 0.24), (at(b), y - 0.24), (at(b), y + 0.24), (at(a), y + 0.24)], fill=col, color="none", width=0)
        c.text((at(b), y) if i < 2 else (at(a), y), words, pos="right" if i < 2 else "left", gap=6, color=col)
    c.view(-0.2, 19.8, -1.0, 5.2)
