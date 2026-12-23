"""A1, Chapter 13, fig:ubg-own-lemon. The four sources of the invented lemon, and four empty fields."""

from _a1_08 import empty
from _a1_13 import END, GLASS, IODINE, REPEATS, STRUT, W, bar, page, total
from chb.figlib import FULL, figure

H, K = 2.35, 1.25
ALL = (("powder", 1.5, IODINE), ("end point", 3.0, END), ("mass", 1.0, GLASS), ("repeats", 2.5, REPEATS))
SUM = total(*(u for _, u, _ in ALL))
assert f"{SUM:.1f}" == "4.3"


@figure("a1-13-lab-own-lemon", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Bars for the invented lemon in percent: powder 1.5, end point 3.0, mass 1.0, repeats 2.5, and the total 4.3. Beside each bar are two empty fields, one for your number and one for where it comes from.")
def lemon(c):
    page(c, FULL, H)
    c.text((1.95, 5.5), STRUT + "invented lemon, in percent", pos="right", color="mutedtext")
    c.text((9.55, 5.5), STRUT + "yours", color="mutedtext")
    c.text((11.95, 5.5), STRUT + "where from?", color="mutedtext")
    for k, (name, u, colour) in enumerate((*ALL, ("together", SUM, "#374151"))):
        y = 4.75 - 0.95 * k - (0.15 if k == 4 else 0)
        bar(c, 1.95, y, K * u, colour, 0.5, f"{u:.1f}", name)
        empty(c, 9.55, y, 1.6, 0.6)
        if k < 4:
            empty(c, 11.95, y, 2.6, 0.6)
    c.segment((0.2, 1.32), (W - 0.15, 1.32), color="muted", width=0.7)
