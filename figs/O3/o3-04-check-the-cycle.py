"""O3, Chapter 4, fig:sup-check-cycle. The cycle for the difference of two acids, with one number missing."""

from _o3_04 import GAS, OUT, WATER, corners, liquid, page, words

from chb.figlib import FULL, figure

H = 2.3


@figure("o3-04-check-the-cycle", size=(FULL, H), kind="graph",
        alt="A square for the exchange of a proton between two acids, 1 and 2. In the gas it costs +30 kJ/mol. In the liquid it costs -12 kJ/mol. The help of the solvent, on the "
            "way down, has a question mark.")
def cycle(c):
    page(c, FULL, H)
    liquid(c, 0.15, 13.3, 0.15, 1.75, "in the liquid")
    words(c, 13.1, 5.35, "in the gas", GAS, "left")
    a, b = r"$\mathrm{HA_1 + A_2^-}$", r"$\mathrm{A_1^- + HA_2}$"
    top, low, _, _ = corners(c, 3.0, 9.4, 1.15, 4.5, (a, b, a, b))
    c.arrow(*top, color=GAS, width=1.4)
    c.arrow(*low, color=WATER, width=1.4)
    words(c, 6.2, 4.95, "$+30$ kJ/mol", GAS)
    words(c, 6.2, 0.7, "$-12$ kJ/mol", WATER)
    for x in (3.0, 9.4):
        c.arrow((x, 4.1), (x, 1.55), color=OUT, width=1.4)
    words(c, 6.2, 3.05, "help of the solvent,", OUT)
    words(c, 6.2, 2.55, "right side less left side: ?", OUT)
