"""I2, Chapter 8, fig:mlo-opening. The order that charges foretell for six ligands on chromium, and the measured one."""

from _i2_04 import digits
from _i2_08 import INSIDE, OUTSIDE, page, tint
from _i2_numbers import GAP
from chb.figlib import FULL, figure

LIGANDS = {"F": (r"$\mathrm{F^-}$", "[CrF6]3-", True), "CN": (r"$\mathrm{CN^-}$", "[Cr(CN)6]3-", True), "Cl": (r"$\mathrm{Cl^-}$", "[CrCl6]3-", True),
           "H2O": (r"$\mathrm{H_2O}$", "[Cr(H2O)6]3+", False), "NH3": (r"$\mathrm{NH_3}$", "[Cr(NH3)6]3+", False), "CO": (r"$\mathrm{CO}$", "Cr(CO)6", False)}


@figure("i2-08-opening-two-orders", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Two columns with the same six ligands, from the largest gap at the top to the smallest at the bottom, joined by lines. Left, from charges: fluoride, cyanide, "
            "chloride, water, ammonia, carbon monoxide. Right, measured in 1/cm: carbon monoxide 34,150, cyanide 26,600, ammonia 21,500, water 17,400, fluoride "
            "16,050, chloride 13,000. The lines cross; carbon monoxide goes from the last place to the first.")
def opening_two_orders(c):
    page(c, FULL, 2.95)
    left = list(LIGANDS)
    right = sorted(LIGANDS, key=lambda k: -GAP[LIGANDS[k][1]][0])
    row = lambda k: 5.95 - 0.98 * k
    c.text((3.0, 6.95), r"\strut \textbf{foretold from charges}", gap=0)
    c.text((10.2, 6.95), r"\strut \textbf{measured}", gap=0)
    for name in ("Cl", "H2O", "NH3", "CN", "F", "CO"):
        words, formula, charged = LIGANDS[name]
        hue = OUTSIDE if charged else INSIDE
        a, b = row(left.index(name)), row(right.index(name))
        wide = 2.6 if name in ("F", "CO") else 1.2
        c.segment((4.2, a), (8.6, b), color=hue, width=wide)
        for x, y in ((3.65, a), (9.15, b)):
            c.rounded_rect(x - 0.55, y - 0.34, x + 0.55, y + 0.34, 0.1, color=hue, width=1.0, fill=tint(hue, 0.86))
            c.text((x, y), r"\strut " + words, gap=0)
        c.text((9.95, b), r"\strut " + digits(GAP[formula][0]) + (r" cm$^{-1}$" if name == "CO" else "") + ("*" if name == "CO" else ""), pos="right", gap=0)
    c.text((2.9, row(0)), r"\strut largest gap", pos="left", gap=0, color="muted")
    c.text((2.9, row(5)), r"\strut smallest gap", pos="left", gap=0, color="muted")
    c.text((0.2, 0.3), r"\strut Brown: charge $1-$. Blue: no charge.", pos="right", gap=0, color="muted")
    c.text((13.3, 0.3), r"\strut * with chromium(0), the others with chromium(III)", pos="left", gap=0, color="muted")
