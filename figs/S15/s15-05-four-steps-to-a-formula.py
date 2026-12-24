"""S15, Chapter 5, fig:pct-four-steps-to-a-formula. A map with four steps, and the numbers of dish A under each place."""

from _s15 import MARK, box, link, page
from _s15_05 import WALL, slip_of, words

from chb.figlib import FULL, figure

A = [(s, float(p)) for s, p in slip_of({"C": 1, "H": 2, "O": 1})]
MOLES = [p / WALL[s] for s, p in A]
LEAST = min(MOLES)
assert [f"{m:.2f}" for m in MOLES] == ["3.33", "6.65", "3.33"] and [f"{m / LEAST:.2f}" for m in MOLES] == ["1.00", "2.00", "1.00"]
STEPS = (("1", ["take", "100 g"]), ("2", ["divide by the", "mass on the tile"]), ("3", ["divide by the", "smallest"]), ("4", ["look for", "whole numbers"]))


@figure("s15-05-four-steps-to-a-formula", size=(FULL, 1.9), kind="map",
        alt="Five places in a row with four arrows: slip, grams, moles, ratio, formula. Step 1, take 100 g. Step 2, divide by the mass on the tile. Step 3, divide by the smallest. Step 4, look for whole numbers. "
            "For dish A: C 40.0, H 6.7, O 53.3; then 3.33, 6.65, 3.33 mol; then 1.00, 2.00, 1.00; then CH2O.")
def f(c):
    page(c, FULL, 1.9)
    X = [1.1 + 2.78 * k for k in range(5)]
    at = [box(c, x, 2.45, 1.7, 0.75, t, colour=MARK if k in (0, 4) else "#6B7280", strong=k in (0, 4)) for k, (x, t) in enumerate(zip(X, ("slip", "grams", "moles", "ratio", "formula"), strict=True))]
    for k, (n, lines) in enumerate(STEPS):
        link(c, at[k], at[k + 1])
        m = (X[k] + X[k + 1]) / 2
        c.circle((m, 4.45), 0.22, color=MARK, width=0.9, fill="white")
        c.text((m, 4.45), n, color=MARK)
        words(c, m, 3.95, lines)
    rows = ([rf"{p:.1f}\,\%" for _, p in A], [f"{p:.1f} g" for _, p in A], [f"{m:.2f} mol" for m in MOLES], [f"{m / LEAST:.2f}" for m in MOLES])
    for x, cells in zip(X, rows, strict=False):
        words(c, x, 1.55, [f"{s}: {t}" for (s, _), t in zip(A, cells, strict=True)], step=0.5)
    c.label((X[4], 1.05), r"\mathrm{CH_2O}", pos="center", size="large")
