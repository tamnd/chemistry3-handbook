"""T3, Chapter 7, fig:cgr-years-to-pay-back. The account of one hectare of cane over a hundred years, for three beginnings."""

from _t3 import GONE, MARK, page, says, words
from _t3_03 import Paper
from _t3_07 import STALK, YOUNG

from chb.figlib import FULL, figure


@figure("t3-07-years-to-pay-back", size=(FULL, 3.3), kind="graph",
        alt="Tonnes of carbon dioxide saved against years. An old field begins at 0 and climbs to 600. Cleared grass begins at "
            "minus 90 and crosses zero in year 15. A cleared forest begins at minus 480 and crosses zero in year 80.")
def views(c):
    page(c, FULL, 3.3)
    f = Paper(c, (1.9, 10.4), (1.4, 7.4), (0, 100), (-600, 600))
    f.bottom([0, 20, 40, 60, 80, 100], "years")
    f.left([-600, -400, -200, 0, 200, 400, 600], "tonnes of CO₂ won on one hectare",
           names=[f"{t}".replace("-", "−") for t in range(-600, 601, 200)], grid=True)
    c.segment(f.at(0, 0), f.at(100, 0), color="ink", width=1.3)
    s = 6
    for D, name, ink, dash in ((0, "an old field", YOUNG, "solid"), (90, "grass before", STALK, "solid"), (480, "forest before", GONE, "solid")):
        c.path([f.at(0, -D), f.at(100, -D + s * 100)], color=ink, width=2.0, dash=dash)
        words(c, 10.55, f.at(0, 600 - D)[1], name, pos="right", colour=ink)
        if D:
            t = D / s
            assert t in (15, 80)
            c.circle(f.at(t, 0), 0.09, fill="white", color=ink, width=1.4, layer=MARK)
            words(c, f.at(t, 0)[0] + 0.15, f.at(0, 0)[1] - 0.32, f"year {t:.0f}", pos="right", colour=ink)
    says(c, 13.2, 0.4, "computed with our round numbers")
