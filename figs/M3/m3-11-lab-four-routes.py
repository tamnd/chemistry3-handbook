"""M3, Chapter 11, Data lab. The four pictures, with lines and a net."""

# names
from _m3 import page, says, words
from _m3_11 import bar, field

from chb.figlib import FULL, figure
# end

H = 3.55


@figure("m3-11-lab-four-routes", size=(FULL, H), kind="drawing",
        alt="Four pictures of the same width with grains and pores, marked A to D. A has small round grains with white holes at many corners. B is plain. C has small grains at the top, long upright ones below and round ones at the bottom with one wide hole. D has upright grains and three rows of flat holes. Two level and five upright blue lines and a net of dots lie on each.")
def draw(c):
    page(c, FULL, H)
    S = 0.104
    for k, name in enumerate("ABCD"):
        x0, y0 = 0.35 + 6.75 * (k % 2), 4.95 - 4.15 * (k // 2)
        field(c, name, x0, y0, S, lines=True, net=True)
        words(c, x0 + 0.12, y0 + 3.6, r"\textbf{" + name + "}", pos="right")
        bar(c, x0 + 5.1, y0 + 3.45, 10 * S, r"10 µm")
    says(c, 13.35, 0.35, "invented by a program")
