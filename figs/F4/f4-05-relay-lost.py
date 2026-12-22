"""F4, Chapter 5, fig:ske-relay-lost. One round of the relay: the card, the strip with the formula, and the drawing at the end."""

from _f4_skel import COUNT, MARK, page, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
CARD, LAST = molecules.structure("structures/ethanol.yaml"), molecules.structure("structures/dimethyl-ether.yaml")
assert CARD.formula == LAST.formula == "C2H6O"


@figure("f4-05-relay-lost", size=(FULL, 1.25), aspect="auto", kind="structure",
        alt="Three boxes with arrows between them. The card shows a skeleton of two carbons with OH. The strip has only the formula C2H6O. "
            "The last drawing shows two lines that meet at an O.")
def relay_lost(c):
    page(c, FULL, 1.25)
    for x, words in ((0.1, "the card"), (4.95, "the strip"), (9.8, "the drawing")):
        c.rounded_rect(x, 0.75, x + 3.5, 3.05, 0.14, color="muted", width=0.8)
        c.text((x + 1.75, 0.35), rf"\strut {words}", color=MARK)
    skeleton(c, CARD, (1.85, 1.9), bond=0.8)
    c.label((6.7, 1.9), r"\mathrm{C_2H_6O}", pos="center")
    skeleton(c, LAST, (11.55, 1.9), bond=0.8)
    for x, words in ((3.7, "count"), (8.55, "guess")):
        c.arrow((x, 1.9), (x + 1.15, 1.9), color=COUNT, width=1.2)
        c.text((x + 0.57, 2.25), rf"\strut {words}", color=COUNT)
