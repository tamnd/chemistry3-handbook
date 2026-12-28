"""B2, Chapter 14, day of the blood."""

from _b2_14 import BLOOD, day, graph, page, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("b2-14-day-of-the-blood", size=(FULL, H), kind="graph",
        alt="The glucose of one volunteer from midnight to midnight. The curve is flat near 4.4 mmol/L until about seven, jumps to a sharp hill, falls, and has more hills during the day.")
def f(c):
    page(c, FULL, H)
    rows = day("A")
    f = graph(c, (0, 1440), (0, 9), (1.1, 1.3, 13.1, 5.9), [120 * k for k in range(13)], (0, 2, 4, 6, 8), "hour of the day", "glucose, mmol/L", xl=[str(2 * k) for k in range(13)], down=0.9)
    c.polygon([f(0, 0), f(360, 0), f(360, 9), f(0, 9)], fill=tint("#1D4ED8", 0.88), color=None, layer=0)
    c.path([f(m, g) for m, g in rows], color=BLOOD, width=1.8)
    words(c, f(180, 0)[0], f(0, 7.6)[1], "nearly level")
