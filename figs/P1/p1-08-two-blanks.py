"""P1, Chapter 8, fig:pul-two-blanks. Two empty places of the table of 1958, two forecasts, and what was measured later."""

from _p1_08 import LEFT, PULL, PUSH
from _p1_08_moore import AT, FIRST58, FR, ROWS

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

HALOGENS = [ROWS[n][6] for n in ROWS]
MEAN = {n: (FIRST58[ROWS[n][5]] + FIRST58[ROWS[n][7]]) / 2 for n in ROWS}
MISS = [round(FIRST58[ROWS[n][6]] - MEAN[n], 2) for n in (2, 3, 4, 5)]
assert MISS == [-0.17, -0.05, -0.03, -0.11] and round(MEAN[6], 2) == 9.59 and round(AT - MEAN[6], 2) == -0.27
ONE = [FIRST58[ROWS[n][0]] for n in ROWS]
TWO = [FIRST58[ROWS[n][1]] for n in ROWS] + [FIRST58["Ra"]]
FALL = [round(a - b, 3) for a, b in zip(ONE, ONE[1:], strict=False)]
assert FALL == [0.252, 0.799, 0.163, 0.283]
LOW, HIGH = ONE[-1] - max(FALL), ONE[-1] - min(FALL)
assert (round(LOW, 2), round(HIGH, 2)) == (3.09, 3.73) and TWO[-1] > TWO[-2] and HIGH < FR


@figure("p1-08-two-blanks", size=(FULL, 2.9), kind="graph",
        alt="Two graphs. Left: how far the halogens lie from the mean of their two neighbours. Fluorine, chlorine, bromine and "
            "iodine lie 0.17, 0.05, 0.03 and 0.11 electronvolts below it, and astatine 0.27. Right: the first prices of the "
            "groups 1 and 2 against the row. Group 1 falls from 5.4 at lithium to 3.9 at caesium. A pale bar at row 7 shows "
            "the forecast for francium, 3.1 to 3.7. The measured point lies above it, at 4.07. Group 2 falls to barium and "
            "rises a little to radium.")
def blanks(c):
    f = ph.Frame(c, (0.4, 5.8), (-0.4, 0.1), box=(0, 0, 5.0, 4.6))
    f.axes("", r"\text{miss}", "", "eV", xticks=range(1, 6), yticks=(-0.4, -0.3, -0.2, -0.1, 0, 0.1), grid=False,
           xticklabels=[rf"\smash[b]{{\mathrm{{{s}}}}}" for s in HALOGENS])
    c.segment(f(0.4, 0), f(5.8, 0), color="muted", width=0.8)
    c.text(f(5.7, 0.03), "the mean of the neighbours", pos="left", size="footnotesize", gap=0)
    for k, d in enumerate([*MISS, AT - MEAN[6]], 1):
        colour = PUSH if k == 5 else LEFT
        c.segment(f(k, 0), f(k, d), color=colour, width=1.2)
        c.point(f(k, d), color=colour, r=2.4)
    c.text(f(4.8, AT - MEAN[6] - 0.045), "measured later", pos="center", color=PUSH, size="footnotesize")
    c.text(f(0.55, -0.375), "(a)", pos="right", gap=0)
    g = ph.Frame(c, (1.5, 7.9), (2.5, 10), box=(6.6, 0, 11.6, 4.6))
    g.axes(r"\text{row}", r"E_\mathrm{i}", "", "eV", xticks=range(2, 8), yticks=(3, 5, 7, 9), grid=False)
    c.polygon([g(6.8, LOW), g(7.2, LOW), g(7.2, HIGH), g(6.8, HIGH)], fill=tint(LEFT, 0.55), color=LEFT, width=0.6)
    for es, colour, name, at in ((ONE, LEFT, "group 1", (2.3, 4.25)), (TWO, PULL, "group 2", (3.2, 8.3))):
        xs = tuple(range(2, 2 + len(es)))
        g.curve((xs, es), color=colour, width=1.1)
        for x, e in zip(xs, es, strict=True):
            c.point(g(x, e), color=colour, r=2.0)
        c.text(g(*at), name, pos="right", color=colour, size="footnotesize", gap=0)
    c.point(g(7, FR), color=PUSH, r=2.4)
    c.text(g(6.75, 3.0), "forecast", pos="left", color=LEFT, size="footnotesize")
    c.text(g(7.1, 4.55), "measured", pos="center", color=PUSH, size="footnotesize")
    c.text(g(7.75, 9.5), "(b)", pos="left", gap=0)
