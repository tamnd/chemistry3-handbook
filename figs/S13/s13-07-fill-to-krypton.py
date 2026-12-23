"""S13, Chapter 7, fig:roo-fill-to-krypton. The filled house of six elements. The moving figure has all 36."""

from _s13 import page
from _s13_07 import room

from chb.figlib import FULL, boxes, figure

SIX = {6: "carbon", 11: "sodium", 17: "chlorine", 19: "potassium", 26: "iron", 36: "krypton"}
ORDER = ("1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p")
X = {"s": 0.0, "p": 0.72, "d": 1.95}


@figure("s13-07-fill-to-krypton", size=(FULL, 3.3), kind="orbital",
        alt="The boxes 1s to 4p in the order of filling for carbon, sodium, chlorine, potassium, iron and krypton. Carbon is filled up to two electrons in "
            "2p, sodium to one in 3s, chlorine to five in 3p, potassium to one in 4s, iron to six in 3d, and krypton is full up to 4p.")
def six(c):
    page(c, FULL, 3.3)
    side, step = 0.29, 0.4
    for k, (z, word) in enumerate(SIX.items()):
        x0, y0 = 0.85 + 4.4 * (k % 3), 4.5 - 4.15 * (k // 3)
        held = boxes.ground(z)
        for i, name in enumerate(ORDER):
            y = y0 + i * step
            each = boxes.fill(held.get(name, 0), boxes.places(name))
            for j, a in enumerate(each):
                room(c, x0 + X[name[1]] + j * side, y, a, side, name[1] if a else None, 0.7 if a else 0.35)
            c.label((x0 + X[name[1]] - 0.02, y + side / 2), rf"{name[0]}\mathrm{{{name[1]}}}", pos="left", size="footnotesize", gap=1.5, tick=True)
        c.text((x0 + 1.95, y0 + 0.62), word, pos="right")
        c.label((x0 + 1.95, y0 + 0.17), rf"{z}\ \text{{electrons}}", pos="right", size="footnotesize")
