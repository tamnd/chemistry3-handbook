"""M3, Chapter 5, fig:idx-two-to-one. The radius leaves two equations, and what stays falls into two parts: the job and the material."""

from _propmap import FULL, LOAD, METAL, RIGHT, arrow, card, figure, page, say


@figure("m3-05-from-two-equations-to-one", size=(FULL, 2.8), kind="drawing",
        alt="Upper left, the limit: S is 12 pi E r to the fourth over L cubed. Upper right, the aim: m is density times pi r squared L. Arrows lead from both to one equation below: the mass is a bracket that "
            "holds only length and stiffness, the job, times density over the root of the modulus, the material.")
def one(c):
    page(c, FULL, 2.8)
    card(c, 0.4, 4.75, 6.0, 6.9, color=LOAD, r=0.15)
    say(c, 0.65, 6.5, "limit", pos="right", color=LOAD)
    c.text((3.3, 5.6), r"$S = \dfrac{12\pi E\,r^4}{L^3}$")
    card(c, 7.46, 4.75, 13.06, 6.9, color=METAL, r=0.15)
    say(c, 7.71, 6.5, "aim", pos="right", color=METAL)
    c.text((10.3, 5.6), r"$m = \rho\,\pi r^2 L$")
    arrow(c, (3.2, 4.65), (5.2, 3.65), "ink", 1.6)
    arrow(c, (10.26, 4.65), (8.26, 3.65), "ink", 1.6)
    say(c, 6.73, 4.25, "$r$ leaves", color=RIGHT)
    card(c, 2.2, 0.35, 11.26, 3.55, color=RIGHT, r=0.15)
    c.text((5.15, 2.4), r"$m \;=\; \left(\dfrac{\pi S L^5}{12}\right)^{1/2}$")
    c.text((8.9, 2.4), r"$\times\;\; \dfrac{\rho}{E^{1/2}}$")
    say(c, 5.75, 0.9, "only the job", color=LOAD)
    say(c, 9.15, 0.9, "only the material", color=RIGHT)
