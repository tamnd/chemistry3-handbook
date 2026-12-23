"""S13, Chapter 10, fig:tre-problem-unknown-oxide. Three oxides of row 3 with cabbage juice; the elements are called X, Y and Z."""

from _s13 import page
from _s13_10 import JUICE, cup

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-10-problem-unknown-oxide", size=(FULL, 1.85), kind="drawing",
        alt="Three cups of water with cabbage juice. The cup with the oxide XO is blue-green and has a little powder on the floor. The cup with YO3 is red and has no powder. The "
            "cup with ZO2 is blue and has much powder on the floor.")
def oxides(c):
    page(c, FULL, 1.85)
    for x, ph, low, powder in ((1.3, 9, r"\mathrm{XO}", 1), (5.55, 1, r"\mathrm{YO_3}", 0), (9.8, 7, r"\mathrm{ZO_2}", 3)):
        cup(c, x, 0.95, 2.4, 3.2, JUICE[ph], strong=0.12)
        for row in range(powder):
            n = 5 if powder == 1 else 11 - 3 * row
            for i in range(n):
                c.circle((x + 1.2 + 0.19 * (i - (n - 1) / 2), 1.07 + 0.165 * row), 0.09, fill="white", color="ink", width=0.5)
        c.label((x + 1.2, 0.45), low, pos="center")
