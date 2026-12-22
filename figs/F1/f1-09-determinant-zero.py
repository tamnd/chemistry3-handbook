"""F1, Chapter 9, fig:eig-determinant-zero. The unit square under M minus lambda: a flat shape only at two values of lambda."""

import numpy as np

from _f1_09 import FIRST, KEEP, SECOND, M

from chb.figlib import FULL, figure
from chb.figlib import linalg

LAMBDAS = (0.4, 0.69, 0.9, 1.0)
AREAS = [float(np.linalg.det(M - v * np.eye(2))) for v in LAMBDAS]
assert [round(a, 3) for a in AREAS] == [0.174, 0, -0.021, 0]


@figure("f1-09-determinant-zero", size=(FULL, 2.0), panels=4, cols=4, kind="drawing",
        alt="Four small drawings of the two columns of the matrix after lambda was taken away from its diagonal. For 0.4 the columns span "
            "an area. For 0.69 both columns are the same arrow, and the area is zero. For 0.9 they span a thin area. For 1 the two "
            "columns point in opposite directions on one line, and the area is zero again.")
def determinant_zero(*cs):
    k = 3.0
    for c, v, area in zip(cs, LAMBDAS, AREAS, strict=True):
        c.fixed = 1.0
        a, b = (k * w for w in (M - v * np.eye(2)).T)
        c.grid(-1.0, 1.5, -0.5, 2.0, step=0.5, color="light")
        flat = abs(area) < 1e-9
        if flat:
            linalg_line = np.array(b) / np.linalg.norm(b)
            c.path([-0.9 * linalg_line, 2.0 * linalg_line] if v < 1 else [-1.2 * linalg_line, 1.2 * linalg_line], color=KEEP, width=0.8, dash="dashed")
        else:
            c.region([(0, 0), a, a + b, b], color=KEEP, k=0.75)
        c.arrow((0, 0), a, color=FIRST, width=2.6 if flat else 1.8)
        c.arrow((0, 0), b, color=SECOND, width=1.2 if flat else 1.8)
        c.text((0.25, 2.3), "flat" if flat else f"area {abs(area):.2f}", pos="center", gap=0, color=KEEP)
        c.view(-1.1, 1.6, -0.6, 2.5)
        c.caption = f"λ = {v:g}"


assert linalg
