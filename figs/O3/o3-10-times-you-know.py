"""O3, Chapter 10, fig:may-times. Half-lives that everybody knows on the scale of lg k."""

from _o3_10 import GREY, IN, OUT, YEAR, half_life, math, page, ruler, words

from chb.figlib import FULL, figure

H = 2.2
AGE = 4.54e9 * YEAR
MARKS = (("the age of the Earth", AGE, 2), ("10,000 years", 1e4 * YEAR, 0), ("a century", 100 * YEAR, 1), ("a year", YEAR, 0), ("a day", 86400, 1), ("an hour", 3600, 2),
         ("a minute", 60, 0), ("a second", 1, 1), ("a thousandth", 1e-3, 0), ("a millionth", 1e-6, 1), ("a billionth", 1e-9, 0))


@figure("o3-10-times-you-know", size=(FULL, H), kind="graph",
        alt="A line of lg k from -18 to 11 with half-lives over it: the age of the Earth at -17.3, a century at -9.7, a year at -7.7, a day at -5.1, an hour at -3.7, a minute at "
            "-1.9, a second at -0.2, a millionth of a second at 5.8. At 9.9 stands the speed limit of a liquid.")
def times(c):
    page(c, FULL, H)
    at = ruler(c, 0.5, 12.9, 1.3, -18, 11, range(-18, 11, 3), r"$\lg k$, with 1 mol/L of the partner")
    for t, s, row in MARKS:
        x, y = at(math.log10(half_life(s))), 2.1 + 0.85 * row
        c.segment((x, 1.3), (x, y - 0.25), color=IN, width=0.8)
        c.circle((x, 1.3), 0.07, fill=IN, color=IN, width=0.4)
        words(c, max(x, 1.9) - {"a billionth": 0.4, "10,000 years": 0.2}.get(t, 0), y, t)
    x = at(9.87)
    c.segment((x, 1.3), (x, 4.5), color=OUT, width=1.6)
    words(c, x + 0.4, 4.85, "speed limit", OUT, "left")
    words(c, 6.7, 5.1, r"slower $\longleftarrow$ $\longrightarrow$ quicker", GREY)
