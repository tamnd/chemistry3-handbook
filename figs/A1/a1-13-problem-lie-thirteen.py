"""A1, Chapter 13, fig:ubg-problem-lie. The last page of a report on the hardness of a water, with one lie in it."""

from _a1_13 import STRUT, page, sheet
from chb.figlib import FULL, figure

H = 2.55
LINES = (("glass", "0.20 %"), ("standard", "0.50 %"), ("end point", "0.90 %"), ("repeats", "0.30 %"))
assert f"{sum((0.20, 0.50, 0.90, 0.30)) / 4:.3f}" == "0.475"        # the writer took the mean


@figure("a1-13-problem-lie-thirteen", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A page of a report. Glass 0.20 percent, standard 0.50, end point 0.90, repeats 0.30, together 0.48 percent. Result: hardness 2.40 plus or minus 0.02 mmol/L, k is 2.")
def lie(c):
    page(c, FULL, H)
    a, b = 2.7, 10.8
    sheet(c, a, 0.15, b, 6.3)
    c.text(((a + b) / 2, 5.85), STRUT + "Hardness of a water: the budget")
    c.segment((a + 0.5, 5.45), (b - 0.5, 5.45), color="muted", width=0.9)
    for k, (name, u) in enumerate((*LINES, ("together", "0.48 %"))):
        y = 5.05 - 0.62 * k - (0.12 if k == 4 else 0)
        c.text((a + 0.6, y), STRUT + name, pos="right")
        c.text((b - 0.6, y), STRUT + u.replace("%", r"\%"), pos="left")
    for y in (2.82, 2.0):
        c.segment((a + 0.5, y), (b - 0.5, y), color="muted", width=0.7)
    c.text(((a + b) / 2, 1.4), r"$2.40 \pm 0.02\ \mathrm{mmol/L}$")
    c.text(((a + b) / 2, 0.75), r"$k = 2$")
