"""S15, Chapter 5, fig:pct-problem-two-slips. Two slips of gases with nitrogen and oxygen, and four formulas."""

from _s15 import box, page
from _s15_05 import slip, slip_of

from chb.figlib import FULL, figure

ONE, TWO = slip_of({"N": 1, "O": 1}), slip_of({"N": 1, "O": 2})
assert [p for _, p in ONE + TWO] == ["46.7", "53.3", "30.4", "69.6"]


@figure("s15-05-problem-two-slips", size=(FULL, 1.45), kind="drawing",
        alt="Slip 1: N 46.7, O 53.3 percent. Slip 2: N 30.4, O 69.6 percent. Four formulas under them: N2O, NO, NO2 and N2O5.")
def f(c):
    page(c, FULL, 1.45)
    slip(c, 4.0, 3.5, ONE, w=2.8, head="slip 1")
    slip(c, 9.3, 3.5, TWO, w=2.8, head="slip 2")
    for x, t in zip((2.0, 5.1, 8.2, 11.3), ("N_2O", "NO", "NO_2", "N_2O_5"), strict=True):
        box(c, x, 0.6, 1.9, 0.75, rf"\mathrm{{{t}}}", math_label=True)
