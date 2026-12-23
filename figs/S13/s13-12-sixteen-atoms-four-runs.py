"""S13, Chapter 12, fig:dec-sixteen-atoms-four-runs. Four runs of chance with 16 atoms, at the start and after one and two half-lives."""

from _s13 import page
from _s13_12 import atom, frame, run

from chb.figlib import FULL, figure

SEEDS = 12, 13, 14, 15
RUNS = [run(16, (0, 1, 2), seed=s) for s in SEEDS]
assert [[len(x) for x in r] for r in RUNS] == [[16, 8, 2], [16, 7, 2], [16, 8, 3], [16, 8, 5]]


@figure("s13-12-sixteen-atoms-four-runs", size=(FULL, 3.55), kind="particles",
        alt="Four boxes stand side by side, each with 16 atoms in four rows, and below them the same boxes after one hour and after "
            "two hours. After one hour 8, 7, 8 and 8 atoms are left. After two hours 2, 2, 3 and 5 atoms are left. An empty ring "
            "with a dot is an atom that has decayed.")
def boxes(c):
    page(c, FULL, 3.55)
    for row, words in enumerate(("start", "1 hour", "2 hours")):
        y = 6.2 - 2.85 * row
        c.text((0.15, y + 1.05), words, pos="right")
        for k, r in enumerate(RUNS):
            x = 2.0 + 2.95 * k
            frame(c, x, y, x + 2.1, y + 2.1)
            for i in range(16):
                atom(c, x + 0.3 + 0.5 * (i % 4), y + 1.8 - 0.5 * (i // 4), 0.17, i in r[row])
            c.text((x + 1.05, y - 0.3), f"{len(r[row])} left", size="footnotesize")
