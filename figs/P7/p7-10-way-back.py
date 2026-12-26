"""P7, Chapter 10, fig:duk-way-back. The turn and the second peak, seen with particles."""

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_10 import MARK, crowd, duck, metal, moment, profile, water

from chb.figlib import FULL, figure

CURVE, N = duck()
AT = (N, moment(CURVE, N, -29.7, True))


@figure("p7-10-way-back", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures of a metal with liquid beside it. Left, the turn: beside the metal nearly all particles are open rings, products, and they get rarer farther out, where filled dots begin. An arrow of electrons goes "
            "into the metal. Right, the second peak: beside the metal most particles are filled dots again, farther out there is still a cloud of rings. An arrow of electrons goes out of the metal.")
def back(c):
    page(c, FULL, 3.0)
    low, high = 1.5, 6.1
    for x0, at, seed, title, flow in ((0.4, AT[0], 4, "the turn", "electrons in"), (7.0, AT[1], 8, "the second peak", "electrons out")):
        metal(c, x0, low, x0 + 0.6, high)
        water(c, x0 + 0.6, low, x0 + 6.0, high)
        spots = crowd(70, x0 + 0.8, low + 0.2, x0 + 5.85, high - 0.2, 0.46, seed, lambda p: 1)
        due = 0.3
        for x, y in sorted(spots):
            gone = profile(at, 1e-6 * 120 * (x - x0 - 0.6) / 5.4)
            due += gone
            product = due >= 1
            due -= product
            c.circle((x, y), 0.13, color=OXIDIZED if product else REDUCED, width=1.1, fill="white" if product else REDUCED, layer=MARK)
        c.text((x0 + 3.0, high + 0.6), STRUT + r"\textbf{" + title + "}")
        y = 1.0
        c.arrow(*(((x0 + 1.5, y), (x0 + 0.3, y)) if "in" in flow else ((x0 + 0.3, y), (x0 + 1.5, y))), color="ink", width=1.2)
        c.text((x0 + 1.65, y), STRUT + flow, pos="right", gap=0)
    c.circle((3.2, 0.35), 0.13, color=REDUCED, width=1.1, fill=REDUCED, layer=MARK)
    c.text((3.45, 0.35), STRUT + "partner", pos="right", gap=0)
    c.circle((7.4, 0.35), 0.13, color=OXIDIZED, width=1.1, fill="white", layer=MARK)
    c.text((7.65, 0.35), STRUT + "product", pos="right", gap=0)
