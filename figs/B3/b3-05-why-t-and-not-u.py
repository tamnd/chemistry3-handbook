"""B3, Chapter 5, fig:dmg-why-t. Invented letters. In both pictures the same C has become U; in the right one U is written for T."""

from _b3 import GREY, page
from _b3_01 import panel
from _b3_05 import HOT, PAIR, comb, words
from _b3_strand import partner
from chb.figlib import FULL, figure


@figure("b3-05-why-t-and-not-u", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two strands side by side. On the left the strand reads G, A, T, U, A, T, C and one U stands out in a red frame. On the right the same strand is written with U for T, so it has three U, and a question mark stands at each of them.")
def why_t_and_not_u(c):
    page(c, FULL, 2.7)
    for x0, x1, name in ((0.1, 6.65, "DNA with T"), (6.85, 13.4, "an invented DNA with U for T")):
        panel(c, x0, 0.15, x1, 6.7, GREY, 0.97)
        words(c, (x0 + x1) / 2, 6.25, name)
    top, now = "GATCATG", "GATUATG"
    low = partner(top)
    for x, swap, red in ((1.25, False, (3,)), (8.0, True, ())):
        a, b = (now.replace("T", "U"), low.replace("T", "U")) if swap else (now, low)
        xs = comb(c, x, 2.6 + PAIR, a, up=False, pitch=0.7, width=0.52, red=red)
        comb(c, x, 2.6, b, up=True, five="right", pitch=0.7, width=0.52)
        for row, y in ((a, 2.6 + PAIR + 0.45), (b, 2.6 - 0.45)):
            for k, n in enumerate(row):
                if n == "U":
                    words(c, xs[k], y, "?" if swap else "!", colour=HOT)
    words(c, 3.37, 1.35, "one U, and it is wrong")
    words(c, 10.12, 1.35, "five U: which one is wrong?")
    words(c, 3.37, 0.8, "one enzyme finds it")
    words(c, 10.12, 0.8, "nobody can tell")
