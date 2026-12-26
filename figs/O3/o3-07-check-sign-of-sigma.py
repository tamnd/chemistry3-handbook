"""O3, Chapter 7, fig:ham-check-sign. Four benzoic acids with one guest each; the signs are not in the figure."""

from _o3_07 import FULL, figure, letter, page, ring


@figure("o3-07-check-sign-of-sigma", size=(FULL, 1.65), aspect="auto", kind="structure",
        alt="Four benzoic acids with the acid group above. A has Cl in meta, B has CH3 in para, C has NO2 in para and D has OCH3 in para.")
def check_sign(c):
    page(c, FULL, 1.65)
    for k, guest in enumerate(({"meta": "Cl"}, {"para": "CH3"}, {"para": "NO2"}, {"para": "OCH3"})):
        x = 2.0 + 3.35 * k
        d, at = ring(c, "acid", x, 2.55, up=True, bond=0.62, anchor=1, **guest)
        letter(c, x - 1.35, 3.8, "ABCD"[k])
