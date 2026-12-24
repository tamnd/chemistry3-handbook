"""I2, Chapter 4, fig:cfs-same-ion. Four tubes with nickel(II), with what stands round the metal and the gap."""

from _i2_04 import digits, formula, page
from _i2_numbers import GAP
from chb.figlib import FULL, figure, photo

COLOURS = "real"
TUBES = ((180, r"[Ni(NH_3)_6]^{2+}", "[Ni(NH3)6]2+", "10,750"), (470, r"[Ni(en)_3]^{2+}", "[Ni(en)3]2+", "11,200"),
         (765, r"[NiCl(H_2O)_5]^{+}", None, "no value here"), (1065, r"[Ni(H_2O)_6]^{2+}", "[Ni(H2O)6]2+", "8500"))


@figure("i2-04-same-ion-other-neighbour", size=(FULL, 2.3), aspect="auto", kind="photograph",
        alt="A photograph of four glass tubes with clear solutions: deep blue, violet, yellow-green and blue-green. Under them the formulas of "
            "nickel with six ammonia, with three ethylenediamine, with one chlorido and five water, and with six water. The gaps are 10,750 and 11,200, no value here, and 8500.")
def same_ion_other_neighbour(c):
    page(c, FULL, 2.3)
    wide = 12.9
    p = photo.read("photos/nickel-four-colours")
    photo.show(c, p, wide, at=(0.28, 5.7), bar=False, credit=False)
    for px, words, key, gap in TUBES:
        x = 0.28 + wide * px / p.width
        assert key is None or digits(GAP[key][0]) == gap
        c.label((x, 0.98), formula(words), gap=0, pos="center")
        c.text((x, 0.4), r"\strut " + (gap + r" cm$^{-1}$" if key else gap), gap=0, color="muted")
