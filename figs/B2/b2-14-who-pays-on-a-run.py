"""B2, Chapter 14, who pays on a run."""

from _b2_14 import CARBON, PHOSPHATE, curve, graph, math, page, payers, sugar, words

from chb.figlib import FULL, figure

H = 2.9


@figure("b2-14-who-pays-on-a-run", size=(FULL, H), kind="graph",
        alt="Four curves against the time from 1 second to 30 minutes, one step for a factor of ten. Phosphocreatine falls from 0.90 to zero within a minute. Lactate has a hill near 18 seconds. Oxygen from sugar rises to three quarters, and oxygen from fat to one quarter.")
def f(c):
    page(c, FULL, H)
    lo, hi = 0.0, math.log10(1800)
    f = graph(c, (lo, hi), (0, 1), (1.1, 1.4, 13.0, 6.5), [math.log10(t) for t in (1, 3, 10, 30, 60, 180, 600, 1800)], (0, 0.25, 0.5, 0.75, 1), "time from the start", "share of the ATP",
              xl=[r"1\ \mathrm{s}", r"3\ \mathrm{s}", r"10\ \mathrm{s}", r"30\ \mathrm{s}", r"1\ \mathrm{min}", r"3\ \mathrm{min}", r"10\ \mathrm{min}", r"30\ \mathrm{min}"], yl=["0", "0.25", "0.5", "0.75", "1"], down=0.9)
    for g, ink in ((lambda u: payers(10**u)[0], PHOSPHATE), (lambda u: payers(10**u)[1], "#0E7490"), (lambda u: 0.75 * payers(10**u)[2], "#B45309"),
                   (lambda u: 0.25 * payers(10**u)[2], CARBON)):
        curve(c, f, g, lo, hi, ink, width=2.2)
    words(c, f(0.6, 0)[0], f(0, 0.86)[1], "phosphocreatine", PHOSPHATE, pos="right")
    words(c, f(0.95, 0)[0], f(0, 0.55)[1], "lactate", "#0E7490", pos="right")
    words(c, f(2.35, 0)[0], f(0, 0.82)[1], "sugar with oxygen", "#B45309", pos="right")
    words(c, f(2.35, 0)[0], f(0, 0.32)[1], "fat with oxygen", CARBON, pos="right")
