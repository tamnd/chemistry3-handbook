"""O1, Chapter 11, fig:cjg-two-heats. The heats of the first and the second hydrogen molecule, from the heats of formation."""

from _o1_11 import FIRST, SECOND, fall, hydrogenation, page, shelf, words

from chb.figlib import FULL, figure

H = 2.6
ONE, TWO, ALKENE = hydrogenation("ethyne", "ethene"), hydrogenation("ethene", "ethane"), hydrogenation("but-1-ene", "butane")
assert (round(ONE, 1), round(TWO, 1), round(ALKENE, 1)) == (-175.0, -136.4, -125.0)


@figure("o1-11-two-heats-of-ethyne", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Levels of energy. Ethyne with two molecules of hydrogen at the top, ethene with one 175.0 kilojoules per mole lower, ethane "
            "another 136.4 lower. Beside it but-1-ene falls by 125.0 to butane.")
def heats(c):
    page(c, FULL, H)
    per, top = 4.9 / 311.4, 5.75
    y = [top, top + ONE * per, top + (ONE + TWO) * per]
    shelf(c, 0.4, 3.6, y[0], r"$\mathrm{HC{\equiv}CH + 2\,H_2}$")
    shelf(c, 2.9, 6.1, y[1], r"$\mathrm{H_2C{=}CH_2 + H_2}$")
    shelf(c, 5.4, 8.2, y[2], r"$\mathrm{H_3C{-}CH_3}$")
    fall(c, 3.25, y[0], y[1], f"$-{-ONE:.1f}$", "left", SECOND)
    fall(c, 5.75, y[1], y[2], f"$-{-TWO:.1f}$", "left", FIRST)
    shelf(c, 9.1, 11.6, y[1], "but-1-ene + hydrogen", colour="mutedtext")
    shelf(c, 11.0, 13.2, y[1] + ALKENE * per, "butane", colour="mutedtext")
    fall(c, 11.3, y[1], y[1] + ALKENE * per, f"$-{-ALKENE:.1f}$", "left", "mutedtext")
    words(c, 13.2, top + 0.27, "heats in kJ/mol", "mutedtext", "left")
