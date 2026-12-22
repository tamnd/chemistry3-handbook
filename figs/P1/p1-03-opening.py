"""P1, Chapter 3, fig:lim-opening. Five glasses with the same soda and more and more acid."""

from _p1_03 import ACID, ACIDS, SODA, gas, tumbler

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

ALT = ("Five wide open glasses of water in a row. Each got 2.0 g of baking soda. The citric acid is 0.5, 1.0, 1.5, 2.0 "
       "and 3.0 g. The foam gets higher from the first glass to the third. In the last three it has nearly one height.")


@figure("p1-03-opening", size=(FULL, 1.95), alt=ALT, kind="story")
def opening(c):
    for k, a in enumerate(ACIDS):
        x = 2.55 * k
        tumbler(c, x, 0, w=1.75, h=2.5, level=0.36, foam=1.25 * gas(a) / gas(3), bubbles=round(20 * gas(a)), seed=k + 2)
        c.text((x, -0.35), "2.0 g soda", color=SODA)
        c.text((x, -0.80), f"{a:.1f} g acid", color=ACID)
        c.text((x, 2.85), f"{k + 1}")
