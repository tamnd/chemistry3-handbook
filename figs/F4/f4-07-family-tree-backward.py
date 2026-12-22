"""F4, Chapter 7, fig:arr-tree. An ester asked back twice: a tree of questions."""

from _f4_arrows import arrow
from _f4_tags import STRUT, page, tint

from chb.figlib import FULL, figure

H = 2.6


@figure("f4-07-family-tree-backward", size=(FULL, H), aspect="auto", kind="map",
        alt="A tree from left to right, with open double arrows. Ethyl acetate comes from acetic acid and ethanol. Acetic acid comes "
            "from ethanol and oxygen. Each ethanol comes from sugar, with yeast. So the tree ends with sugar and air.")
def family_tree_backward(c):
    page(c, FULL, H)

    def box(x, y, words, w, colour=None):
        c.rounded_rect(x, y - 0.34, x + w, y + 0.34, 0.1, width=0.8, fill=tint(colour, 0.84) if colour else "white", color=colour or "muted")
        c.text((x + w / 2, y), STRUT + words, pos="center")

    end = "#B45309"
    ester, acid, alcohol = 3.0, 4.35, 1.3
    box(0.2, ester, "ethyl acetate", 2.35)
    box(4.2, acid, "acetic acid", 2.0)
    box(4.2, alcohol, "ethanol", 2.0)
    box(7.85, 5.15, "oxygen of the air", 2.95, end)
    box(7.85, 3.55, "ethanol", 1.6)
    box(11.1, 3.55, "sugar", 1.9, end)
    box(7.85, alcohol, "sugar", 1.6, end)
    arrow(c, "backward", (2.75, ester), 0.95, "accent")
    c.path([(4.1, acid), (3.95, acid), (3.95, alcohol), (4.1, alcohol)], color="muted", width=0.8)
    arrow(c, "backward", (6.4, acid), 0.95, "accent")
    c.path([(7.75, 5.15), (7.6, 5.15), (7.6, 3.55), (7.75, 3.55)], color="muted", width=0.8)
    arrow(c, "backward", (9.65, 3.55), 1.2, "accent")
    arrow(c, "backward", (6.4, alcohol), 1.2, "accent")
    c.text((10.25, 3.05), STRUT + "yeast", pos="center", color="muted")
    c.text((7.0, 0.8), STRUT + "yeast", pos="center", color="muted")
    for x, words in ((1.35, "wanted"), (5.2, "one step back"), (8.9, "two steps back"), (12.05, "three steps back")):
        c.text((x, 0.25), STRUT + words, pos="center", color="muted")
