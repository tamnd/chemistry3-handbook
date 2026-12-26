"""T1, Chapter 12, Section 2. The yearly share of a loan against its years, for one rate. The moving picture is interactive/cos-loan."""

from _t1 import page
from _t1_12 import GREY, PLANT, dot, line, plot, share, words

from chb.figlib import FULL, figure

H = 3.1
RATE, YEARS = 0.10, 20


@figure("t1-12-loan-slider", size=(FULL, H), kind="graph",
        alt="A curve for a rate of 10 percent. Across go the years of the loan from 1 to 40, up goes the part of the price that is paid in each year. The curve falls steeply, from 58 percent for two years to 16 percent for ten years and 11.7 percent for twenty years, and then comes closer and closer to a level line at 10 percent, the rate.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.2, 12.6, 6.5), (0, 40), (0, 60), range(0, 41, 5), range(0, 61, 10), xlabel="years of the loan",
              ylabel=r"paid in each year, \% of the price", grid=True)
    c.segment(at(0, 100 * RATE), at(40, 100 * RATE), color=GREY, width=1.6)
    line(c, at, lambda n: 100 * share(RATE, n), 1.9, 40, color=PLANT, width=2.0)
    p = at(YEARS, 100 * share(RATE, YEARS))
    dot(c, p, PLANT, 0.12)
    words(c, p[0] + 0.1, p[1] + 0.5, r"20 years, 11.7\%", colour=PLANT, halo=True)
    words(c, *at(35, 5.5), r"the rate, 10\%", colour="mutedtext", halo=True)
