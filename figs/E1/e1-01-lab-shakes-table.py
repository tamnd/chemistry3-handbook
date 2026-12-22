"""E1, Chapter 1, fig:soa-shakes-table. Nine invented runs of the home lab, and the soap that the calcium took."""

from _e1 import MINUS, page
from _e1_01 import SCUM, STRUT

from chb.figlib import figure
from chb.figlib import physics as pl

RUNS = (("soft water", (2, 2, 3)), ("tap water", (17, 18, 17)), ("tap water with washing soda", (2, 3, 3)))
MEAN = [sum(r) / len(r) for _, r in RUNS]
PORTION = 5.0 / 306.47 / 2 * 100.09 / 0.050            # mg of calcium carbonate in a litre for 5 mg of soap in 50 mL
assert round(PORTION, 1) == 16.3 and round((MEAN[1] - MEAN[0]) * PORTION) == 245


@figure("e1-01-lab-shakes-table", size=(4.77, 2.2), kind="graph",
        alt="Three rows of dots over an axis of portions from 0 to 20. Soft water has its three runs at 2, 2 and 3. Tap water has them at 17, 17 and 18. Tap "
            "water with washing soda has them at 2, 3 and 3. An arrow from the mean of the first row to the mean of the second is 15 portions long.")
def shakes_table(c):
    page(c, 4.77, 2.2)
    f = pl.Frame(c, (0, 20), (0, 3), box=(0.6, 1.2, 11.6, 5.3))
    f.axes("", "", xticks=[0, 5, 10, 15, 20], yticks=[])
    for k, (name, runs) in enumerate(RUNS):
        y = 2.45 - k
        c.segment(f(0, y), f(20, y), color="muted", width=0.5)
        for n in sorted(set(runs)):
            for j in range(runs.count(n)):
                p = f(n, y)
                c.circle((p[0], p[1] + 0.27 * j), 0.12, color="ink", width=0.7, fill=MINUS if k != 1 else SCUM)
        left = k != 1
        c.text((f(4.0 if left else 15.8, y)[0], f(0, y)[1] + 0.3), STRUT + name, pos="right" if left else "left", gap=0)
    y = f(0, 1.95)[1]
    c.arrow((f(MEAN[0], 0)[0], y), (f(MEAN[1], 0)[0], y), color="ink", width=1.0)
    c.text((f(9.8, 0)[0], y + 0.27), STRUT + "15 portions for the calcium")
    c.text((6.1, 0.35), STRUT + "portions of soap until the foam stays")
