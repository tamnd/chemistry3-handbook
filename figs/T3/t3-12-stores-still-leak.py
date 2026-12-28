"""T3, Chapter 12, fig:gwr-stores-still-leak. The model of the text: the use ends, the store falls after it, and the gas in the air has its top years later."""

from _t3 import GONE, GREY, WRONG, page, says, words
from _t3_03 import Paper
from _t3_12 import leaky

from chb.figlib import FULL, figure


@figure("t3-12-stores-still-leak", size=(FULL, 3.4), kind="graph",
        alt="Three curves over 100 years, each with its own top as 100. The use is flat for 30 years and falls to zero in year 40. "
            "The store has its top in year 30 and is at a sixteenth of it in year 62. The gas in the air climbs until year 48 and "
            "then falls slowly.")
def views(c):
    page(c, FULL, 3.4)
    use, store, air = leaky()
    f = Paper(c, (1.3, 9.9), (1.65, 7.4), (0, 100), (0, 110))
    f.bottom([0, 20, 30, 40, 48, 60, 80, 100], "years")
    f.left([0, 25, 50, 75, 100], "percent of its own top", grid=True)
    for row, ink, dash in ((use, GREY, "solid"), (store, GONE, "dashed"), (air, WRONG, "solid")):
        top = max(row)
        c.path([f.at(t, 100 * v / top) for t, v in enumerate(row)], color=ink, width=2, dash=dash)
    top = air.index(max(air))
    assert top == 48 and store.index(max(store)) == 30 and use.index(0) == 40
    c.segment(f.at(top, 0), f.at(top, 100), color=WRONG, width=0.8, dash="dotted")
    end = 100 * air[-1] / max(air)
    words(c, 10.05, f.at(0, end)[1], ["gas in the air:", "top in year 48"], pos="right", colour=WRONG)
    words(c, 10.05, f.at(0, 40)[1], ["in the store:", "top in year 30"], pos="right", colour=GONE)
    c.segment((10.0, f.at(0, 40)[1]), f.at(47.3, 100 * store[47] / max(store)), color=GONE, width=0.6)
    words(c, 10.05, f.at(0, 17)[1], ["the use: zero", "from year 40 on"], pos="right", colour=GREY)
    c.segment((10.0, f.at(0, 17)[1]), f.at(39, 10), color=GREY, width=0.6)
    says(c, 13.2, 0.35, "computed with our round numbers")
