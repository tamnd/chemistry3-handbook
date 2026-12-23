"""A1, Chapter 14, fig:qua-check-charts. Four charts of ten days for the check. The numbers are invented."""

from _a1_14 import Chart, page, words

from chb.figlib import FULL, figure

CHARTS = {"A": (0.2, -0.1, 0.3, 0.0, -0.3, 0.1, -0.2, 0.2, 0.0, -0.1), "B": (0.9, -1.3, 0.2, 1.6, -0.6, -1.9, 0.5, 1.1, -0.4, 0.3), "C": (-0.7, 1.2, 0.1, -1.4, 0.8, -0.2, 1.5, -0.9, 0.4, -3.6),
          "D": (-1.6, -1.2, -0.9, -0.5, 0.0, 0.4, 0.9, 1.3, 1.9, 2.4)}
assert [k for k, v in CHARTS.items() if max(map(abs, v)) > 3] == ["C"]


@figure("a1-14-check-read-the-chart", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four charts. A: ten points very close to the middle. B: ten points that go up and down within two standard deviations. C: nine points like those and the tenth below the lower limit. D: ten points that "
            "rise from day to day, from below the middle to above the upper dotted line.")
def four(c):
    page(c, FULL, 2.6)
    for k, (name, values) in enumerate(CHARTS.items()):
        x, y = 0.75 + 6.7 * (k % 2), 3.4 - 3.2 * (k // 2)
        Chart(c, (x, y, x + 5.85, y + 3.0), 10).points(values, r=0.09, mark=False)
        words(c, (x - 0.35, y + 1.5), r"\textbf{" + name + "}")
