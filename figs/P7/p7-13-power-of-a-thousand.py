"""P7, Chapter 13, fig:pwr-power-of-a-thousand. What is left after n cycles when the same share returns each time."""

from _p7_13 import graph, page, say

from chb.figlib import FULL, figure

LINES = ((0.99, "#C2410C", "0.99"), (0.999, "#1D4ED8", "0.999"), (0.9999, "#0F766E", "0.9999"))
assert [round(r**1000, 2) for r, _, _ in LINES] == [0, 0.37, 0.90]


@figure("p7-13-power-of-a-thousand", size=(FULL, 2.8), kind="graph",
        alt="What is left, from 0 to 100 percent, against cycles from 0 to 1000. For 0.99 the line falls to 37 percent after 100 cycles and to nearly nothing after 400. For 0.999 it falls to 90 after 100 and to 37 after 1000. For 0.9999 it stays at 90 or more. "
            "A dashed level line lies at 80 percent.")
def thousand(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 1000), (0, 100), (1.4, 1.25, 11.0, 6.2), range(0, 1001, 200), range(0, 101, 20), "cycles", r"what is left, \%", xl=["0", "200", "400", "600", "800", "1000"])
    c.segment(f(0, 80), f(1000, 80), dash="dashed", width=1.0)
    say(c, (11.15, f(0, 80)[1]), "promise", gap=0)
    for r, colour, words in LINES:
        c.curve([f(n, 100 * r**n) for n in range(0, 1001, 4)], color=colour, width=1.8)
        at = (11.15, f(0, 100 * r**1000)[1] + (0.05 if r > 0.9995 else 0)) if r > 0.995 else f(165, 100 * r**165)
        say(c, at, words, gap=0 if r > 0.995 else 5, color=colour)
