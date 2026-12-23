"""P4, Chapter 10, fig:whl-takes. An antioxidant gives its hydrogen atom to the carrier, and a lazy radical is left."""

from _p4_10 import BACK, FORWARD, FULL, GREY, HIDDEN, electron, math, page, pill, way

from chb.figlib import figure


@figure("p4-10-brake-takes-the-carrier", size=(FULL, 2.35), kind="mechanism",
        alt="The carrier ROO with one electron without a partner meets the antioxidant, written as Inh with a hydrogen atom H. The hydrogen atom "
            "goes over to the carrier. What comes out is ROOH, which does not carry the chain, and Inh with one electron, a radical that "
            "does not go on.")
def takes(c):
    page(c, FULL, 2.35)
    top, low = 4.3, 1.5
    pill(c, 2.0, top, "\\mathrm{ROO}", HIDDEN, 0.95, 0.5, math=True)
    electron(c, 2.85, top + 0.4, 0)
    c.text((2.0, top + 0.9), "the carrier", pos="center", color=HIDDEN)
    pill(c, 2.0, low, "\\mathrm{Inh}\\,\\text{-}\\,\\mathrm{H}", FORWARD, 0.95, 0.5, math=True)
    c.text((2.0, low - 0.9), "the antioxidant", pos="center", color=FORWARD)
    c.path([(2.5 + 0.45 * math.sin(math.pi * k / 40), low + 0.55 + (top - low - 1.1) * k / 40) for k in range(41)], color=BACK, width=1.4, arrow="->")
    c.text((3.15, (top + low) / 2), "a hydrogen atom", pos="right", gap=0, color=BACK)
    for y in (top, low):
        way(c, (3.4 if y == top else 3.4, y), (6.6, y), color="ink", width=1.4)
    pill(c, 7.8, top, "\\mathrm{ROOH}", GREY, 0.95, 0.5, math=True)
    c.text((9.0, top), "a molecule, no carrier", pos="right", gap=0)
    pill(c, 7.8, low, "\\mathrm{Inh}", FORWARD, 0.95, 0.5, math=True)
    electron(c, 8.65, low + 0.4, 0)
    c.text((9.0, low + 0.22), "a lazy radical,", pos="right", gap=0)
    c.text((9.0, low - 0.24), "it does not go on", pos="right", gap=0)
