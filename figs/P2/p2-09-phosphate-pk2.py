"""P2, Chapter 9, fig:buf-phosphate-pk2. The second acid constant of phosphoric acid hardly cares about the temperature."""

from _p2_08 import ACID, BASE
from _p2_09_nbs import NH4, PK2

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

AT25 = {"phosphate": dict((t, p) for t, p, _ in PK2)[25], "ammonium": dict(NH4)[25]}
LOW = min(PK2, key=lambda r: r[1])
assert (LOW[0], LOW[1]) == (45, 7.181) and round(AT25["ammonium"] - NH4[-1][1], 2) == 0.71


@figure("p2-09-phosphate-pk2", size=(FULL, 2.6), panels=2, kind="graph", aspect="auto",
        alt="Two graphs against the temperature. (a) Thirteen values of the pKa of dihydrogenphosphate: "
            "7.314 at 0 degrees Celsius, 7.198 at 25, a lowest value of 7.181 at 45 and 7.196 at 60. (b) The change "
            "since 25 degrees for two acids on one scale. Phosphate stays near zero. Ammonium falls from plus 0.84 at 0 "
            "degrees to minus 0.71 at 50.")
def phosphate_pk2(a, b):
    pl.plot_frame(a, 0, 64, 7.16, 7.34, x="\\theta", y="\\mathrm{p}K_\\mathrm{a}", xunit="^\\circ C",
                  xticks=range(0, 61, 20), yticks=(7.16, 7.2, 7.24, 7.28, 7.32), yticklabels=("7.16", "7.20", "7.24", "7.28", "7.32"))
    a.points([(t, p) for t, p, _ in PK2], color=ACID, r=2.2)
    a.label((45, 7.183), "\\mathrm{lowest}", pos="above", color=ACID, gap=6)
    a.caption = "phosphate, magnified"
    pl.plot_frame(b, 0, 64, -1, 1.1, x="\\theta", y="\\mathrm{change\\ of\\ p}K_\\mathrm{a}", xunit="^\\circ C",
                  xticks=range(0, 61, 20), yticks=(-1, -0.5, 0, 0.5, 1))
    b.segment((0, 0), (62, 0), color="muted", width=0.7)
    b.points([(t, p - AT25["ammonium"]) for t, p in NH4], color=BASE, r=2.2)
    b.points([(t, p - AT25["phosphate"]) for t, p, _ in PK2], color=ACID, r=2.2)
    b.label((8, 0.62), "\\mathrm{ammonium}", pos="right", color=BASE, gap=4)
    b.label((62, 0.05), "\\mathrm{phosphate}", pos="above left", color=ACID, gap=3)
    b.caption = "both acids on one scale"
