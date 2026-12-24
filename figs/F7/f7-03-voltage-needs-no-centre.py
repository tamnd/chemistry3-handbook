"""F7, Chapter 3, fig:fbd-bars. How many of the 32 crystal classes have which property."""

import csv
from pathlib import Path

from _f7_03 import page

from chb.figlib import FULL, figure

HERE = Path(__file__).resolve().parents[2] / "data/F7/crystal-classes/extract/classes.csv"


@figure("f7-03-voltage-needs-no-centre", size=(FULL, 2.4), kind="graph",
        alt="Bars that are counted in classes. All classes: 32. A centre: 11. No centre: 21. Parts of the 21 without a centre: a voltage from a push 20, only turns 11, a direction at rest 10.")
def bars(c):
    page(c, FULL, 2.4)
    rows = list(csv.DictReader(HERE.open()))
    many = lambda f: sum(f(r) for r in rows)
    no = [r for r in rows if r["centre"] == "no"]
    counts = [("all classes", many(lambda r: True), 0), ("a centre", len(rows) - len(no), 0), ("no centre", len(no), 0), ("a voltage from a push", many(lambda r: r["voltage"] == "yes"), 1),
              ("only turns", many(lambda r: r["only_turns"] == "yes"), 1), ("a direction at rest", many(lambda r: r["direction"] == "yes"), 1)]
    assert [n for _, n, _ in counts] == [32, 11, 21, 20, 11, 10]
    assert all(r["centre"] == "no" for r in rows if "yes" in (r["voltage"], r["only_turns"], r["direction"]))
    unit, x0 = 0.235, 4.9
    for k, (words, n, part) in enumerate(counts):
        y = 5.55 - 0.92 * k
        c.text((x0 - 0.2, y), words, pos="left", gap=0, size="small" if part else "", color="muted" if part else "ink")
        h = 0.2 if part else 0.29
        c.path([(x0, y - h), (x0 + unit * n, y - h), (x0 + unit * n, y + h), (x0, y + h)], closed=True, color=None, fill="muted" if k in (0, 1) else "teal")
        c.text((x0 + unit * n + 0.2, y), str(n), pos="right", gap=0)
    c.segment((x0, 0.55), (x0, 5.95), color="ink", width=0.9)
