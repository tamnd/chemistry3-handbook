"""I2, Chapter 3, fig:cis-check-hand. Three propellers seen along the axis, without their letters."""

from _i2_03 import number, page, panel, seen

from chb.figlib import FULL, figure


@figure("i2-03-check-left-or-right", size=(FULL, 1.95), aspect="auto", kind="molecule-3d",
        alt="Three propellers P, Q and R seen along the axis, all in one grey colour. Strong discs are near and pale discs are far. In P and R the blades run "
            "against the clock from near to far, and in Q with the clock. The three start at different places.")
def check_left_or_right(c):
    page(c, FULL, 1.95)
    for k, (name, turn, start) in enumerate((("P", 60, 90), ("Q", -60, 70), ("R", 60, 40))):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 4.85)
        seen(c, (x, 2.4), 1.55, turn, start=start, r=0.24, colour="#475569")
        number(c, (x - 1.75, 4.48), name)
