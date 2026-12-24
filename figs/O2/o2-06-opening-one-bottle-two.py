"""O2, Chapter 6, fig:alp-opening. One bottle of pentane-2,4-dione, and the two forms that an instrument finds in it."""

from _o2 import both, page
from _o2_01 import say
from _o2_06 import DIONE, ENOL_INK, KETO_INK, RING, bottle, forms, panel

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-06-opening-one-bottle-two", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A bottle with a clear liquid and the label C5H8O2. A line leads from it to two fields. In the first field stands the enol form with a ring, 85 of 100 molecules: its marked H atom is on oxygen. "
            "In the second field stands the keto form, 15 of 100: its marked H atom is on the carbon atom in the middle.")
def opening(c):
    page(c, FULL, H)
    bottle(c, 0.25, 0.5, 2.6, 4.7)
    c.rounded_rect(0.5, 0.75, 2.6, 2.6, 0.05, color="muted", width=0.7, fill="white")
    say(c, 1.55, 2.3, "pentane-")
    say(c, 1.55, 1.85, "2,4-dione")
    c.label((1.55, 1.2), "\\mathrm{C_5H_8O_2}", pos="center")
    for y in (4.6,):
        c.path([(2.95, 3.1), (3.3, 3.1), (3.3, y), (3.6, y)] if y > 3 else [(3.3, 3.1), (3.3, y), (3.6, y)], color="muted", width=0.8)
    panel(c, 3.6, 0.15, 8.1, 5.7)
    panel(c, 9.0, 0.15, 13.4, 5.7)
    forms(c, RING, 5.85, 3.55, 0.8, 4)
    forms(c, DIONE, 11.2, 3.55, 0.8, 5)
    say(c, 5.85, 5.25, r"\textbf{enol form}", ENOL_INK)
    say(c, 11.2, 5.25, r"\textbf{keto form}", KETO_INK)
    for x, n, ink in ((3.85, 85, ENOL_INK), (9.2, 15, KETO_INK)):
        c.rounded_rect(x, 1.05, x + 4.0, 1.35, 0.04, color=ink, width=0.7, fill="white")
        c.rounded_rect(x, 1.05, x + 4.0 * n / 100, 1.35, 0.04, color=ink, width=0.7, fill=ink)
        say(c, x + 2.0, 0.62, f"{n} of 100 molecules")
    both(c, (8.22, 3.55), 0.66)
