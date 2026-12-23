"""S14, Chapter 6, fig:shp-table-of-shapes. Groups, lone pairs, ideal angles and shapes."""

from _s14 import page, table
from _s14_06 import shape

from chb.figlib import FULL, domains, figure

BENT = [(-0.8660254, -0.5, 0), (0.8660254, -0.5, 0), (0, 1, 0)]
ROWS = [(2, 0, "180°", "straight", 0, 0), (3, 0, "120°", "flat triangle", 0, 0), (3, 1, "120°", "bent", 0, 0), (4, 0, "109.5°", "tetrahedron", 25, 12),
        (4, 1, "109.5°", "low pyramid", 25, 12), (4, 2, "109.5°", "bent", 30, 8), (5, 0, "120°, 90°", "double pyramid", 15, 14), (6, 0, "90°", "octahedron", 25, 14)]
UP = {(3, 0): -0.12, (3, 1): -0.02, (4, 0): -0.12, (4, 1): 0.0, (4, 2): 0.0}


@figure("s14-06-table-of-shapes", size=(FULL, 3.55), kind="molecule-3d",
        alt="Two tables side by side with eight rows. 2 groups, no lone pair: 180 degrees, straight. 3 and 0: 120, flat triangle. 3 and 1: 120, "
            "bent. 4 and 0: 109.5, tetrahedron. 4 and 1: 109.5, low pyramid. 4 and 2: 109.5, bent. 5 and 0: 120 and 90, double pyramid. 6 and 0: "
            "90, octahedron. Each row has a grey model with orange drops for the lone pairs.")
def table_of(c):
    page(c, FULL, 3.55)
    assert all(domains.names(n, k) for n, k, *_ in ROWS)
    rows = []
    for n, k, angle, name, turn, tilt in ROWS:
        def cell(c, x, y, n=n, k=k, name=name, turn=turn, tilt=tilt):
            shape(c, n, k, turn=turn, tilt=tilt, scale=0.6 if n < 5 else 0.5, at=(x, y + 0.24 + UP.get((n, k), 0)), grey=True, bond=1.15, places=BENT if (n, k) == (3, 1) else None)
            c.text((x, y - 0.84), name, size="footnotesize")
        rows.append([str(n), str(k), angle, cell])
    for x, part in ((0.12, rows[:4]), (6.88, rows[4:])):
        table(c, x, 8.9, [1.15, 1.35, 1.6, 2.4], part, heads=["groups", "pairs", "angle", "shape"], high=2.08)
