"""P2, Chapter 9, fig:buf-lab-drops. Simulated drops of two players, and the same in millilitres."""

from _p2_08 import ACID, BASE
from _p2_09_lab import DROPS, IDEAL, PLAYERS, PORTIONS

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert DROPS == {"first": [3, 16, 27, 49], "second": [3, 20, 35, 71]}, DROPS
SLOPE = (IDEAL[-1] - IDEAL[0]) / 12
assert round(SLOPE, 2) == 0.23 and max(abs(y - IDEAL[0] - SLOPE * p) for p, y in zip(PORTIONS, IDEAL, strict=True)) < 0.01
LOOK = {"first": (ACID, False), "second": (BASE, True)}


@figure("p2-09-lab-drops", size=(FULL, 2.7), panels=2, kind="graph", aspect="auto",
        alt="Two graphs with simulated results of two players against the millilitres of the mixture in the cup, 0, 3, 6 and "
            "12. (a) Drops of vinegar: the first player needs 3, 16, 27 and 49, the second 3, 20, 35 and 71. (b) The same "
            "in millilitres of vinegar: both rows lie near one straight line, from about 0.15 to 2.5 and 3.0.")
def lab_drops(a, b):
    pl.plot_frame(a, 0, 13, 0, 80, x="\\mathrm{M}", y="\\mathrm{drops}", xunit="mL", xticks=(0, 3, 6, 9, 12),
                  yticks=(0, 20, 40, 60, 80))
    pl.plot_frame(b, 0, 13, 0, 3.4, x="\\mathrm{M}", y="V\\ \\mathrm{of\\ vinegar}", xunit="mL", yunit="mL",
                  xticks=(0, 3, 6, 9, 12), yticks=(0, 1, 2, 3))
    b.segment((0, IDEAL[0]), (12.8, IDEAL[0] + 12.8 * SLOPE), color="muted", width=1.0)
    for who, (colour, hollow) in LOOK.items():
        for f, n in ((a, 1), (b, PLAYERS[who])):
            for p, d in zip(PORTIONS, DROPS[who], strict=True):
                f.point((p, d / n), color=colour, hollow=hollow, r=2.6)
    a.label((12, 71), "\\mathrm{second}", pos="left", color=BASE, gap=6)
    a.label((12, 49), "\\mathrm{first}", pos="below", color=ACID, gap=6)
    b.label((4.6, 1.2), "\\mathrm{computed}", pos="below right", color="muted", gap=5)
    a.caption = "in drops, simulated"
    b.caption = "in millilitres, simulated"
