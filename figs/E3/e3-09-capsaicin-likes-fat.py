"""E3, Chapter 9, fig:nos-capsaicin. Capsaicin with its head, its amide and its tail."""

from _e3_09 import FAT, FULL, HOT, NERVE, figure, molecules, page, tint, words
from chb.figlib import BACK


@figure("e3-09-capsaicin-likes-fat", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="The structure of capsaicin. At the right a ring with an OH and an OCH3 group on a red field, in the middle an amide on a green "
            "field, at the left a zigzag chain with one double bond and a fork at its end on a yellow field.")
def capsaicin(c):
    page(c, FULL, 2.15)
    mol = molecules.structure("structures/capsaicin.yaml")
    x0, y0, b = 6.75, 2.35, 0.8
    first = mol.xy[0]
    d = molecules.skeletal(c, mol, at=(x0 + b * first[0], y0 + b * first[1]), bond=b)
    at = d.at
    assert mol.atoms[9].symbol == "C" and mol.atoms[10].symbol == "O" and mol.atoms[11].symbol == "N"
    middle = (at[9][0] + at[11][0]) / 2
    left, right = at[8][0] + 0.25, at[12][0] - 0.25
    for a, z, color, name in ((0.15, left, FAT, "a tail that likes fat"), (left + 0.12, right - 0.12, NERVE, "an amide"), (right, 13.3, HOT, "a head like vanillin")):
        c.rounded_rect(a, 0.7, z, 5.1, 0.15, fill=tint(color, 0.88), color=None, layer=BACK)
        words(c, middle if name == "an amide" else (a + z) / 2, 0.3, name, color=color)
