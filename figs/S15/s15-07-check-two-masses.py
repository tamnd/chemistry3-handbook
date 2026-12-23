"""S15, Chapter 7, fig:run-check-two-masses. Two pans with 28.0 g of iron and 28.0 g of sulfur."""

from _s15 import STRUT, page, pocket_scale

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("s15-07-check-two-masses", size=(FULL, 1.5), kind="drawing",
        alt="Two pocket scales, each with 28.0 g on its display. On the left one lies a small heap of grey iron powder, on the right one a larger heap of yellow sulfur powder.")
def f(c):
    page(c, FULL, 1.5)
    for x, name, colour, w, h in ((3.3, "iron, Fe", "#6B7280", 0.75, 0.55), (10.1, "sulfur, S", "#EAC91C", 1.2, 0.95)):
        y = pocket_scale(c, x, 0.95, "28.0 g", 3.4)
        c.path([(x - w, y), (x - 0.55 * w, y + 0.55 * h), (x - 0.12 * w, y + 0.95 * h), (x + 0.12 * w, y + h), (x + 0.6 * w, y + 0.5 * h), (x + w, y)], closed=True, width=0.7,
               fill=tint(colour, 0.25))
        c.text((x, 0.5), STRUT + name)
