"""S15, Chapter 9, fig:mlr-solution-windows. The four windows of the problem in the order of their dots."""

from _s15 import page
from _s15_09 import window, words

from chb.figlib import FULL, figure

COUNTS = {"1": 9, "2": 18, "3": 4, "4": 10}
ORDER = sorted(COUNTS, key=lambda k: -COUNTS[k])
assert ORDER == ["2", "4", "1", "3"]


@figure("s15-09-solution-windows", size=(FULL, 1.7), kind="particles",
        alt="The windows in the order of their dots: " + ", ".join(f"glass {k} with {COUNTS[k]}" for k in ORDER) + ".")
def f(c):
    page(c, FULL, 1.7)
    for i, name in enumerate(ORDER):
        x = 0.4 + 3.27 * i
        window(c, x, 1.15, 2.75, COUNTS[name], 40 + int(name))
        words(c, x + 1.375, 0.75, [f"glass {name}", f"{COUNTS[name]} dots"], step=0.44)
