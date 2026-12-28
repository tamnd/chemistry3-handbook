"""T3, Chapter 11, fig:fpr-month. The mass of the bags for one month of shopping, one trip each."""

from _t3 import MASS, page, says, words
from _t3_11 import COUNT, MONTH, PAPER, bar

from chb.figlib import figure


@figure("t3-11-bags-for-a-month", size=(5.3, 2.7), kind="graph", aspect="auto",
        alt="Five lying bars for the mass of the bags of one month: thin plastic 0.67 kilograms, 82 bags. Paper 3.59 kilograms, 65 bags. Thick plastic 2.12 kilograms, 61 bags. Woven plastic 7.66 kilograms, 66 bags. Cotton 8.35 kilograms, 46 bags.")
def fig(c):
    page(c, 5.3, 2.7)
    x0, k = 3.0, 0.82
    for i, (name, g) in enumerate(MONTH.items()):
        y = 5.55 - 0.98 * i
        bar(c, x0, y, g / 1000 * k, 0.6, PAPER if name in ("cotton", "paper") else MASS, hatch=name in ("cotton", "paper"))
        words(c, x0 - 0.15, y + 0.3, name, pos="left")
        words(c, x0 + g / 1000 * k + 0.1, y + 0.3, f"{g / 1000:.2f} kg, {COUNT[name]:.0f} bags", pos="right")
    c.segment((x0, 1.35), (x0, 6.35), width=1.0)
    says(c, 13.2, 0.4, "computed from masses and counts in a report of 2011")
