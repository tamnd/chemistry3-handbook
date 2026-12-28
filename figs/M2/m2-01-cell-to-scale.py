"""M2, Chapter 1, fig:cub-cell-to-scale. From the edge and the content of the cell of salt to its density."""

from _m2_01 import A, CELL, FULL, GREY, ONE, THREE, TWO, W, box, page, words
from chb.figlib import figure

NA = 6.02214076e23
VOLUME = (A * 1e-10) ** 3                                      # cm3
MASS = 4 * float(CELL["9003308"]["molar_mass"]) / NA           # g
RHO = MASS / VOLUME
assert (f"{VOLUME:.3e}", f"{MASS:.3e}", round(RHO, 3)) == ("1.794e-22", "3.882e-22", 2.164)


@figure("m2-01-cell-to-scale", size=(FULL, 1.75), kind="drawing",
        alt="Five boxes. Above: the edge 564.01 pm leads to the volume 1.794 times ten to the minus 22 cubic centimetres. Below: the content 4 NaCl leads to the mass 3.882 times ten to the minus 22 grams. Both lead to the density 2.164 grams per cubic centimetre.")
def f(c):
    page(c, FULL, 1.75)
    up, down = 3.25, 1.2
    box(c, 1.75, up, 3.0, 1.2, ["edge", f"{A} pm"], ONE)
    box(c, 6.35, up, 3.8, 1.2, ["volume", rf"$1.794 \times 10^{{-22}}$ cm³"], ONE)
    box(c, 1.75, down, 3.0, 1.2, ["content", "4 NaCl"], TWO)
    box(c, 6.35, down, 3.8, 1.2, ["mass", rf"$3.882 \times 10^{{-22}}$ g"], TWO)
    box(c, 11.6, (up + down) / 2, 3.2, 1.5, ["density", f"{RHO:.3f} g/cm³"], THREE, strong=True)
    for y in (up, down):
        c.arrow((3.3, y), (4.4, y), color="ink", width=1.2)
        c.arrow((8.3, y), (9.95, (up + down) / 2 + (0.25 if y == up else -0.25)), color="ink", width=1.2)
    words(c, 3.85, up + 0.3, "$a^3$", GREY)
    words(c, 3.85, down + 0.3, r"$M/N_\mathrm{A}$", GREY)
    assert W > 13.2
