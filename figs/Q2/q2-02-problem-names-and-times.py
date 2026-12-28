"""Q2, Chapter 2, fig:lev-jobs. Four jobs for a problem."""
from _q2_02 import FULL, HYBRID, SLOPE, WAVE, figure, page, printed


@figure("q2-02-problem-names-and-times", size=(FULL * 0.95, 1.55), kind="drawing",
        alt="A table of four jobs. 1: PBE, power 3, 5 minutes for the small molecule, 3 times as large. 2: B3LYP, power 4, 5 minutes, 3 times. 3: MP2, power 5, 2 minutes, 4 times. 4: CCSD(T), power 7, 1 minute, 3 times.")
def jobs(c):
    page(c, FULL * 0.95, 1.55)
    body = [("PBE", "3", "5 min", "3 times as large"), ("B3LYP", "4", "5 min", "3 times as large"), ("MP2", "5", "2 min", "4 times as large"), ("CCSD(T)", "7", "1 min", "3 times as large")]
    printed(c, 0.1, 3.8, (2.4, 1.9, 4.0, 4.2), ("method", "power", "time of the small run", "the new molecule"), body, step=0.7, colours=(SLOPE, HYBRID, WAVE, WAVE), left=(0,))
