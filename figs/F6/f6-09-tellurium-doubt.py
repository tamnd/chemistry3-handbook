"""F6, Chapter 9, fig:crd-tellurium. The weight of tellurium in 1869, in the book of 1897 and today, with the range that Mendeleev expected."""

from _f6_09 import FULL, GREY, TODAY, SOURCE, dot, figure, page, say

X0, X1 = 1.5, 12.9
Y = lambda v: 1.1 + 0.68 * (v - 122.5)
POINTS = ((3.2, "1869", 128.0, "source", "128, on the sheet"), (7.0, "1897", 125.0, "source", "125, from Brauner"), (10.9, "today", 127.6, "today", "127.6"))


@figure("f6-09-tellurium-doubt", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A scale of weights from 123 to 128 with three dates. In 1869 tellurium has 128. A grey band from 123 to 126 is the range that Mendeleev expected. In his book of 1897 stands 125, from Brauner, inside the band. "
            "Today it is 127.6, above the band and above the line of iodine at 126.9.")
def tellurium(c):
    page(c, FULL, 2.2)
    c.polygon([(X0, Y(123)), (X1, Y(123)), (X1, Y(126)), (X0, Y(126))], color=None, fill="#E5E7EB")
    say(c, X0 + 0.15, Y(123) + 0.25, "where Mendeleev expected it: 123 to 126", pos="right", color=GREY)
    c.segment((X0, 0.85), (X0, 5.45), color=GREY, width=1.1)
    c.segment((X0, 0.85), (X1, 0.85), color=GREY, width=1.1)
    for v in range(123, 129):
        c.segment((X0 - 0.08, Y(v)), (X0, Y(v)), color=GREY, width=1.0)
        say(c, X0 - 0.15, Y(v), str(v), pos="left", color=GREY)
    c.segment((X0, Y(126.9)), (X1, Y(126.9)), color=GREY, width=1.0, dash="dashed")
    say(c, 6.6, Y(126.9) + 0.22, "iodine, 126.9 today", color=GREY)
    for x, when, v, kind, words in POINTS:
        say(c, x, 0.5, when, color=TODAY if kind == "today" else "ink")
        dot(c, x, Y(v), kind, r=0.11)
        say(c, x + 0.2, Y(v) + 0.02, words, pos="right", color=TODAY if kind == "today" else SOURCE)
