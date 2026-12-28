"""T3, Chapter 9, fig:dlt-error-tested-means-harmless. A single tall bar beside a dot at zero: twenty tests all came back with nothing
found, yet the share of harm that could still hide reaches up near 0.14. Finding nothing is not the same as there being nothing. All
numbers are invented and name no substance."""

from _t3 import GREY, WATER, page, says, words
from _t3_09 import ASK, Paper
from chb.figlib import figure


@figure("t3-09-error-tested-means-harmless", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="A graph with a dot sitting on zero, marked 'found: zero in twenty tests', next to a tall bar that rises to about 0.14, "
            "marked 'could still hide: up to 14 in 100'. Twenty clean tests leave a wide gap of harm that none of them would have "
            "caught. All invented.")
def error_tested(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (3.0, 11.6), (1.7, 6.7), (0, 2), (0.0, 0.18))
    p.left([0.0, 0.05, 0.1, 0.15], names=["0", "0.05", "0.1", "0.15"], says="share of harm that could still hide")
    x0, y0 = p.at(0.55, 0.0)
    _, yt = p.at(0.55, 0.139)
    c.segment((x0, y0), (x0, yt), color=ASK, width=11)
    dx, dy = p.at(1.35, 0.0)
    c.circle((dx, dy), 0.14, fill="ink", color="ink", width=1.0)
    words(c, dx, dy + 0.55, ["found:", "zero in twenty tests"], colour=GREY, size="small")
    words(c, x0, yt + 0.6, ["could still hide:", "up to 14 in 100"], colour=ASK, size="small")
    words(c, *p.at(1.0, -0.028), "nothing found is not nothing there", colour=WATER, size="small")
    says(c, 11.9, 0.4, "invented numbers, no substance")
