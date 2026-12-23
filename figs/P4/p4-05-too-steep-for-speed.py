"""P4, Chapter 5, fig:war-too-steep. The constants of Spohr against the temperature, and what the speed of the molecules would do."""

from _p4_05 import GREY, INK, LINE, SETS, SUGAR, WIDE, ZERO, dots, frame, math, page, text

from chb.figlib import figure

H = 2.6
T, K = SETS[3][1:]
speed = lambda t: K[0] * math.sqrt((t + ZERO) / (25 + ZERO))       # noqa: E731
assert round(speed(55), 1) == 10.1 and round(K[-1] / K[0]) == 51


@figure("p4-05-too-steep-for-speed", size=(WIDE, H), kind="graph",
        alt="The constant of the sugar reaction against the temperature. The measured points climb from 9.67 at 25 degrees to 491 at 55 degrees. "
            "A dashed line for the speed of the molecules stays at the bottom, near 10.")
def steep(c):
    page(c, WIDE, H)
    f = frame(c, (20, 58), (0, 520), (1.1, 0.95, 8.6, 5.9))
    f.axes("t", "k", r"^\circ\mathrm{C}", r"\mathrm{Spohr's\ unit}", xticks=(20, 30, 40, 50), yticks=(0, 100, 200, 300, 400, 500), over=0.25)
    f.curve(lambda t: math.exp(SUGAR.ln(1 / (t + ZERO))), 22, 55.2, color=LINE, width=1.1)
    f.curve(speed, 22, 57, color=GREY, width=1.3, dash="dashed")
    dots(c, f, T, K, INK, 2.0)
    text(c, *f(54, 491), "measured", INK, "left", gap=8)
    text(c, *f(47.6, 38), "by speed only", GREY, "right", gap=0, size="footnotesize")
