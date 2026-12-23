"""A2, Chapter 4, fig:frg-one-list. Three alkanes C9H20 whose single cuts give one list."""

from _a2_04 import FULL, GREY, figure, page, put, words

THREE = (("3,3-dimethylheptane", "3-3-dimethylheptane"), ("3,4-dimethylheptane", "3-4-dimethylheptane"), ("4-ethyl-2-methylhexane", "4-ethyl-2-methylhexane"))


@figure("a2-04-problem-one-list", size=(FULL, 1.3), aspect="auto", kind="structure",
        alt="Three skeletal formulas with names: 3,3-dimethylheptane, 3,4-dimethylheptane and 4-ethyl-2-methylhexane.")
def nonanes(c):
    page(c, FULL, 1.3)
    for k, (name, file) in enumerate(THREE):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.15, 0.1, x + 2.15, 3.2, 0.12, color=GREY, width=0.8, fill="white")
        put(c, file, x, 1.95, 0.62)
        words(c, x, 0.5, name)
