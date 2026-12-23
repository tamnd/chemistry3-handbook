"""S14, Chapter 2, fig:giv-ions-to-scale. Six ions to one scale."""

from _s14_02 import RADIUS, STRUT, ion, page

from chb.figlib import FULL, figure

ORDER = ("Mg^{2+}", "Na+", "K+", "F-", "O^{2-}", "Cl-")


@figure("s14-02-ions-to-scale", size=(FULL, 1.55), kind="particles",
        alt="Six balls to one scale with their radius in pm: Mg 2 plus 71, Na plus 99, K plus 134, F minus 133, O 2 minus 140, Cl minus 180.")
def ions_to_scale(c):
    page(c, FULL, 1.55)
    scale = 0.0072
    room = (13.46 - 0.3 - 2 * scale * sum(RADIUS.values())) / 5.0 - 0.02
    x = 0.15
    for name in ORDER:
        r = scale * RADIUS[name]
        shown = name.replace("+", "^{+}").replace("-", "^{-}") if "{" not in name else name
        ion(c, x + r, 2.35, "+" in name, r, shown)
        c.text((x + r, 0.55), STRUT + f"{RADIUS[name]} pm")
        x += 2 * r + room
