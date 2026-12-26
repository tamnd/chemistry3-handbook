"""O3, Chapter 4, fig:sup-cycle. The acid in the liquid and its ions in the liquid, with the way of the flask and the way through the gas."""

from _o3_04 import GAS, OUT, WATER, corners, liquid, page, words

from chb.figlib import FULL, figure

H = 2.7


@figure("o3-04-acid-cycle", size=(FULL, H), kind="graph",
        alt="A square of four states. Below, in the liquid: HA, and H+ with A-. Above, in the gas: the same two. The lower arrow is the way of the flask. The other three go up, "
            "over and down: out of the liquid, apart in the gas, back into the liquid.")
def cycle(c):
    page(c, FULL, H)
    liquid(c, 0.15, 13.3, 0.15, 1.95)
    top, low, left, right = corners(c, 3.3, 10.2, 1.4, 5.3, (r"$\mathrm{HA}$ (gas)", r"$\mathrm{H^+ + A^-}$ (gas)", r"$\mathrm{HA}$ (liquid)", r"$\mathrm{H^+ + A^-}$ (liquid)"))
    for (p, q), ink in ((top, GAS), (low, WATER), (left, OUT), (right, OUT)):
        c.arrow(p, q, color=ink, width=1.4)
    words(c, 6.75, 5.75, r"$\Delta G_\mathrm{acid}$", GAS)
    words(c, 6.75, 4.85, "apart in the gas", GAS)
    words(c, 6.6, 0.95, r"$5.71\ \mathrm{kJ/mol} \times \mathrm{p}K_\mathrm{a}$", WATER)
    words(c, 6.6, 0.45, "the way of the flask", WATER)
    words(c, 3.1, 3.6, r"$-\Delta G_\mathrm{s}(\mathrm{HA})$", OUT, "left")
    words(c, 3.1, 3.1, "out of the liquid", OUT, "left")
    words(c, 10.4, 3.6, r"$\Delta G_\mathrm{s}(\mathrm{H^+})$", OUT, "right")
    words(c, 10.4, 3.1, r"$+\ \Delta G_\mathrm{s}(\mathrm{A^-})$", OUT, "right")
