"""P7, Chapter 2, fig:sit-parts-nobody-separates. Measured, agreed, and known only through a model."""

from _p7 import STRUT, page, tint

from chb.figlib import FULL, figure

COLUMNS = (("a meter gives", ["the voltage of", "a cell"], ["how much one", "step changes"], "solid", 1.4),
           ("people agree on", ["the zero at", "hydrogen"], ["half of a cell", "as a table entry"], "solid", 0.7),
           ("only a model gives", ["the height of", "one step"], ["the border of", "two waters"], "dashed", 0.9))


@figure("p7-02-parts-nobody-separates", size=(FULL, 1.9), kind="map",
        alt="Three columns of boxes. A meter gives: the voltage of a cell, how much one step changes. People agree on: the zero at "
            "hydrogen, half of a cell as a table entry. Only a model gives, in dashed frames: the height of one step, the border "
            "of two waters.")
def three(c):
    page(c, FULL, 1.9)
    for k, (head, one, two, dash, width) in enumerate(COLUMNS):
        x0, x1 = 0.25 + 4.42 * k, 4.35 + 4.42 * k
        c.text(((x0 + x1) / 2, 4.3), STRUT + head)
        for y, lines in ((2.95, one), (1.05, two)):
            c.rounded_rect(x0, y - 0.7, x1, y + 0.7, 0.12, width=width, dash=dash, color="ink", fill=tint("#6B7280", 0.92))
            c.text(((x0 + x1) / 2, y + 0.23), STRUT + lines[0])
            c.text(((x0 + x1) / 2, y - 0.23), STRUT + lines[1])
