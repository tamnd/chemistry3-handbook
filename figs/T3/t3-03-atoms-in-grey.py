"""T3, Chapter 3, fig:cta-atoms-in-grey. One sum of formulas, with the atoms that leave marked twice."""

from _t3 import GONE, MASS, page, says, tint, words

from chb.figlib import figure, molecules


def ring(c, p, rx=0.42, ry=0.3):
    c.rounded_rect(p[0] - rx, p[1] - ry, p[0] + rx, p[1] + ry, 0.2, color=GONE, width=1.3, dash="dashed", fill=tint(GONE, 0.85))


@figure("t3-03-atoms-in-grey", size=(5.3, 2.4), kind="structure",
        alt="Acetic acid and ethanol give ethyl acetate and water, as skeletal formulas. A dashed ring marks the OH of the acid and the H of the alcohol. The same three atoms stand at the right in the water, in the same ring. Below: 60.1 and 46.1 grams for each mole go in, 88.1 are product and 18.0 are water.")
def grey(c):
    page(c, 5.3, 2.4)
    y = 3.2
    acid = molecules.structure("structures/acetic-acid.yaml")
    ring(c, (2.13, y))
    ring(c, (5.62, y), 0.16, 0.24)
    ring(c, (12.5, y + 0.2), 0.55)
    molecules.skeletal(c, acid, at=(0.7, y))
    alc = molecules.structure("structures/ethanol.yaml")
    molecules.skeletal(c, alc, at=(4.0, y))
    est = molecules.structure("structures/ethyl-acetate.yaml")
    molecules.skeletal(c, est, at=(7.8, y))
    c.text((3.2, y + 0.2), "$+$")
    c.arrow((6.35, y + 0.2), (7.35, y + 0.2), width=1.1)
    c.text((11.55, y + 0.2), "$+$")
    c.text((12.5, y + 0.2), r"$\mathrm{H_2O}$")
    for x, t, ink in ((1.6, "60.1 g", "ink"), (4.8, "46.1 g", "ink"), (9.3, "88.1 g", MASS), (12.5, "18.0 g", GONE)):
        words(c, x, 1.55, t, colour=ink)
    words(c, 3.2, 1.0, "106.1 g go in")
    words(c, 9.3, 1.0, "83.0\\% of the mass", colour=MASS)
    says(c, 13.2, 0.35, "computed for one mole of each")
