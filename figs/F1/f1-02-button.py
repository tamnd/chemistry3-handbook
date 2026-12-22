"""F1, Chapter 2, fig:lgs-button. The logarithm of 5,000 from a machine, and the same number on the ruler of powers of ten."""

from _f1_02 import BLUE, GREEN, RED, lg, ruler

from chb.figlib import FULL, figure


@figure("f1-02-button", size=(FULL, 1.75), kind="drawing",
        alt="On the left a pocket calculator shows 3.69897 above its keys, and one key has the name log. On the right a ruler runs from 1 to 10,000 "
            "in four steps. A mark at 5,000 stands 3.70 steps from the left end, 0.30 of a step before 10,000.")
def button(c):
    c.rounded_rect(0.6, 0, 4.9, 7.0, 0.35, color=BLUE, width=1.4)
    c.rounded_rect(1.0, 5.0, 4.5, 6.5, 0.12, color=BLUE, width=0.9)
    assert f"{lg(5000):.5f}" == "3.69897"
    c.label((4.3, 5.75), "3.69897", pos="left", gap=0)
    for i in range(4):
        for j in range(4):
            x, y = 1.0 + 0.92 * i, 0.4 + 1.1 * j
            first = i == 0 and j == 3
            c.rounded_rect(x, y, x + 0.74, y + 0.74, 0.1, color=RED if first else BLUE, width=1.5 if first else 0.7)
    c.text((0.35, 4.07), "log", pos="left", gap=2, color=RED)
    at = ruler(c, 7.6, 2.6, 3.2, 0, 4, color=GREEN, names=("1", "10", "100", r"1{,}000", r"10{,}000"))
    c.points([(at(5000), 2.6)], color=RED, r=3.4)
    c.label((at(5000), 2.6), r"5{,}000", pos="above", gap=8, color=RED)
    y = 5.2
    c.arrow((at(1), y), (at(5000), y), color=RED, width=1.1)
    c.segment((at(1), y - 0.3), (at(1), y + 0.3), color=RED, width=0.9)
    c.text(((at(1) + at(5000)) / 2, y), "3.70 steps of ten", pos="above", gap=4, color=RED)
