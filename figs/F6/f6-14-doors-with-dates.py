"""F6, Chapter 14, fig:wim-when. The years in which doors opened to women in six countries, each with its source in the text."""

from _f6_14 import FULL, GREY, SOFT, SOURCE, bold, dot, figure, page, say

ROWS = (("Switzerland", ((1867, "Zurich, a doctorate", 0),)), ("France", ((1868, "Paris, a licence", 0),)), ("Britain", ((1878, "London", 1), (1920, "a society", 1), (1948, "Cambridge", 1))),
        ("Norway", ((1882, "Oslo", 0),)), ("Germany", ((1900, "", 1), (1903, "", 1), (1904, "", 1), (1906, "", 1), (1908, "one state after the other", 1))), ("Japan", ((1913, "Sendai, three students", 0),)))


@figure("f6-14-doors-with-dates", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Six rows of years from 1860 to 1950. Rings, a door opened for single women: Zurich 1867, Paris 1868, Oslo 1882, Sendai 1913. Full dots, a door opened by a rule: London 1878, Chemical Society 1920, Cambridge 1948, and five German states from 1900 to 1908.")
def dates(c):
    page(c, FULL, 1.95)
    at = lambda y: 2.4 + (y - 1860) * 8.6 / 90
    for y in range(1860, 1951, 10):
        c.segment((at(y), 0.95), (at(y), 4.75), color="#E5E7EB", width=0.6)
        if y % 20 == 0:
            say(c, at(y), 0.7, str(y), color=GREY)
    for k, (name, marks) in enumerate(ROWS):
        y = 4.45 - 0.62 * k
        c.segment((at(1860), y), (at(1950), y), color=SOFT, width=0.8)
        say(c, 0.2, y, name, pos="right")
        for year, words, rule in marks:
            if rule:
                dot(c, at(year), y, r=0.11)
            else:
                c.circle((at(year), y), 0.11, color=SOURCE, fill="white", width=1.7)
            if words:
                c.text((at(year) + 0.2, y + 0.02), rf"{bold(str(year))} {words}", pos="right", gap=0, size="footnotesize", halo=True)
    c.circle((2.5, 0.22), 0.11, color=SOURCE, fill="white", width=1.7)
    say(c, 2.75, 0.22, "opened for single women", pos="right", color=GREY)
    dot(c, 7.6, 0.22, r=0.11)
    say(c, 7.85, 0.22, "opened by a rule", pos="right", color=GREY)
