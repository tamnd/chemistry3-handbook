"""P1, Chapter 7, fig:per-iron-ions. Iron and its two ions in boxes: the 4s electrons go first. Ground states: NIST ASD, Fe I
3d6 4s2, Fe III 3d6, Fe IV 3d5."""

from _p1_07 import boxes, hund, measured

from chb.figlib import FULL, figure

IONS = (("Fe", 6, 2), ("Fe^{2+}", 6, 0), ("Fe^{3+}", 5, 0))


@figure("p1-07-iron-ions", size=(FULL, 2.3), kind="drawing",
        alt="Iron has six electrons in 3d and two in 4s, with four unpaired. Fe2+ has six in 3d and none in 4s, with four unpaired. Fe3+ has "
            "five in 3d, one in each box, all unpaired.")
def iron_ions(c):
    assert (measured("Fe")["3d"], measured("Fe")["4s"]) == IONS[0][1:]
    for row, (name, d, s) in enumerate(IONS):
        y, held = -1.45 * row, hund("3d", d)
        c.label((1.0, y + 0.3), rf"\mathrm{{{name}}}", pos="left", gap=0)
        c.label((1.9, y + 0.3), r"[\mathrm{Ar}]", pos="left", gap=0)
        x = boxes(c, 2.1, y, held, "3d")
        boxes(c, x + 0.35, y, [s], "4s", mark=() if s else (0,))
        c.text((x + 1.5, y + 0.3), f"{26 - row - (row > 0)} electrons, {held.count(1)} unpaired", pos="right")
    c.view(-0.4, 12.0, -3.55, 0.8)
