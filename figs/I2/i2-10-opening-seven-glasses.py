"""I2, Chapter 10, fig:stb-opening. Seven glasses with copper(II) and more and more ammonia. The colours are computed in _i2_10.copper_left
from the light that J. Bjerrum measured in 1932 (table 24): 0.03 mol/L times cm of copper in each. Drawn glasses, computed colours."""
from _i2 import STRUT, page
from _i2_05 import W, colour, glass
from _i2_10 import AMMONIA, LIGHT, copper_left, mean

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.65


@figure("i2-10-opening-seven-glasses", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Seven glasses in a row. The liquid goes from a very pale blue on the left over sky blue to a strong blue with violet in it on the "
            "right. Below them stand the numbers 0, 0.5, 1.0, 1.6, 2.4, 3.4 and 4.0, the mean number of ammonia molecules for each copper ion.")
def opening(c):
    page(c, FULL, H)
    c.rounded_rect(0.1, 1.02, 13.36, 1.12, 0.03, fill="#E2E8F0", color="#94A3B8", width=0.6)
    for k, (numeral, (free, _)) in enumerate(LIGHT.items()):
        x = 1.0 + 1.91 * k
        glass(c, x, 1.14, colour(copper_left(numeral, W)), w=1.35, h=2.1, full=0.78)
        n = mean(AMMONIA["Cu"], free)
        assert abs(n - (0, 0.53, 1.05, 1.59, 2.45, 3.38, 3.99)[k]) < 0.006
        c.label((x, 0.72), "0" if k == 0 else f"{(0, 0.5, 1.0, 1.6, 2.4, 3.4, 4.0)[k]:.1f}", pos="center", gap=0)
    c.text((6.73, 0.25), STRUT + "ammonia molecules on one copper ion, in the mean", gap=0, color="mutedtext")
