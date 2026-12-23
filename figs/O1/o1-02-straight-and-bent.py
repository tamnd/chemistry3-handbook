"""O1, Chapter 2, fig:drw-straight-and-bent. Two chains of 18 carbon atoms, each in the smallest box that holds it."""

from _o1_02 import STRUT, moved, page, record, skeleton, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.35
TWO = (("stearic-acid", 0, 4.95, "stearic acid", "69 °C"), ("oleic-acid", 30, 2.0, "oleic acid", "16 °C"))


@figure("o1-02-straight-and-bent", size=(FULL, H), aspect="auto", kind="structure",
        alt="Stearic acid is a straight zigzag of 18 carbon atoms in a long flat box. Oleic acid has a double bond in the middle and a bend; its "
            "box is a little shorter and more than two times as high. They melt at 69 and at 16 degrees Celsius.")
def straight_and_bent(c):
    page(c, FULL, H)
    room = []
    for file, turn, y, name, melts in TWO:
        mol = moved(record(file), turn)
        assert sum(a.symbol == "C" for a in mol.atoms) == 18
        b = skeleton(c, mol, (5.0, y), bond=0.57).box
        room.append((b[2] - b[0]) * (b[3] - b[1]))
        c.rounded_rect(b[0] - 0.12, b[1] - 0.12, b[2] + 0.12, b[3] + 0.12, 0.08, fill=tint("#B45309", 0.88), color="#B45309", width=0.7, layer=FILL)
        c.text((10.2, y + 0.25), STRUT + name, pos="right", gap=0)
        c.text((10.2, y - 0.25), STRUT + "melts at " + melts, pos="right", gap=0, color="mutedtext")
    assert 2.0 < room[1] / room[0] < 2.6, room
