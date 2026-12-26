"""P6, Chapter 6, fig:oph-hundred. A hundred molecules in the warm and in the cold."""

from _p6_06 import EVEN, FULL, ODD, h2, page, random, rect, share, words

from chb.figlib import figure


@figure("p6-06-quarter-and-three-quarters", size=(FULL, 3.1), kind="drawing",
        alt="Two boxes with a hundred molecules each. At 298 kelvin 25 are open, para, and 75 are filled, ortho. At 20 kelvin after a "
            "long rest all hundred are open.")
def f(c):
    page(c, FULL, 3.1)
    rnd = random.Random(12)
    for x0, t, name in ((0.3, 298.15, "298 K"), (7.0, 20.39, "20 K, after a long rest")):
        n = round(100 * share(t))
        kinds = [False] * n + [True] * (100 - n)
        rnd.shuffle(kinds)
        rect(c, x0, 1.0, x0 + 6.1, 7.0, width=1.1)
        for i, ortho in enumerate(kinds):
            h2(c, x0 + 0.42 + 0.585 * (i % 10), 1.4 + 0.58 * (i // 10), ortho, turn=rnd.uniform(0, 180), r=0.125, arrows=False)
        words(c, x0 + 3.05, 7.4, name)
        words(c, x0 + 1.6, 0.45, f"{n} para", color=EVEN)
        words(c, x0 + 4.5, 0.45, f"{100 - n} ortho", color=ODD)
