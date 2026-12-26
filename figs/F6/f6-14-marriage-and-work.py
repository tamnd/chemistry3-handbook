"""F6, Chapter 14, fig:wim-marriage. The years in which a rule let married women in the service of the state go."""

from _f6_14 import FULL, GREY, SLIP, SOURCE, bold, figure, page, rect, say, tint

ROWS = (("Britain", 1894, 1946), ("Netherlands", 1904, 1957), ("Canada", 1921, 1955), ("Australia", 1922, 1966), ("Ireland", 1924, 1973), ("United States", 1932, 1937), ("Germany", 1932, None), ("New Zealand", None, 1938))


@figure("f6-14-marriage-and-work", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Bars of years. Britain 1894 to 1946, Netherlands 1904 to 1957, Canada 1921 to 1955, Australia 1922 to 1966, Ireland 1924 to 1973, United States 1932 to 1937, Germany from 1932 with the end not looked up, New Zealand until 1938 with the beginning not known to us.")
def bars(c):
    page(c, FULL, 2.0)
    at = lambda y: 2.8 + (y - 1890) * 9.6 / 90
    for y in range(1890, 1981, 10):
        c.segment((at(y), 0.6), (at(y), 4.95), color="#E5E7EB", width=0.6)
        if y % 20 == 0:
            say(c, at(y), 0.32, str(y), color=GREY)
    for k, (name, a, b) in enumerate(ROWS):
        y = 4.65 - 0.53 * k
        say(c, 0.2, y, name, pos="right")
        u, v = a or b - 9, b or a + 9
        if a and b:
            rect(c, at(a), y - 0.15, at(b), y + 0.15, None, tint(SLIP, 0.45), 0)
        else:
            c.path([(at(u), y - 0.15), (at(v), y - 0.15)], color=GREY, width=1.0, dash="dashed")
            c.path([(at(u), y + 0.15), (at(v), y + 0.15)], color=GREY, width=1.0, dash="dashed")
            e = at(a or b)
            c.segment((e, y - 0.15), (e, y + 0.15), color=SLIP, width=2.0)
        if a:
            say(c, at(a) - 0.1, y, bold(str(a)), pos="left", color=SOURCE)
        if b:
            say(c, at(b) + 0.1, y, bold(str(b)), pos="right", color=SOURCE)
        if not a:
            say(c, at(u) - 0.15, y, "beginning not known to us", pos="left", color=GREY)
        if not b:
            say(c, at(v) + 0.15, y, "end not looked up", pos="right", color=GREY)
