"""F6, Chapter 11, fig:irb-hands-and-lives. What was printed about the harm of rays, and what happened to people of the chapter."""

from _f6_11 import FULL, GREY, INK, SOURCE, bold, figure, page, person, say

ABOVE = ((1879, 5.75, "1879", "miners' disease described"), (1903, 4.25, "1903", "a burn"), (1928, 5.0, "1928", "dial painters in court"), (1932, 5.0, "1932", "paid as a disease of the work"), (1941, 4.25, "1941", "a limit for radium in the body"))
BELOW = ((1933, "Brooks", "1933, aged 56", -1.15), (1934, "Marie Curie", "1934, aged 66", 1.25), (1975, "Perey", "1975, aged 65", 0))


@figure("f6-11-hands-and-lives", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="A line of years from 1870 to 1980. Above it: 1879, the disease of the miners is described; 1903, a burn in the thesis; 1928, the painters of dials go to court; 1932, paid as a disease of the work; 1941, a limit for radium in the body. "
            "Below it in grey the years in which Harriet Brooks, Marie Curie and Marguerite Perey died: 1933, 1934 and 1975.")
def lives(c):
    page(c, FULL, 2.45)
    x = lambda y: 0.4 + (y - 1870) * 12.7 / 110
    c.segment((x(1870), 2.7), (x(1980), 2.7), color=INK, width=1.5)
    for y in range(1880, 1981, 20):
        c.segment((x(y), 2.6), (x(y), 2.8), color=INK, width=1.0)
        say(c, x(y) + (0 if y != 1940 else 0.35), 2.32, str(y), color=GREY)
    for y, h, year, words in ABOVE:
        c.segment((x(y), 2.7), (x(y), h - 0.05), color=SOURCE, width=0.9)
        c.circle((x(y), 2.7), 0.09, n=30, color=SOURCE, fill=SOURCE)
        left = y == 1928
        say(c, x(y) + (-0.1 if left else 0.1), h, bold(year) + " " + words, pos="left" if left else "right")
    for y, name, words, shift in BELOW:
        c.segment((x(y), 2.7), (x(y) + shift, 1.95), color=GREY, width=0.9)
        person(c, x(y) + shift, 1.05, GREY, 0.8)
        say(c, x(y) + shift, 0.72, [name, words], color=GREY)
    say(c, 0.3, 1.4, "died", pos="right", color=GREY)
