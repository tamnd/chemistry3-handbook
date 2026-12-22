"""F4, Chapter 4, fig:cpx-masses. Masses of silver chloride from 1.00 g of three salts, computed."""

from _f4_cobalt import ALL, FORMULA, MASS, SALTS, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-silver-masses", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Three bars that start at the same line. The orange salt gives 1.61 g of silver chloride, the purple one 1.14 g "
            "and the green one 0.614 g. Dashed outlines show 1.61 g, 1.72 g and 1.84 g, the masses if all three chlorines "
            "were free.")
def silver_masses(c):
    page(c, FULL, 1.95)
    left, k = 3.5, 4.4
    for g in (0, 0.5, 1.0, 1.5, 2.0):
        x = left + k * g
        c.segment((x, 0.95), (x, 4.6), color="light", width=0.7)
        c.label((x, 0.68), f"{g:.1f}", pos="center")
    c.text((left + k, 0.2), "silver chloride from 1.00 g of the salt, in g", color="muted")
    for i, (_, _, colour, _, out) in enumerate(SALTS):
        y = 3.62 - 1.15 * i
        c.label((left - 0.25, y + 0.35), FORMULA[i], pos="left", gap=0)
        if out < 3:
            c.path([(left, y), (left + k * ALL[i], y), (left + k * ALL[i], y + 0.7), (left, y + 0.7)], closed=True, color="muted",
                   dash="dashed", width=0.8)
        c.polygon([(left, y), (left + k * MASS[i], y), (left + k * MASS[i], y + 0.7), (left, y + 0.7)], fill=tint(colour, 0.35),
                  color=colour, width=1.0)
        c.label((left + k * MASS[i] - 0.12, y + 0.35), f"{MASS[i]:.3g}" + r"\ \mathrm{g}", pos="left", gap=0)
