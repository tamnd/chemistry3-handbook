"""T1, Chapter 12, Section 4. How much more than the lowest sum is paid when the purge is not at its best point."""

from _t1 import page
from _t1_12 import BACK, LAND, best, costs, dot, line, plot, tint, words

from chb.figlib import FULL, figure

H = 3.1
LEAST = sum(costs(best()))


def more(a):
    """Percent above the lowest sum, at a percent of argon in the purge."""
    return 100 * (sum(costs(a / 100)) / LEAST - 1)


assert more(24) < 5 < more(23) and more(43) < 5 < more(44) and round(more(10)) == 66 and round(more(60)) == 35


@figure("t1-12-flat-valley", size=(FULL, H), kind="graph",
        alt="One curve. Across goes the percent of argon in the purge from 0 to 60, up goes how many percent more is paid than at the best point. The curve falls steeply from 66 percent at 10 percent of argon, touches zero at 33 percent and rises slowly to 35 percent at 60 percent of argon. A green band from 24 to 43 percent of argon shows where it is less than 5 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.4, 6.5), (0, 60), (0, 80), range(0, 61, 10), range(0, 81, 20), xlabel="argon in the purge, percent",
              ylabel="paid above the lowest sum, percent", grid=True)
    c.path([at(24, 0), at(43, 0), at(43, 80), at(24, 80)], closed=True, color=tint(LAND, 0.5), width=0.6, fill=tint(LAND, 0.82), layer=BACK)
    line(c, at, more, 8.7, 60, top=79.5, color="ink", width=2.2)
    for a, name, dx, dy in ((10, "66", 0.42, 0.1), (24, "24", 0, None), (43, "43", 0, None)):
        p = at(a, more(a))
        dot(c, p)
        if dy is not None:
            words(c, p[0] + dx, p[1] + dy, name, halo=True)
    dot(c, at(100 * best(), 0), r=0.12)
    words(c, *at(33.5, 52), ["less than", "5 percent more", "from 24 to 43"], colour=LAND)
    words(c, *at(52, 40), "the gentle side", colour="mutedtext", halo=True)
    words(c, *at(5.2, 40), ["the steep", "side"], colour="mutedtext", halo=True)
