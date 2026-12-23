"""P4, Chapter 3, fig:hon-within-and-between. The 13 runs of 1921 as distances from the mean of their temperature."""

from _p4_03 import FORMED, FULL, USED, frame, np, page

from chb.figlib import figure

RUNS = {65: (0.293, 0.290), 55: (0.0909, 0.0892), 45: (0.0309, 0.0293, 0.0294), 35: (0.00754, 0.00883, 0.00789),
        25: (0.00193, 0.00201, 0.00214)}               # 1/min, Table 6 of the paper; 0.00201 is printed there as 0.00801
OFF = {t: 100 * (np.array(k) / np.mean(k) - 1) for t, k in RUNS.items()}
POOLED = (sum(float((d ** 2).sum()) for d in OFF.values()) / 8) ** 0.5
assert f"{POOLED:.1f}" == "5.1" and sum(len(k) for k in RUNS.values()) == 13


@figure("p4-03-within-and-between", size=(FULL, 2.4), kind="graph",
        alt="Percent from the mean of the group for thirteen runs at 65, 55, 45, 35 and 25 °C. The two runs at 65 and the two at 55 °C lie within 1 "
            "percent of zero, those at 45 °C between minus 2 and plus 3, those at 35 °C between minus 7 and plus 9, those at 25 °C between minus 5 and "
            "plus 6. The bars of 0.3 percent are hardly larger than the dots.")
def runs(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 5), (-11, 11), (1.3, 0.95, 12.6, 5.2))
    f.axes("", "", "", "", xticks=(), yticks=(-10, -5, 0, 5, 10), over=(0.1, 0.25))
    c.segment(f(0, 0), f(5, 0), width=0.8)
    for i, (t, d) in enumerate(OFF.items()):
        if i:
            c.segment(f(i, -11), f(i, 11), color="light", width=0.6)
        c.text((f(i + 0.5, 0)[0], 0.55), f"{t} °C", pos="center")
        xs = [i + 0.5 + 0.2 * (j - (len(d) - 1) / 2) for j in range(len(d))]
        f.errorbars(xs, d, yerr=0.3, color=USED, r=1.6)
        for x, v in zip(xs, d, strict=True):
            c.segment(f(x, 0), f(x, v), color=FORMED, width=0.5)
    c.text((1.5, 5.6), "percent from the mean of the group", pos="right", gap=0, color="muted")
