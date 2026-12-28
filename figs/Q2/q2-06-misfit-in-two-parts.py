"""Q2, Chapter 6, fig:ens-misfit. Two mistakes that we made on purpose in the Gibbs energy of the shift, against the temperature: one flat, one tilted."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, TURN, figure, graph, log, num, page, ring, words
from _q2_06_gases import book, gibbs

H = 3.0
BOOK = book()
FLAT, TILT = -5.0, -num.R * log(2) / 1000                               # Delta E too low by 5 kJ/mol; hydrogen with s = 1 in place of 2
SHOWN = [t for t in BOOK if t in (298.15, 500, 700, 900, 1100, 1300, 1500)]
assert (f"{TILT * 298.15:.1f}", f"{TILT * 1000:.1f}", f"{TILT * 1500:.1f}") == ("-1.7", "-5.8", "-8.6")


@figure("q2-06-misfit-in-two-parts", size=(FULL, H), kind="graph",
        alt="The misfit in kilojoules per mole against the temperature from 0 to 1600 K. Rings on the line at zero: our sums with no mistake. A flat dashed line at minus 5: Delta E too low by 5. "
            "A solid line that falls from zero at 0 K to minus 1.7 at 298 K and minus 8.6 at 1500 K: the number s of hydrogen forgotten.")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 12.9, 6.6), (0, 1600), (-10, 2), [0, 200, 400, 600, 800, 1000, 1200, 1400, 1600], [-10, -8, -6, -4, -2, 0, 2], "$T$ in K",
              r"$\delta$ in kJ/mol: our sum minus tables")
    c.segment(g(0, 0), g(1600, 0), width=0.8, color=GREY)
    c.path([g(0, FLAT), g(1600, FLAT)], color=TURN, width=1.4, dash="dashed")
    c.path([g(0, 0), g(1600, 1600 * TILT)], color=HYBRID, width=1.4)
    for t in SHOWN:
        d = gibbs(t) - BOOK[t]
        ring(c, g(t, d), color=GREY)
        ring(c, g(t, d + FLAT), color=TURN)
        ring(c, g(t, d + t * TILT), color=HYBRID)
    words(c, *g(1000, 0.95), "no mistake", size=SMALL, color=GREY)
    words(c, *g(60, -5.8), r"$\Delta E$ too low by 5 kJ/mol", pos="right", color=TURN)
    words(c, *g(1200, -9.1), r"$s$ of hydrogen forgotten", pos="left", color=HYBRID)
