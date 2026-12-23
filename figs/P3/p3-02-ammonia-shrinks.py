"""P3, Chapter 2, fig:acc-ammonia. Four moles of gas become two at 298 K and 1 bar (janaf1998)."""

from _p3 import GREY, HEAT, STRUT, WORK, page
from _p3_02 import COOL, R, cylinder, molecules

from chb.figlib import FULL, figure

W, H = FULL, 2.55
Q, WORK_KJ = -91.80, 2 * R * 298.15 / 1000
assert round(WORK_KJ, 2) == 4.96 and round(Q + WORK_KJ, 2) == -86.84


@figure("p3-02-ammonia-shrinks", size=(W, H), kind="drawing",
        alt="A cylinder with 1 mole of nitrogen and 3 moles of hydrogen, and the same cylinder afterwards with 2 moles of ammonia in half of the volume. The outer air pushes the piston down and does 4.96 kilojoules of work. Heat of 91.80 "
            "kilojoules leaves. The internal energy falls by 86.84 kilojoules.")
def ammonia(c):
    page(c, W, H)
    for x, level, n, words in ((0.5, 3.2, 20, r"1 mol $\mathrm{N_2}$ + 3 mol $\mathrm{H_2}$"), (5.0, 1.6, 10, r"2 mol $\mathrm{NH_3}$")):
        top = cylinder(c, x, 1.0, 2.6, 3.9, level, rod=0)
        molecules(c, (x, 1.05, x + 2.6, 0.95 + level), n, seed=14, colour=COOL if n == 20 else HEAT)
        for k in range(4):
            c.arrow((x + 0.55 + 0.5 * k, top + 0.8), (x + 0.55 + 0.5 * k, top + 0.06), color=GREY, width=1.0)
        c.text((x + 1.3, 0.5), STRUT + words)
    c.arrow((3.35, 2.0), (4.75, 2.0), color="ink", width=1.2)
    c.segment((5.05, 4.2), (7.55, 4.2), color=GREY, width=0.8, dash="dashed")
    c.arrow((7.95, 4.2), (7.95, 2.75), color=WORK, width=1.4)
    c.text((8.45, 4.3), r"$w = +4.96$ kJ", pos="right", gap=0, color=WORK)
    c.text((8.45, 3.8), STRUT + "from the air", pos="right", gap=0, color="mutedtext")
    c.arrow((7.7, 1.9), (8.35, 1.9), color=HEAT, width=2.0)
    c.text((8.45, 2.5), r"$q = -91.80$ kJ", pos="right", gap=0, color=HEAT)
    c.text((8.45, 2.0), STRUT + "into the room", pos="right", gap=0, color="mutedtext")
    c.text((8.45, 0.9), r"$\Delta U = -86.84$ kJ", pos="right", gap=0)
