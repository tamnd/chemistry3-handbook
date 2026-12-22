"""F3, Chapter 9, fig:fit-residuals-four-shapes. Four shapes of residuals, simulated: good, bow, fan, rogue."""

import numpy as np
from _f3_09 import REST, dots, fit, frame, near, tint

from chb.figlib import FULL, figure

rng = np.random.default_rng(4)
X = [k + 0.5 for k in range(20)]
E = rng.normal(0, 1, 20)
SETS = [("no order", E), ("a bow", 0.55 * E + [3.0 - 0.09 * (x - 10) ** 2 for x in X]), ("a fan", [0.16 * x * e for x, e in zip(X, E, strict=True)]),
        ("a rogue", [0.6 * e + (5.5 if k == 13 else 0) for k, e in enumerate(E)])]
RESTS = [fit(X, [round(float(v), 9) for v in y]).d for _, y in SETS]
assert all(near(sum(d), 0, 6) and near(sum(x * e for x, e in zip(X, d, strict=True)), 0, 5) for d in RESTS)      # two exact sums


@figure("f3-09-residuals-four-shapes", size=(FULL, 1.75), panels=4, cols=4, kind="graph",
        alt="Four simulated graphs of residuals. The first has points on both sides of zero in no order. In the second they form a "
            "bow, low at the ends and high in the middle. In the third they spread out to the right like a fan. In the "
            "fourth one point stands far above all others.")
def four_shapes(*cs):
    for c, (name, _), d in zip(cs, SETS, RESTS, strict=True):
        f = frame(c, (0, 20), (-6, 6), (0, 0, 3.0, 2.9), x="", y="d", xticks=(), yticks=(), grid=False, xat=0)
        if name == "a fan":
            c.polygon([f(0, 0), f(20, 5), f(20, -5)], fill=tint(REST, 0.8), color=tint(REST, 0.8), width=0.2)
        dots(f, X, d, r=1.7, color=REST)
        c.caption = name
