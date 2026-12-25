"""P7, Chapter 11, fig:imp-check-two-waves. Three pairs of waves for a question."""

from _p7 import page
from _p7_11 import CURRENT, STRUT, VOLTAGE, swing

from chb.figlib import FULL, figure

CASES = (("A", 0.125), ("B", 0.0), ("C", 0.25))


@figure("p7-11-check-two-waves", size=(FULL, 1.6), kind="graph",
        alt="Three pairs of waves in time. A: the broken current is an eighth of a swing ahead of the solid voltage. B: both reach their tops together. C: the current is a quarter of a swing ahead.")
def check(c):
    page(c, FULL, 1.6)
    for k, (name, ahead) in enumerate(CASES):
        x = 0.4 + 4.45 * k
        c.arrow((x, 2.1), (x + 3.95, 2.1), width=0.7)
        swing(c, x, x + 3.7, 2.1, 1.15, start=-0.3, turns=1.7, color=VOLTAGE)
        swing(c, x, x + 3.7, 2.1, 0.8, ahead=ahead, start=-0.3, turns=1.7, color=CURRENT, dash="dashed", width=1.1)
        c.text((x + 1.85, 0.45), STRUT + r"\textbf{" + name + "}")
