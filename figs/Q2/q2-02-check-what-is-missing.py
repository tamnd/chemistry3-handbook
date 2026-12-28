"""Q2, Chapter 2, fig:lev-missing. Five things that electrons do, for the check question."""
from _q2_02 import FULL, figure, page, printed


@figure("q2-02-check-what-is-missing", size=(FULL * 0.95, 1.75), kind="drawing",
        alt="A table with five lines and an empty column for the answer. A: the nuclei pull on each electron. B: each electron feels the mean cloud of the others. C: electrons with equal spins keep apart. "
            "D: electrons with opposite spins keep out of each other's way at each moment. E: two clouds far apart lean together.")
def table(c):
    page(c, FULL * 0.95, 1.75)
    things = ("The nuclei pull on each electron.", "Each electron feels the mean cloud of the others.", "Two electrons with equal spins keep apart.",
              "Two with opposite spins keep apart at each moment.", "Two clouds far apart lean together.")
    printed(c, 0.1, 4.35, (0.8, 9.9, 1.85), ("", "what electrons do", "in it?"), [(a, t, "") for a, t in zip("ABCDE", things, strict=True)], step=0.7, left=(1,))
