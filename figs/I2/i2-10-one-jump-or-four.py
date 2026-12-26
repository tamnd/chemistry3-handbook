"""I2, Chapter 10, fig:stb-one-jump. The share of copper(II) with four ammonia: one jump with beta4 = 2.1e13, and the steps of Bjerrum 1931."""
from _i2 import page
from _i2_10 import AMMONIA, Frame, betas, shares, ten

from chb.figlib import FULL, figure

H = 2.6
ONE, STEPS = "#BE123C", "#0F6868"


@figure("i2-10-one-jump-or-four", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves that climb. The one for a single jump goes from near 0 to near 100 percent within one power of ten and lies further left. The "
            "one for the steps climbs slowly, reaches 92 percent and falls a little at the right end.")
def jump(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.0, 5.8, (-5, 0), (0, 100))
    f.axes(range(-5, 1), [0, 25, 50, 75, 100], xname="free ammonia in mol/L", yname="copper with four ammonia, in percent", xl=[ten(k) for k in range(-5, 1)])
    beta = betas(AMMONIA["Cu"])[4]
    assert abs(beta / 2.1e13 - 1) < 0.02
    f.curve(lambda x: 100 * beta * 10 ** (4 * x) / (1 + beta * 10 ** (4 * x)), color=ONE, width=2.0, dash="dashed")
    f.curve(lambda x: 100 * shares(AMMONIA["Cu"], 10 ** x)[4], color=STEPS, width=2.0)
    c.text(f.at(-3.75, 62), "one jump", pos="center", gap=0, color=ONE, halo=True)
    c.text(f.at(-1.72, 45), "four steps", pos="center", gap=0, color=STEPS, halo=True)
