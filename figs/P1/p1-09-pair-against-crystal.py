"""P1, Chapter 9, fig:bon-pair-against-crystal. The bill for the electron and what the ions pay back, as a pair and as a crystal."""

from _p1_09 import COULOMB, CUBES, GAS_PAIR, JUMP, MARK, NEAR, PUSH, STEPS, anion, cation, one, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
PAIR, FAR = COULOMB / GAS_PAIR, COULOMB / NEAR
WHOLE, REAL = CUBES[10] * FAR, -STEPS["the ions meet"]
assert (one(JUMP), one(PAIR), one(FAR)) == ("147.3", "588.5", "492.7") and (round(WHOLE), round(REAL)) == (861, 787)
K = 1 / 150                              # one unit of the drawing for 150 kJ/mol
ROWS = (("the bill for the electron", JUMP, PUSH, "147.3 kJ/mol"), ("one pair in the gas, 236 pm", PAIR, MARK, "588.5"),
        ("one pair at 282 pm", FAR, MARK, "492.7"), ("the crystal, point charges", WHOLE, MARK, "861"),
        ("the crystal, measured", REAL, MARK, "787"))


@figure("p1-09-pair-against-crystal", size=(FULL, 2.5), kind="graph",
        alt="Five bars in kilojoules per mole. The bill for moving the electron is 147.3. One pair of ions in the gas pays "
            "588.5, one pair at the distance of the crystal 492.7. The crystal pays 861 when point charges are added up, "
            "and 787 as measured. A small drawing stands before each bar.")
def pair_against_crystal(c):
    for i, (words, v, colour, number) in enumerate(ROWS):
        y = -0.95 * i
        c.polygon([(0, y - 0.27), (v * K, y - 0.27), (v * K, y + 0.27), (0, y + 0.27)],
                  fill=tint(colour, 0.45 if i < 4 else 0.05), color=colour, width=0.8)
        c.text((v * K, y), number, pos="right", gap=4)
        c.text((-1.35, y), words, pos="left", gap=4)
        if i == 0:
            c.point((-1.05, y), r=1.8, color=PUSH)
            c.arrow((-0.95, y), (-0.3, y), color=PUSH, width=1.1)
        elif i < 3:
            gap = 0.5 if i == 1 else 0.6
            cation(c, -0.68 - gap / 2, y, r=0.17, show="none")
            anion(c, -0.68 + gap / 2, y, r=0.25, show="none")
        else:
            for x in range(4):
                for z in range(3):
                    put = anion if (x + z) % 2 else cation
                    put(c, -1.04 + 0.24 * x, y - 0.24 + 0.24 * z, r=0.12 if put is anion else 0.085, show="none")
    c.segment((0, -4.2), (0, 0.4), width=0.9)
