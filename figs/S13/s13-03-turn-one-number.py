"""S13, Chapter 3, fig:zed-turn-one-number. One number of a carbon atom changes, and two stay."""

from _s13 import PROTON, page
from _s13_03 import row

from chb.figlib import FULL, figure


@figure("s13-03-turn-one-number", size=(FULL, 3.1), kind="particles",
        alt=("On the left is a carbon atom with 6 protons, 6 neutrons and 6 electrons. Three arrows lead to the right. One more "
             "proton gives 7, 6, 6: an ion of nitrogen, a new name. One more neutron gives 6, 7, 6: carbon-13, still carbon. One "
             "more electron gives 6, 6, 7: an ion of carbon with the charge minus 1, still carbon."))
def turn(c):
    page(c, FULL, 3.1)

    def one(x, y, p, n, e):
        for k, (kind, many) in enumerate((("p", p), ("n", n), ("e", e))):
            row(c, kind, many, x, y + 0.42 - 0.42 * k, step=0.34, r=0.14)

    c.rounded_rect(0.2, 2.75, 3.3, 5.75, 0.12, color="muted", width=0.9)
    c.text((1.75, 5.35), r"\textbf{carbon}", pos="center")
    one(0.75, 4.25, 6, 6, 6)
    c.text((1.75, 3.1), "charge 0", pos="center", size="footnotesize", color="mutedtext")
    ends = ((6.5, "p", (7, 6, 6), "nitrogen", "charge +1", PROTON), (4.05, "n", (6, 7, 6), "carbon", "charge 0", "#6B7280"),
            (1.6, "e", (6, 6, 7), "carbon", "charge −1", "#6B7280"))
    for y, kind, counts, name, charge, colour in ends:
        c.arrow((3.5, 4.25 + 0.3 * (y - 4.05)), (6.35, y), color=colour, width=1.1)
        c.rounded_rect(6.5, y - 0.95, 13.1, y + 0.95, 0.12, color=colour, width=1.5 if kind == "p" else 0.9)
        one(6.9, y, *counts)
        c.text((9.75, y + 0.3), rf"\textbf{{{name}}}", pos="right", gap=0)
        c.text((9.75, y - 0.3), charge, pos="right", gap=0, size="footnotesize", color="mutedtext")
    c.text((4.4, 6.35), "+1 proton", pos="center", size="footnotesize")
    c.text((4.95, 4.4), "+1 neutron", pos="center", size="footnotesize")
    c.text((4.4, 1.75), "+1 electron", pos="center", size="footnotesize")
    c.text((12.3, 6.8), "a new", pos="center", size="footnotesize", color=PROTON)
    c.text((12.3, 6.35), "name", pos="center", size="footnotesize", color=PROTON)
