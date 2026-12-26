"""F6, Chapter 11, fig:irb-chairs. The years of seven women at work on rays and X-ray lines, and what ended them."""

from _f6_11 import FULL, GREY, SLIP, SOURCE, bold, figure, page, rect, say

# (name, from, to, what ended it, the side on which the year is not sure)
YEARS = (("Marie Curie", 1898, 1934, "her death", ""), ("Harriet Brooks", 1899, 1907, "marriage", ""), ("Lise Meitner", 1912, 1938, "flight from Berlin; she went on in Sweden", "a"),
         ("Ellen Gleditsch", 1907, 1946, "retired", ""), ("Stefanie Horovitz", 1914, 1918, "left chemistry after the war", "b"), ("Ida Noddack", 1925, 1968, "retired", ""), ("Marguerite Perey", 1929, 1960, "too ill", ""))


@figure("f6-11-years-at-the-instruments", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Seven bars over a line of years from 1895 to 1970: Marie Curie 1898 to 1934, Harriet Brooks 1899 to 1907, Lise Meitner from before the first war to 1938, Ellen Gleditsch 1907 to 1946, Stefanie Horovitz about 1914 to 1918, Ida Noddack 1925 to 1968, Marguerite Perey 1929 to 1960. Beside each bar stands what ended the work.")
def years(c):
    page(c, FULL, 2.95)
    x = lambda y: 3.2 + (y - 1895) * 9.9 / 76
    for y in (1900, 1910, 1920, 1930, 1940, 1950, 1960, 1970):
        c.segment((x(y), 0.8), (x(y), 7.3), color="#E5E7EB", width=0.6)
        say(c, x(y), 0.42, str(y), color=GREY)
    for k, (name, a, b, words, side) in enumerate(YEARS):
        y = 6.85 - 0.93 * k
        say(c, 3.0, y, bold(name), pos="left")
        rect(c, x(a), y - 0.24, x(b), y + 0.24, None, SOURCE, 0)
        for j in range(4) if side else ():
            a0 = x(b) + 0.09 + 0.17 * j if side == "b" else x(a) - 0.17 - 0.17 * j
            rect(c, a0, y - 0.24, a0 + 0.08, y + 0.24, None, SOURCE, 0)
        say(c, x(b) + (0.9 if side == "b" else 0.2), y, words, pos="right", color=SLIP)
