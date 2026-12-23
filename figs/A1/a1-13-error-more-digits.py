"""A1, Chapter 13, fig:ubg-error-digits. A display with seven digits, and the bar of the same result."""

from _a1_13 import PRODUCT, STRUT, WRONG, W, graph, page, whisker
from chb.figlib import FULL, figure

H = 1.8


@figure("a1-13-error-more-digits", size=(FULL, H), aspect="auto", kind="graph",
        alt="On the left a display with 496.0387 mg. On the right an axis from 484 to 508 mg with a bar from 488 to 504. The digits behind the point are far smaller than the dot in the middle of the bar.")
def digits(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 1.5, 4.6, 3.1, 0.15, fill="#D5D9DE", color="#6B7280", width=1.1)
    c.rounded_rect(0.45, 1.8, 4.35, 2.8, 0.08, fill="#EEF6E8", color="#6B7280", width=0.8)
    c.text((2.4, 2.3), r"$\mathbf{496.0387}\ \mathrm{mg}$")
    c.text((2.4, 3.6), STRUT + "what the display says", color="mutedtext")
    f = graph(c, (484, 508), (0, 2), (5.4, 1.15, W - 0.4, 3.35), "mg", "", range(484, 509, 4), [], None, [], grid=False)
    whisker(c, f(488, 0.9), f(504, 0.9), PRODUCT, 3.2, 0.2)
    c.text(f(496, 0.9), STRUT + r"496 $\pm$ 8", pos="above", gap=7)
    c.text((f(496, 0)[0], 3.75), STRUT + "what the laboratory knows", color="mutedtext")
    c.text((2.4, 0.95), STRUT + "the last four digits: 0.04 mg", color=WRONG, size="footnotesize")
