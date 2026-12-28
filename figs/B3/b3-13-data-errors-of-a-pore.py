"""B3, Chapter 13, fig:sqc-run-errors. Missing and wrong letters against the length of a run, from data/B3/pore-reads/extract/runs.csv."""

import csv
from pathlib import Path

from _b3_01 import plot, words
from _b3_12 import SHORT_ONE, TO_RIGHT, page
from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data/B3/pore-reads/extract/runs.csv"


@figure("b3-13-data-errors-of-a-pore", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two rows of eight points against the length of the run from 1 to 8. The share of missing letters rises from 2 percent to 12 percent at six and 17 percent at eight. The share of wrong letters stays between 1 and 2 percent all the way.")
def errors_of_a_pore(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.6, 1.15, 8.6, 4.6, (0.5, 8.5), (0, 20), list(range(1, 9)), [0, 5, 10, 15, 20], "length of the run", "share of the letters, percent")
    with DATA.open() as f:
        rows = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]
    for key, ink, t in (("missing", TO_RIGHT, "missing"), ("wrong", SHORT_ONE, "wrong")):
        q = [at(r["run"], 100 * r[key] / r["letters"]) for r in rows]
        c.path(q, color=ink, width=1.6)
        for m in q:
            c.circle(m, 0.12, fill=ink, color="white", width=0.8)
        words(c, 10.5, q[-1][1], t, "right", ink)
