"""I2, Chapter 6, fig:spn-three-views. A salt of iron on the balance in three views."""

from _i2_06 import MAGNETS, METAL, fill, pole, seats, tube
from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("i2-06-three-views-of-a-pull", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of a pull. What you see: a tube with a green salt hangs between two poles and is pulled down. What the particles do: six electrons of iron(II), one pair and four single ones, the four turn along the field. "
            "What the symbols say: 41.5 times ten to the minus six per gram, 11,675 per mole, n is 4.")
def three_views_of_a_pull(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    tube(see, 5, 2.6, 8.4, 1.3, "#A7D7B5")
    see.segment((5, 8.4), (5, 9.2), color=METAL, width=1.0)
    pole(see, 1.6, 3.9, 1.9, 4.4, "N", "#BE123C")
    pole(see, 6.1, 8.4, 1.9, 4.4, "S", "#1D4ED8")
    see.arrow((7.1, 8.0), (7.1, 5.4), width=2.0)
    see.text((5, 0.6), "the tube gets heavier", pos="center", color="muted")
    held = fill(6, "high")
    seats(do, 5, 3.0, held, w=1.45, gap=2.7)
    do.arrow((8.8, 3.0), (8.8, 7.2), color="muted", width=1.4)
    do.text((8.6, 8.0), "field", pos="center", color="muted")
    do.text((5, 1.7), "one pair, four single", pos="center", color="muted")
    do.text((5, 0.6), "the single ones count", pos="center", color="muted")
    mass, n, closed, rows = MAGNETS["FeSO4.7H2O"]
    assert n == 4 and round(rows[-1][1] * mass - closed) == 11675
    for y, words in ((7.6, r"$41.5 \times 10^{-6}$ per gram"), (6.6, r"$\downarrow$"), (5.6, r"$11.7 \times 10^{-3}$ per mole"), (4.6, r"$\downarrow$"), (3.6, r"$\mu_\mathrm{eff} = 5.20\,\mu_\mathrm{B}$"),
                     (2.6, r"$\downarrow$"), (1.6, r"$n = 4$")):
        symbols.text((5, y), words, pos="center")
