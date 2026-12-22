"""F3, Chapter 1, fig:val-ten-digits. One step cut into ten pieces, with the distance of each piece from the display."""

from _f3_01 import MEAN, READ, math, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MIDDLES = [7.55 + 0.1 * k for k in range(10)]
SQUARES = [(m - 8) ** 2 for m in MIDDLES]
assert [f"{q:.4f}" for q in SQUARES[:5]] == ["0.2025", "0.1225", "0.0625", "0.0225", "0.0025"]
assert f"{sum(SQUARES[:5]):.4f}" == "0.4125" and f"{sum(SQUARES) / 10:.4f}" == "0.0825"
assert f"{math.sqrt(sum(SQUARES) / 10):.3f}" == "0.287"
assert all(abs(sum(((j - (K + 1) / 2) / K) ** 2 for j in range(1, K + 1)) / K - (1 - 1 / K**2) / 12) < 1e-12 for K in (2, 10, 100))


@figure("f3-01-ten-digits", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Ten bars over the masses from 7.5 to 8.5 grams. The outer two are 0.45 grams high, and the inner two 0.05. Over the bars "
            "stand the squares, from 0.2025 at both ends to 0.0025 in the middle. A short dashed line at 0.29 grams marks the root of the "
            "mean square.")
def ten_digits(c):
    f = ph.Frame(c, (7.46, 8.5), (0, 0.55))
    f.axes("", "", xticks=(7.5, 7.75, 8, 8.25, 8.5), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), grid=False, over=(0, 0))
    for m, q in zip(MIDDLES, SQUARES, strict=True):
        h = abs(m - 8)
        c.polygon([f(m - 0.05, 0), f(m + 0.05, 0), f(m + 0.05, h), f(m - 0.05, h)], color=READ, width=0.8, fill=tint(READ, 0.65))
        c.text(f(m, h + 0.03), f"{q:.4f}", pos="center", size="footnotesize")
    c.segment(f(7.82, 0.2872), f(8.18, 0.2872), color=MEAN, width=1.1, dash="dashed")
    c.text(f(8.0, 0.325), "0.29 g", pos="center", color=MEAN)
    c.text(f(7.46, 0.59), "Distance from the display (g)", pos="right", gap=0)
    c.text(f(8, -0.1), "Mass (g)", pos="center")
