"""O1, Chapter 10, fig:alk-summary-additions. One cloud and eight partners in three groups."""

from _o1_10 import GREY, HIGH, LOW, RIGHT, clouded, mol, page, tint, words

from chb.figlib import FULL, figure

H = 3.55
GROUPS = [("a cation", "both sides, it may move", HIGH, [r"$\mathrm{HX}$", r"$\mathrm{H_2O}$, acid"], ["H on the end with", "more H"]),
          ("a bridge", "two sides", LOW, [r"$\mathrm{Br_2}$", r"$\mathrm{Br_2}$ in water"], ["OH on the end with", "fewer H"]),
          ("one partner lands", "one side", RIGHT, [r"$\mathrm{BH_3}$, then $\mathrm{H_2O_2}$", r"$\mathrm{H_2}$ on a metal", r"$\mathrm{MnO_4^{-}}$ or $\mathrm{OsO_4}$"],
           ["OH from borane on", "the end with more H"])]


@figure("o1-10-summary-additions", size=(FULL, H), kind="drawing",
        alt="Ethene with its cloud at the top. Three lines lead to three fields. A cation: HX, water with acid; both sides, and it may move; H on the end with more H. A bridge: "
            "bromine, bromine in water; two sides; OH on the end with fewer H. One partner lands: borane then peroxide, hydrogen on a metal, permanganate or osmium oxide; one side; "
            "OH from borane on the end with more H. Under them a strip: ozone cuts the double bond, and the pieces tell the whole.")
def summary(c):
    page(c, FULL, H)
    clouded(c, mol("ethene"), 1, 2, 10, 10, 0.55, (6.73, 8.15))
    w = 13.46 / 3
    for k, (name, side, colour, partners, place) in enumerate(GROUPS):
        x = w * (k + 0.5)
        c.segment((6.73 + 1.3 * (k - 1), 7.55 - (0.15 if k == 1 else 0)), (x + (0.6 if k == 0 else -0.6 if k == 2 else 0), 6.75), color=colour, width=1.0)
        c.rounded_rect(x - w / 2 + 0.1, 1.25, x + w / 2 - 0.1, 6.7, 0.12, color=colour, width=1.0, fill=tint(colour, 0.95))
        words(c, x, 6.3, name, colour)
        for j, t in enumerate(partners):
            words(c, x, 5.55 - 0.55 * j, t)
        c.segment((x - 1.7, 3.95), (x + 1.7, 3.95), color="light", width=0.5)
        words(c, x, 3.6, "which side?", GREY)
        words(c, x, 3.18, side)
        words(c, x, 2.6, "which place?", GREY)
        for j, t in enumerate(place):
            words(c, x, 2.18 - 0.42 * j, t)
    c.rounded_rect(0.1, 0.3, 13.36, 0.98, 0.1, color=GREY, width=0.7)
    words(c, 6.73, 0.63, r"$\mathrm{O_3}$ cuts the double bond, and the pieces tell the whole")
