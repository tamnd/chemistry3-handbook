"""T3, Chapter 9, fig:dlt-problem-three-tests. Three invented screens for the budget problem. Each has a finds, a clears and a price
in runs; the reader has six runs to spend and harm is one molecule in twenty. No real test, no real substance."""

from _t3 import GREY, page, says, words
from chb.figlib import figure


@figure("t3-09-problem-three-tests", size=(5.3, 2.7), kind="drawing",
        alt="A small table of three screens. Screen A finds 90 in 100 and clears 70 in 100, price one run. Screen B finds 70 and "
            "clears 95, price two runs. Screen C finds 85 and clears 90, price three runs. A budget of six runs stands below. All "
            "numbers are invented.")
def three(c):
    page(c, 5.3, 2.7)
    cols = ["finds", "clears", "price"]
    cx = [6.4, 8.8, 11.2]
    rows = [("screen A", ["90 in 100", "70 in 100", "1 run"]),
            ("screen B", ["70 in 100", "95 in 100", "2 runs"]),
            ("screen C", ["85 in 100", "90 in 100", "3 runs"])]
    for x, t in zip(cx, cols):
        words(c, x, 6.5, t, size="small")
    for i, (name, vals) in enumerate(rows):
        y = 5.6 - 1.25 * i
        words(c, 4.0, y, name, pos="left", colour="ink")
        for x, v in zip(cx, vals):
            words(c, x, y, v, size="small", colour="ink")
    c.segment((3.4, 1.35), (12.0, 1.35), color=GREY, width=0.8)
    words(c, 13.46 / 2, 0.85, "budget: six runs; harm is one molecule in twenty", colour="ink", size="small")
    says(c, 13.2, 0.3, "invented screens, no real test")
