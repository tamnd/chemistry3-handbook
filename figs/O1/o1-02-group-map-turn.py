"""O1, Chapter 2, fig:drw-group-map. Three molecules in space with a patch of colour behind each group. The moving figure
is interactive/group-map-turn."""

from _o1_02 import KINDS, STRUT, has, model, page, record
from chb.figlib import FULL, figure

H = 2.95
THREE = ((6.2, 5.5, has(record("cholic-acid"), "acid", "alcohol", "alcohol", "alcohol"), 0.5, 0, -80, "cholic acid"),
         (4.4, 2.35, has(record("propranolol"), "alcohol", "amine", "ether"), 0.42, 0, 0, "propranolol"),
         (10.2, 2.35, has(record("vanillin"), "aldehyde", "alcohol", "ether"), 0.42, 0, 0, "vanillin"))


@figure("o1-02-group-map-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three models of balls and sticks. Cholic acid is a long frame of four rings; its three OH groups lie on one side, and the acid is "
            "at the end of a short chain. Propranolol has two flat rings and a chain with ether, alcohol and amine. Vanillin is one flat "
            "ring with aldehyde, alcohol and ether.")
def group_map_turn(c):
    page(c, FULL, H)
    for x, y, mol, scale, turn, tilt, name in THREE:
        model(c, mol, (x, y), scale, turn, tilt)
        c.text((x, y - 1.6) if y < 3 else (12.1, 5.6), STRUT + name)
    x = 1.4
    for k in ("acid", "alcohol", "ether", "amine", "aldehyde"):
        c.circle((x, 0.25), 0.14, n=24, fill=KINDS[k].colour, color=None)
        c.text((x + 0.25, 0.25), STRUT + KINDS[k].name, pos="right", color=KINDS[k].colour, gap=0)
        x += 2.3
