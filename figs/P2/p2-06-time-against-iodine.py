"""P2, Chapter 6, fig:fas-time-against-iodine. Part 2 of the table of 2019: the wait falls steeply with the iodide."""

from _p2_06 import IODIDE, KERR

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

_two = KERR["part"] == 2
M0 = 1000 * KERR["m0_mol_per_L"][_two]                 # mmol/L
T1, T2, MEAN = KERR["t1_s"][_two], KERR["t2_s"][_two], KERR["mean_s"][_two]
assert [round(v) for v in MEAN] == [461, 266, 120, 50, 21]


@figure("p2-06-time-against-iodine", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph of the switch time against the iodide in the glass. Two measured times stand above each of five "
            "concentrations. The means fall from 461 seconds at 3.5 millimoles per litre to 266, 120, 50 and 21 seconds "
            "at 13.3. The fall is steep at first and then flat. No line is drawn.")
def time_against_iodine(c):
    pl.plot_frame(c, 0, 14, 0, 500, x="m_0", y=r"t_\mathrm{s}", xunit="mmol/L", yunit="s", xticks=range(0, 15, 2),
                  yticks=range(0, 501, 100))
    for x, t, u, m in zip(M0, T1, T2, MEAN, strict=True):
        c.segment((x, t), (x, u), color=IODIDE, width=0.7)
        c.points([(x, t), (x, u)], color=IODIDE, r=2.3)
        c.label((x, max(m, 28)), rf"{m:.0f}\,\mathrm{{s}}", pos="right" if m > 100 else "above", gap=6)
