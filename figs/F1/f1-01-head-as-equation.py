"""F1, Chapter 1, fig:uni-head-as-equation. Head and cell of a table, written as an equation and solved for the quantity."""

from _f1_01 import DIFFUSION, NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint


def fraction(c, x, y, half=1.25):
    c.text((x, y + 0.42), "$D$", pos="center", color=WHOLE)
    c.segment((x - half, y), (x + half, y), color="ink", width=0.9)
    c.text((x, y - 0.45), r"$10^{-9}$ m²/s", pos="center", color=UNIT)


@figure("f1-01-head-as-equation", size=(FULL, 1.9), kind="drawing",
        alt="Left: a table with the head D divided by ten to the minus nine square metres per second, and the cell 2.296. Middle: the "
            "same as an equation, D divided by the unit equals 2.296. Right: solved for D, which is 2.296 times ten to the minus nine "
            "square metres per second. An arrow shows that the lower part of the fraction goes to the other side.")
def head_as_equation(c):
    assert DIFFUSION[25] == 2.296
    c.fixed = 1.0
    c.polygon([(0, 0.6), (3.2, 0.6), (3.2, 3.6), (0, 3.6)], fill="#F6F4EE", color="muted", width=0.7)
    fraction(c, 1.6, 2.75)
    c.segment((0.15, 1.85), (3.05, 1.85), color="ink", width=0.9)
    c.text((1.6, 1.25), "2.296", pos="center", color=NUMBER)
    c.text((0, 4.1), "head and cell", pos="right", gap=0)
    c.arrow((3.45, 2.1), (4.15, 2.1), color="muted", width=1.2)
    fraction(c, 5.6, 2.1)
    c.text((7.15, 2.1), "$=$", pos="center")
    c.text((8.0, 2.1), "2.296", pos="center", color=NUMBER)
    c.text((4.3, 4.1), "an equation", pos="right", gap=0)
    c.arrow((8.75, 2.1), (9.35, 2.1), color="muted", width=1.2)
    c.polygon([(9.5, 1.6), (13.35, 1.6), (13.35, 2.6), (9.5, 2.6)], fill=tint(WHOLE, 0.85), color="none", width=0)
    c.text((9.6, 2.1), "$D =$", pos="right", gap=0, color=WHOLE)
    c.text((10.5, 2.1), "2.296", pos="right", gap=0, color=NUMBER)
    c.text((11.42, 2.1), r"$\times10^{-9}$ m²/s", pos="right", gap=0, color=UNIT)
    c.text((9.5, 4.1), "solved for $D$", pos="right", gap=0)
