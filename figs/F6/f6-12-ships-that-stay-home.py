"""F6, Chapter 12, fig:brd-ships. Three years of exports, and a line of time with the war."""

from _f6_12 import ARMY, FULL, GREY, INK, OUT, SOURCE, figure, page, rect, say, tint

YEARS = (1913, 1914, 1915)
WAR = 1914 + 7 / 12                                     # the war took the last five months of 1914
assert round(1 - OUT[1914] / OUT[1913], 2) == 0.33 and round(1 - OUT[1915] / OUT[1913], 2) == 0.26


@figure("f6-12-ships-that-stay-home", size=(0.95 * FULL, 2.7), aspect="auto", kind="graph",
        alt="Three bars: 2.74 million tons in 1913, 1.85 in 1914 and 2.03 in 1915. Under them runs a line of time for the same three years. A dark red bar with the words the war begins in August 1914 and goes on to the right edge. It covers the last five of the twelve months of 1914.")
def ships(c):
    page(c, 0.95 * FULL, 2.7)
    x0, wide, y0, k = 1.4, 3.6, 2.0, 1.45
    x = lambda t: x0 + (t - 1913) * wide
    for v in (0, 1, 2, 3):
        c.segment((x(1913), y0 + k * v), (x(1916), y0 + k * v), color="#E5E7EB" if v else GREY, width=0.7 if v else 1.1)
        say(c, x0 - 0.15, y0 + k * v, str(v), pos="left", color=GREY)
    say(c, 0.05, 6.72, "million tons", pos="right", color=GREY)
    for y in YEARS:
        rect(c, x(y) + 0.75, y0, x(y + 1) - 0.75, y0 + k * OUT[y], SOURCE, tint(SOURCE, 0.45), 1.2)
        say(c, x(y + 0.5), y0 + k * OUT[y] + 0.27, f"{OUT[y]:.2f}", color=SOURCE, size="small")
    c.path([(x(1913), 1.1), (x(1916) + 0.3, 1.1)], color=GREY, width=1.1, arrow="->")
    for m in range(37):
        c.segment((x(1913 + m / 12), 1.1 - (0.16 if m % 12 == 0 else 0.07)), (x(1913 + m / 12), 1.1), color=GREY, width=1.0)
    for y in YEARS:
        say(c, x(y + (0.3 if y == 1914 else 0.5)), 0.72, str(y), color=GREY, size="small")
    rect(c, x(WAR), 1.18, x(1916), 1.6, ARMY, tint(ARMY, 0.75), 1.0)
    say(c, (x(WAR) + x(1916)) / 2, 1.39, "the war", color=ARMY, size="small")
    say(c, x(WAR), 0.28, "August 1914", color=ARMY)
    c.segment((x(WAR), 0.5), (x(WAR), 1.18), color=ARMY, width=1.1)
    say(c, x(1913) + 0.75, 0.28, "one mark, one month", color=INK)
