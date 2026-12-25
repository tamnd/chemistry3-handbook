"""I2, Chapter 11, fig:che-three-views. What one sees, what is in it, what we write. The two colours are drawn, not measured."""

from _i2 import STRUT, page
from _i2_05 import glass
from _i2_11 import AMM, ENN
from _i2_11_draw import six

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.3


@figure("i2-11-three-views-violet", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three panels. Left: two glasses, one blue violet and one red violet. Middle: a nickel ion with six single dots, and one with three bows. "
            "Right: the equation of the exchange of six ammonia for three en, with ten to the power 8.87.")
def views(c):
    page(c, FULL, H)
    for x, t in ((2.0, "(a) what you see"), (6.6, "(b) what is in it"), (11.1, "(c) what we write")):
        c.text((x, 5.5), STRUT + t, gap=0)
    for x, hue, word, ink in ((1.1, "#8FA0DC", "ammonia", AMM), (2.95, "#B79AD8", "en", ENN)):
        glass(c, x, 1.6, hue, w=1.5, h=2.7)
        c.text((x, 1.05), STRUT + word, gap=0, color=ink)
    c.text((2.0, 0.4), STRUT + "drawn colours", gap=0, color="mutedtext")
    six(c, 5.35, 3.05, 0.92, "NH3")
    six(c, 7.95, 3.05, 0.92, "en")
    c.text((5.35, 1.05), STRUT + "six ammonia", gap=0, color=AMM)
    c.text((7.95, 1.05), STRUT + "three en", gap=0, color=ENN)
    c.label((11.2, 3.95), r"\mathrm{[Ni(NH_3)_6]^{2+} + 3\,en}", pos="center", gap=0)
    c.label((11.2, 3.25), r"\rightleftharpoons", pos="center", gap=0)
    c.label((11.2, 2.55), r"\mathrm{[Ni(en)_3]^{2+} + 6\,NH_3}", pos="center", gap=0)
    c.label((11.2, 1.05), r"K = 10^{8.87}", pos="center", gap=0)
