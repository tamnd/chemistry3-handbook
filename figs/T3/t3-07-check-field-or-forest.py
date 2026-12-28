"""T3, Chapter 7, fig:cgr-check-field-or-forest. Check question: two invented projects and their accounts."""

from _t3 import GONE, page, says, words
from _t3_03 import Paper
from _t3_07 import YOUNG

from chb.figlib import FULL, figure


@figure("t3-07-check-field-or-forest", size=(FULL, 3.0), kind="graph",
        alt="Tonnes of carbon dioxide won against years from 0 to 60. Line A begins at minus 40 and climbs by 4 each year. Line B "
            "begins at minus 240 and climbs by 8 each year. They cross in year 50.")
def views(c):
    page(c, FULL, 3.0)
    f = Paper(c, (1.9, 11.0), (1.4, 6.6), (0, 60), (-300, 300))
    f.bottom([0, 10, 20, 30, 40, 50, 60], "years")
    f.left([-300, -200, -100, 0, 100, 200, 300], "tonnes of CO₂ won on one hectare",
           names=[f"{t}".replace("-", "−") for t in range(-300, 301, 100)], grid=True)
    for x in (10, 20, 30, 40, 50, 60):
        c.segment(f.at(x, -300), f.at(x, 300), color="light", width=0.6)
    c.segment(f.at(0, 0), f.at(60, 0), color="ink", width=1.3)
    assert -40 + 4 * 50 == -240 + 8 * 50 == 160
    c.path([f.at(0, -40), f.at(60, 200)], color=YOUNG, width=2.0)
    c.path([f.at(0, -240), f.at(60, 240)], color=GONE, width=2.0, dash="dashed")
    words(c, 11.15, f.at(0, 200)[1] - 0.15, "A", pos="right", colour=YOUNG)
    words(c, 11.15, f.at(0, 240)[1] + 0.15, "B", pos="right", colour=GONE)
    says(c, 13.2, 0.4, "invented data")
