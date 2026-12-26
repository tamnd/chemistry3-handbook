"""O3, Chapter 6: check peak or valley."""

from _o3_06 import MARK, PASS, ground, page, road, words

from chb.figlib import FULL, figure


@figure("o3-06-check-peak-or-valley", size=(FULL, 2.1), aspect="auto", kind="energy-profile",
        alt="An energy road from a start to an end with five marked places. Place 1 is the first top, place 2 the hollow behind it, place 3 the second top, place 4 the low end, and place 5 lies half way down the last slope.")
def check_peak_or_valley(c):
    page(c, FULL, 2.1)
    stops = [(1.3, 1.6), (3.9, 3.7), (6.0, 2.2), (8.2, 4.1), (11.9, 0.8)]
    ground(c, road(c, stops, ends=0.8), 0.3)
    words(c, 1.3, 2.0, "start")
    x, y = 10.05, (4.1 + 0.8) / 2
    for name, (u, v), dx, dy in (("1", stops[1], 0, 0.5), ("2", stops[2], 0, 0.5), ("3", stops[3], 0, 0.5), ("4", stops[4], 0, 0.5), ("5", (x, y), 0.42, 0.32)):
        c.circle((u, v), 0.09, fill=PASS, color=PASS, layer=MARK)
        c.circle((u + dx, v + dy), 0.25, fill="white", color=PASS, width=1.1)
        c.text((u + dx, v + dy), name, gap=0)
