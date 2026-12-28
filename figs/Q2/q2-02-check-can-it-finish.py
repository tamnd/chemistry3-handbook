"""Q2, Chapter 2, fig:lev-finish. Four jobs for the check question."""
from _q2_02 import FULL, figure, page, printed


@figure("q2-02-check-can-it-finish", size=(FULL * 0.95, 1.55), kind="drawing",
        alt="A table of four jobs with the time of a small run, the power, and the size of the new molecule. A: 10 minutes, power 4, 4 times as large. B: 1 hour, power 7, twice. C: 30 minutes, power 5, 3 times. D: 2 hours, power 3, 3 times.")
def jobs(c):
    page(c, FULL * 0.95, 1.55)
    body = [("A", "10 min", "4", "4 times as large"), ("B", "1 h", "7", "twice as large"), ("C", "30 min", "5", "3 times as large"), ("D", "2 h", "3", "3 times as large")]
    printed(c, 0.1, 3.8, (1.3, 4.0, 2.4, 4.8), ("job", "time of the small run", "power", "the new molecule"), body, step=0.7, left=())
