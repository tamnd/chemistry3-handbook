"""A2, Chapter 1, fig:clu-four-esters. Four of the 122 molecules with the formula C4H8O2, for exr:clu-three-clues."""

from _a2 import page
from _a2_01 import draw
from _a2_evidence import card

from chb.figlib import FULL, figure, molecules

H = 1.15
FOUR = (("ethyl-acetate", "ethyl ethanoate"), ("methyl-propanoate", "methyl propanoate"), ("propyl-methanoate", "propyl methanoate"), ("1-4-dioxane", "1,4-dioxane"))
for _r, _ in FOUR:
    assert molecules.structure(f"structures/{_r}.yaml").counts == {"C": 4, "H": 8, "O": 2}


@figure("a2-01-problem-four-of-c4h8o2", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four cards with skeletal formulas and names: ethyl ethanoate, methyl propanoate, propyl methanoate, and 1,4-dioxane, a ring of six with two oxygen atoms opposite each other.")
def four(c):
    page(c, FULL, H)
    for k, (r, name) in enumerate(FOUR):
        x, y = 1.74 + 3.32 * k, 1.46
        card(c, x, y, 3.2, 2.75, name)
        draw(c, r, x, y + 0.3, bond=0.58)
