"""S15, Chapter 9, fig:mlr-check-concentration. Three measuring flasks with their moles and their volumes."""

from _s15 import page
from _s15_09 import flask, words

from chb.figlib import FULL, figure

FLASKS = [("A", "0.10", "250 mL", 0.25, 2.3), ("B", "0.30", "1.00 L", 1.0, 6.67), ("C", "0.050", "100 mL", 0.1, 11.05)]
assert [round(float(n) / v, 2) for _, n, _, v, _ in FLASKS] == [0.40, 0.30, 0.50]


@figure("s15-09-check-concentration", size=(FULL, 2.3), kind="drawing",
        alt="Three measuring flasks, filled up to the ring. " + " ".join(f"Flask {n}: {m} mol in {t}." for n, m, t, _, _ in FLASKS))
def f(c):
    page(c, FULL, 2.3)
    for name, moles, volume, litres, x in FLASKS:
        h = 3.9 * litres ** (1 / 3)               # a flask with a tenth of the volume is not a tenth as high
        flask(c, x, 1.55, h)
        words(c, x - 1.55, 2.2, name, size="large")
        words(c, x, 1.02, [f"{moles} mol", f"in {volume}"])
