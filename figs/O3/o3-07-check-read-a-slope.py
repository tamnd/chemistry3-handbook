"""O3, Chapter 7, fig:ham-check-slope. Three invented plots with a grid, to read a slope from."""

import numpy as np
from _o3_07 import FULL, RATE_NAME, SIGMA_NAME, dot, figure, graph, letter, model, page


@figure("o3-07-check-read-a-slope", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A model: three plots of the logarithm of the relative rate against sigma, all from minus 0.4 to 0.8 and from minus 1 to 2. In "
            "plot A the points rise from minus 0.8 to 1.6. In plot B they fall from 0.6 to minus 0.9 at 0.6. In plot C they rise a little, "
            "from minus 0.1 to 0.2.")
def check_read_a_slope(c):
    page(c, FULL, 2.35)
    noise = (0.03, -0.05, 0.04, 0.02, -0.06, 0.03, 0.0)
    for k, (t, slope, far) in enumerate((("A", 2.0, 0.8), ("B", -1.5, 0.6), ("C", 0.3, 0.8))):
        x = 1.0 + 4.35 * k
        f = graph(c, (x, 1.0, x + 3.4, 4.75), (-0.4, 0.8), (-1, 2), SIGMA_NAME, RATE_NAME if k == 0 else "", [-0.4, 0, 0.4, 0.8], [-1, 0, 1, 2], yd=0)
        for v, e in zip(np.linspace(-0.4, far, 7), noise, strict=True):
            dot(c, f, v, slope * v + e, r=0.075)
        letter(c, x + 1.7, 5.25, t)
    model(c, 13.3, 5.6)
