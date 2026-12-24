"""B1, Chapter 6, fig:hbn-error-rust. Oxygen that sits down and leaves, and iron that loses electrons."""

from _b1 import page
from _b1_06 import BRIGHT, IRON, side, words
from chb.figlib import FULL, figure

H = 2.75


def molecule(c, x, y):
    c.segment((x - 0.2, y), (x + 0.2, y), color="ink", width=1.8)
    for s in (-1, 1):
        c.circle((x + 0.21 * s, y), 0.17, fill=BRIGHT, color="white", width=0.6)


@figure("b1-06-error-rust", size=(FULL, H), kind="mechanism",
        alt="Above: a haem with iron(II) and an oxygen molecule, a double arrow, and the haem with the molecule on its iron, still able to give it back. Below: four atoms of iron metal and three oxygen molecules, a single arrow with electrons that go over, and four iron(III) with six separate oxygen atoms between them, which is rust.")
def f(c):
    page(c, FULL, H)
    words(c, (0.2, 6.65), "to bind", "right", "#0F6868")
    side(c, 3.0, 5.1, 0.95, False, names=False)
    molecule(c, 5.3, 5.5)
    c.text((4.65, 5.5), "+", pos="center")
    c.arrow((6.2, 5.2), (8.0, 5.2), width=1.3, color="#0F6868", both=True)
    words(c, (7.1, 5.3), "comes and leaves", "above", "#0F6868")
    side(c, 9.8, 5.1, 0.95, True, names=False)
    words(c, (1.6, 4.15), "iron(II)", "center", IRON)
    words(c, (8.4, 4.15), "ready again", "center", IRON)
    c.segment((0.2, 3.5), (13.2, 3.5), color="light", width=0.8)
    words(c, (0.2, 3.1), "to rust", "right", "#BE123C")
    for x, y in ((2.2, 1.5), (3.0, 1.5), (2.2, 2.25), (3.0, 2.25)):
        c.circle((x, y), 0.3, fill=IRON, color="white", width=0.7)
    c.text((3.85, 1.85), "+", pos="center")
    for y in (1.3, 1.87, 2.44):
        molecule(c, 4.95, y)
    c.arrow((6.2, 1.85), (8.0, 1.85), width=1.3, color="#BE123C")
    words(c, (7.1, 1.95), "electrons go over", "above", "#BE123C")
    left = 4 * 1 + 3 * 2          # four atoms of iron and three molecules of oxygen
    row = ("OFOFO", "FOFOO")
    assert len("".join(row)) == left and "".join(row).count("F") == 4
    for j, y in enumerate((2.15, 1.55)):
        for i, kind in enumerate(row[j]):
            iron = kind == "F"
            c.circle((8.75 + 0.62 * i, y), 0.3 if iron else 0.27, fill="#7C2D12" if iron else BRIGHT, color="white", width=0.7)
    words(c, (2.6, 0.75), "iron metal", "center", IRON)
    words(c, (10.0, 0.75), "iron(III) and oxygen atoms: rust", "center", "#7C2D12")
