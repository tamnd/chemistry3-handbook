"""B1, Chapter 8, fig:mmk-scheme. E and S come together to ES; ES falls apart again or gives P."""

from _b1 import page
from _b1_08 import enzyme, guest, say
from chb.figlib import FULL, figure


@figure("b1-08-scheme-of-four", size=(FULL, 1.75), kind="mechanism",
        alt="An empty enzyme E and a substrate S on the left, the full enzyme ES in the middle, an empty enzyme E and two products P on the right. An arrow with k 1 leads from left to the middle and one "
            "with k minus 1 back. One arrow with k cat leads from the middle to the right, and none back.")
def draw(c):
    page(c, FULL, 1.75)
    y, r = 2.45, 0.85
    enzyme(c, 1.3, y, r, 0)
    guest(c, 3.1, y, r, "S", 0)
    enzyme(c, 6.75, y, r, 0, "S", k=0.42)
    enzyme(c, 10.3, y, r, 0)
    guest(c, 11.85, y + 0.42, r, "G", 0)
    guest(c, 12.35, y - 0.4, r, "F", 20)
    c.arrow((3.85, y + 0.16), (5.65, y + 0.16), width=1.4)
    c.arrow((5.65, y - 0.16), (3.85, y - 0.16), width=1.4)
    c.arrow((7.85, y), (9.2, y), width=1.4)
    c.text((4.75, y + 0.16), r"$k_1$", pos="above", gap=4)
    c.text((4.75, y - 0.16), r"$k_{-1}$", pos="below", gap=4)
    c.text((8.5, y), r"$k_\mathrm{cat}$", pos="above", gap=4)
    for x, word, below in ((1.3, "E", "empty"), (3.1, "S", "substrate"), (6.75, "ES", "full"), (10.3, "E", "empty again"), (12.1, "P", "product")):
        say(c, (x, 1.15), word, "center")
        c.text((x, 0.68), r"\strut " + below, color="mutedtext")
