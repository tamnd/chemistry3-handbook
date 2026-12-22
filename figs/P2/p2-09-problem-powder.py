"""P2, Chapter 9, fig:buf-problem-powder. The curve of a white powder, for a problem: read its amount and its pKa."""

from _p2_09 import titrate

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

MASS, MOLAR, PKA = 0.122, 122.12, 4.20                 # g and g/mol of benzoic acid; pKa from iupac2026 at 25 °C
CONC = 0.0200                                          # mol/L in 50.0 mL
assert round(MASS / MOLAR / 0.050, 4) == CONC


def ph(v):
    """The pH after v mL of 0.100 mol/L sodium hydroxide."""
    return titrate(v, (10 ** -PKA,), CONC, 50.0)


assert round(CONC * 50 / 0.1, 1) == 10.0 and round(ph(5), 1) == 4.2 and round(ph(10), 1) == 8.2, (ph(5), ph(10))


@figure("p2-09-problem-powder", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="A titration curve on a fine grid. It starts at pH 2.96, is flat near 4.2 at 5 mL, jumps at 10 mL from 6 to 10 "
            "and ends near 11.8 at 16 mL.")
def problem_powder(c):
    pl.plot_frame(c, 0, 16, 2, 13, x="\\mathrm{NaOH\\ added}", y="\\mathrm{pH}", xunit="mL", xticks=range(0, 17, 1),
                  xticklabels=[str(k) if k % 2 == 0 else "" for k in range(17)], yticks=range(2, 14))
    c.curve([(k / 20, ph(k / 20)) for k in range(190)] + [(9.5 + k / 200, ph(9.5 + k / 200)) for k in range(200)]
            + [(10.5 + k / 20, ph(10.5 + k / 20)) for k in range(111)], color="accent", width=1.8)
