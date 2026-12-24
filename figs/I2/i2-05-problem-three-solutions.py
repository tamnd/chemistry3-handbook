"""I2, Chapter 5, fig:hue-three-solutions. Three measured spectra without their colours, for a problem."""

import numpy as np
from _i2_05 import GREY, page, panel, solution
from chb.figlib import FULL, figure

ORDER = ("cobalt", "chromate", "copper")


@figure("i2-05-problem-three-solutions", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="Three measured spectra from 350 to 750 nm, each drawn to its own height. 1: one hill with its top at 510 nm. 2: a high hill at 375 nm that has nearly ended at 500 nm. 3: nearly nothing up to 600 nm, "
            "then a rise up to the end of the axis at 750 nm.")
def problem_three_solutions(c):
    page(c, FULL, 2.2)
    for k, name in enumerate(ORDER):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.3, 5.5, str(k + 1), bold=True)
        x = lambda nm, x0=x0: x0 + 0.4 + 3.5 * (nm - 350) / 400
        w, a = solution(name)
        keep = (w >= 350) & (w <= 750)
        w, a = w[keep], a[keep] / a[keep].max()
        pts = [(x(u), 1.6 + 2.9 * float(v)) for u, v in zip(w, a, strict=True)]
        c.polygon([(pts[0][0], 1.6), *pts, (pts[-1][0], 1.6)], fill="#E2E8F0", color=None, width=0)
        c.path(pts, color=GREY, width=1.8)
        c.segment((x(350), 1.6), (x(750), 1.6), width=1.0)
        for nm in (400, 500, 600, 700):
            c.segment((x(nm), 1.6), (x(nm), 1.48), width=0.9)
            c.text((x(nm), 1.15), r"\strut " + str(nm), gap=0)
        c.text((x0 + 2.15, 0.52), r"\strut wavelength in nm", gap=0, color="muted")
        assert np.all(a >= -0.01)
