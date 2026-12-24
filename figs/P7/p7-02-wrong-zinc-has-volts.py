"""P7, Chapter 2, fig:sit-wrong-zinc-has-volts. A number on one strip, and the same number as a distance."""

from _p7 import METAL, STRUT, ZINC, liquid, page, plate, vessel
from _p7_02 import POTENTIAL, dial

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

COLOURS = "real"
assert round(POTENTIAL["Zn"], 2) == -0.76


@figure("p7-02-wrong-zinc-has-volts", size=(FULL, 2.6), kind="apparatus",
        alt="Left, crossed out: a zinc strip in a cup with the tag -0.76 V on it. Right: a cell with a hydrogen electrode of platinum at "
            "the left and zinc at the right, joined by a bridge, and a meter between them says -0.76 V.")
def wrong(c):
    page(c, FULL, 2.6)
    c.text((2.1, 0.45), STRUT + "wrong: a number on a strip")
    liquid(c, 0.7, 1.0, 3.5, 2.7)
    plate(c, 1.85, 1.3, 2.35, 4.6, ZINC)
    vessel(c, 0.7, 1.0, 3.5, 3.2)
    c.path([(2.5, 3.75), (4.1, 3.75), (4.1, 4.4), (2.5, 4.4)], closed=True, width=0.7, fill="white", layer=MARK)
    c.label((3.3, 4.07), r"-0.76\ \mathrm{V}", pos="center")
    c.segment((0.9, 1.3), (3.9, 5.3), color="#B91C1C", width=1.6)
    c.segment((0.9, 5.3), (3.9, 1.3), color="#B91C1C", width=1.6)
    c.text((9.4, 0.45), STRUT + "right: a distance between two electrodes")
    for x0, colour in ((6.0, METAL), (10.0, ZINC)):
        liquid(c, x0, 1.0, x0 + 2.8, 2.7)
        plate(c, x0 + 1.15, 1.3, x0 + 1.55, 3.9, colour)
        vessel(c, x0, 1.0, x0 + 2.8, 3.2)
    c.path([(8.4, 2.1), (8.4, 3.55), (10.4, 3.55), (10.4, 2.1)], color="#93B4D3", width=6)
    for x, y in ((6.75, 1.5), (6.55, 1.95), (6.85, 2.3)):
        c.circle((x, y), 0.09, width=0.6, fill="white")
    y = 5.3
    ph.wire(c, [(7.35, 3.9), (7.35, y), (8.98, y)])
    ph.wire(c, [(11.35, 3.9), (11.35, y), (9.82, y)])
    dial(c, 9.4, y, "")
    c.label((9.4, y + 0.45), r"-0.76\ \mathrm{V}", pos="above", gap=2)
    c.text((7.15, 4.6), STRUT + "hydrogen,", pos="left", gap=0)
    c.text((7.15, 4.15), STRUT + "zero by agreement", pos="left", gap=0)
    c.text((11.55, 4.3), STRUT + "zinc", pos="right", gap=0)
    c.text((9.4, 3.95), STRUT + "bridge")
