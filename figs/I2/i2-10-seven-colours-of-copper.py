"""I2, Chapter 10, fig:stb-supervised-glasses. The colour of white light behind seven solutions of table 24 of Bjerrum 1932, in a thin layer and
in one three times as thick. Computed (_i2_10.copper_left), with a bell curve below 520 nm where he did not measure."""
from _i2 import STRUT, page
from _i2_05 import W, colour
from _i2_10 import AMMONIA, LIGHT, copper_left, mean

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.75


@figure("i2-10-seven-colours-of-copper", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows of seven coloured squares. From left to right the colour goes from nearly white with a touch of blue over sky blue to violet "
            "blue. The lower row, for the thicker layer, has the same colours, but stronger. Below stand the mean numbers from 0 to 4.0.")
def seven(c):
    page(c, FULL, H)
    for k, (numeral, (free, _)) in enumerate(LIGHT.items()):
        x = 3.3 + 1.42 * k
        for y, layer in ((3.35, 0.01), (1.95, 0.03)):
            c.polygon([(x, y - 0.6), (x + 1.3, y - 0.6), (x + 1.3, y + 0.6), (x, y + 0.6)], fill=colour(copper_left(numeral, W, layer)), color="#94A3B8", width=0.8)
        n = mean(AMMONIA["Cu"], free)
        c.label((x + 0.65, 1.0), "0" if n == 0 else f"{(0, 0.5, 1.0, 1.6, 2.4, 3.4, 4.0)[k]:.1f}", pos="center", gap=0)
    c.text((3.1, 3.35), STRUT + "thin layer", pos="left", gap=0)
    c.text((3.1, 1.95), STRUT + "three times", pos="left", gap=0)
    c.text((8.2, 0.35), STRUT + "ammonia molecules on one copper ion, in the mean", gap=0, color="mutedtext")
