"""I2, Chapter 2, fig:lig-one-oxygen. Hydroxide at one cobalt and between two. The angle and the distances on the right are those of the atom
O1 in the record 1525674."""

import math

from _i2_02 import arc_arrow, atom, bond, letter, metal, page, pair, panel, places

from chb.figlib import FULL, figure

SCALE = 0.0105


@figure("i2-02-one-oxygen-two-metals", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Left a hydroxide on one cobalt: the oxygen has a bond to cobalt, a bond to hydrogen and two lone pairs. Right the same hydroxide between two "
            "cobalt ions: bonds of 194 pm and 189 pm with an angle of 98 degrees between them, a bond to hydrogen, and one lone pair left.")
def one_oxygen_two_metals(c):
    page(c, FULL, 2.4)
    panel(c, 0.1, 0.15, 6.0, 5.95, "at one metal")
    panel(c, 6.15, 0.15, 13.35, 5.95, "between two metals")
    o = (3.6, 2.9)
    m = (o[0] - SCALE * 194, o[1])
    bond(c, m, o, 0.38, 0.32)
    h = (o[0] + 0.98 * math.cos(math.radians(60)), o[1] + 0.98 * math.sin(math.radians(60)))
    bond(c, o, h, 0.32, 0.17)
    letter(c, h, "H", "H")
    for a in (-15, -80):
        pair(c, o, a, 0.52, element="O", size=1.9)
    atom(c, o, "O", r=0.32)
    metal(c, m, "Co", 0.38)
    c.text((3.05, 0.65), r"\strut two pairs are left", gap=0)
    at = [p for _, name, _, p in places(1525674) if name in ("Co1", "Co2")]
    q = next(p for _, name, _, p in places(1525674) if name == "O1")
    a, b = (math.dist(q, p) for p in at)
    a, b = max(a, b), min(a, b)
    apart = math.dist(*at)
    angle = math.degrees(math.acos((a * a + b * b - apart * apart) / 2 / a / b))
    assert (round(a), round(b), round(angle)) == (194, 189, 98), (a, b, angle)
    o = (9.75, 3.45)
    ends = [(o[0] + SCALE * d * math.cos(math.radians(270 + s * angle / 2)), o[1] + SCALE * d * math.sin(math.radians(270 + s * angle / 2)))
            for d, s in ((a, -1), (b, 1))]
    for p in ends:
        bond(c, o, p, 0.32, 0.38)
        metal(c, p, "Co", 0.38)
    h = (o[0] + 0.98 * math.cos(math.radians(125)), o[1] + 0.98 * math.sin(math.radians(125)))
    bond(c, o, h, 0.32, 0.17)
    letter(c, h, "H", "H")
    pair(c, o, 55, 0.52, element="O", size=1.9)
    atom(c, o, "O", r=0.32)
    arc_arrow(c, o, 0.62, 270 - angle / 2, 270 + angle / 2)
    c.label((o[0], o[1] - 0.95), r"98^\circ", pos="center", tick=True, gap=0)
    c.text((8.45, 2.95), r"\strut 194 pm", pos="left", gap=0)
    c.text((11.05, 2.95), r"\strut 189 pm", pos="right", gap=0)
    c.text((9.75, 0.65), r"\strut one pair is left", gap=0)
