"""P3, Chapter 10, fig:mix-same-vapour-same-liquid. Vapour against liquid for two mixtures, with the diagonal."""

import numpy as np
from _p3 import page
from _p3_10 import CHLOROFORM_ACETONE, CS2_ACETONE, FIRST, SECOND, pl

from chb.figlib import FULL, figure

H = 2.95


@figure("p3-10-same-vapour-same-liquid", size=(FULL, H), kind="graph",
        alt="Two square graphs of the mole fraction in the vapour against the mole fraction in the liquid, each with its diagonal. For "
            "chloroform and acetone the dots lie a little below the diagonal, cross it near 0.63 and lie above it after that. For "
            "carbon disulfide and acetone they rise steeply above the diagonal, cross it near 0.67 and lie below it after that.")
def same(c):
    page(c, FULL, H)
    for k, (t, colour, name, x_star, verdict) in enumerate(((CHLOROFORM_ACETONE, SECOND, "chloroform", 0.63, "lowest pressure"),
                                                            (CS2_ACETONE, FIRST, "carbon disulfide", 0.67, "highest pressure"))):
        x0 = 1.0 + 6.8 * k
        f = pl.Frame(c, (0, 1), (0, 1), box=(x0, 1.0, x0 + 5.2, 6.2))
        f.axes(r"x", r"y", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), over=0.2)
        c.segment(f(0, 0), f(1, 1), color="muted", width=0.9, dash="dashed")
        x, y = t["x_percent"] / 100, t["y_percent"] / 100
        ok = ~np.isnan(y)
        c.points(f.pts(x[ok], y[ok]), r=2.0, color=colour)
        c.circle(f(x_star, x_star), 0.24, color="ink", width=0.9)
        c.arrow(f(0.74, 0.24), f(x_star, x_star) + (0.06, -0.3), color="ink", width=0.7)
        c.text(f(0.74, 0.24) + (0, -0.05), "$x = y$,", pos="below")
        c.text(f(0.74, 0.24) + (0, -0.47), verdict, pos="below")
        c.text((x0 + 2.6, 0.25), f"{name} in acetone")
