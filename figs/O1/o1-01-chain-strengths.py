"""O1, Chapter 1, fig:car-strengths. The energy of the single bond between two equal atoms, from heats of formation."""

from _o1_01 import CENTRE, GREY, SINGLE, STRUT, page

from chb.figlib import FULL, figure, tint

ROWS = (("C", r"$\mathrm{H_3C{-}CH_3}$", "carbon"), ("Si", r"$\mathrm{H_3Si{-}SiH_3}$", "silicon"), ("N", r"$\mathrm{H_2N{-}NH_2}$", "nitrogen"), ("O", r"$\mathrm{HO{-}OH}$", "oxygen"))


@figure("o1-01-chain-strengths", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Four bars for the energy of a single bond between two equal atoms, in kilojoules for one mole: carbon 331, silicon 199, nitrogen 158, oxygen 144.")
def strengths(c):
    page(c, FULL, 1.95)
    x0, k, y0 = 4.5, 8.0 / 350, 0.95
    for v in range(0, 351, 50):
        c.segment((x0 + k * v, y0 - 0.08), (x0 + k * v, 4.75), color="light" if v else "ink", width=0.7)
        if v % 100 == 0:
            c.text((x0 + k * v, 0.68), STRUT + str(v), color="mutedtext")
    c.text((x0 + 4.0, 0.22), STRUT + "energy to break the bond, kJ/mol", color="mutedtext")
    for j, (sym, tex, name) in enumerate(ROWS):
        y, v = 4.25 - 0.92 * j, SINGLE[sym]
        colour = CENTRE if j == 0 else GREY
        c.polygon([(x0, y - 0.28), (x0 + k * v, y - 0.28), (x0 + k * v, y + 0.28), (x0, y + 0.28)], fill=tint(colour, 0.45), color=colour, width=0.9)
        c.text((x0 + k * v - 0.15, y), STRUT + rf"\textbf{{{v:.0f}}}", pos="left", gap=0)
        c.text((x0 - 0.2, y), tex, pos="left", gap=0)
        c.text((0.1, y), STRUT + name, pos="right", gap=0, color=colour)
