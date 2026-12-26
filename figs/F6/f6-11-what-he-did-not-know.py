"""F6, Chapter 11, fig:irb-not-known. The dots of 1916 and the years in which the reasons came."""

from _f6_11 import FULL, GREY, INK, SLIP, SOURCE, TODAY, bold, box, figure, page, say, tint

STEPS = ((1902, "1902", ["cubes on a sheet,", "not printed"], SOURCE, 1.65, 1), (1916, "1916", ["the pair of", "electrons"], SOURCE, 6.0, 1), (1925, "1925", ["at most two", "in one state"], TODAY, 9.1, 0), (1927, "1927", ["the bond in hydrogen", "computed"], TODAY, 11.6, 1))


@figure("f6-11-what-he-did-not-know", size=(FULL, 2.15), aspect="auto", kind="story",
        alt="A line of years from 1900 to 1930. 1902: cubes on a sheet, not printed. 1916: the pair of electrons. 1925, in green: at most two electrons in one state. 1927, in green: the bond in hydrogen computed. Between 1916 and 1925 stands: nobody knows why two.")
def lacked(c):
    page(c, FULL, 2.15)
    x = lambda y: 0.6 + (y - 1900) * 12.2 / 30
    c.path([(0.3, 2.2), (13.3, 2.2)], color=INK, width=1.4, arrow="->")
    for y in (1900, 1910, 1920, 1930):
        c.segment((x(y), 2.1), (x(y), 2.3), color=INK, width=1.0)
        say(c, x(y), 1.85, str(y), color=GREY)
    for y, name, words, col, cx, up in STEPS:
        c.circle((x(y), 2.2), 0.1, n=24, color=col, fill=col)
        y0 = 3.1 if up else 0.05
        box(c, cx - 1.55 - (0.15 if y in (1927,) else 0), y0, cx + 1.55 + (0.15 if y in (1927,) else 0), y0 + 1.45, col, tint(col, 0.92), 1.0)
        say(c, cx, y0 + 1.15, [bold(name), *words], color=INK, lead=0.42)
        c.segment((x(y), 2.3 if up else 2.1), (cx if abs(cx - x(y)) > 1 else x(y), y0 if up else y0 + 1.45), color=col, width=0.9)
    say(c, 5.6, 1.05, ["nobody knows why", "it must be two"], color=SLIP)
