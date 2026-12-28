"""Q2, Chapter 2, fig:lev-price-error. Mean size of the error against the power of the price. Data: data/Q2/many-levels, errors.csv."""
from _q2_02 import COLOUR, FULL, STRUT, by_others, figure, frame, level, math, page
from _q2_02_shop import shop

PLACE = {3: 0, 4: 1, 5: 2, 7: 3}
SHIFT = {("B3LYP", "cc-pVTZ"): 0.17, ("wB97X-D", "cc-pVTZ"): -0.17}


@figure("q2-02-error-against-price", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Four columns for the prices 8, 16, 32 and 128 times for a molecule of twice the size, and the mean size of the error upwards on a scale with equal steps for equal factors. Nine points. In the column of 16 they lie from 16 to 135. "
            "The only point at 32 is as low as the better one of the two points at 128, and the other point at 128 is as high as a point at 16.")
def price(c):
    page(c, FULL, 3.2)
    f = frame(c, (0, 4), (math.log10(5), math.log10(200)), (1.4, 1.2, 13.3, 7.4))
    f.axes("", "", grid=False, xticks=[], xticklabels=[], yticks=[], yticklabels=[])
    for v in (5, 10, 20, 50, 100, 200):
        y = f(0, math.log10(v))[1]
        c.segment((1.4, y), (13.3, y), color="light", width=0.7)
        c.text((1.3, y), STRUT + str(v), pos="left", gap=0, size="footnotesize")
    for p, k in PLACE.items():
        if k:
            c.segment(f(k, math.log10(5)), f(k, math.log10(200)), color="light", width=0.7)
        c.text((f(k + 0.5, 0)[0], 0.85), STRUT + f"{2 ** p} times")
    for (m, basis), b in shop().items():
        at = f(PLACE[b["power"]] + 0.06, math.log10(b["size"]))
        by_others(c, at, COLOUR[m], r=0.13)
        c.text((at[0] + 0.2, at[1] + SHIFT.get((m, basis), 0)), STRUT + level(m, basis), pos="right", gap=0, color=COLOUR[m], size="small")
    c.text((0.05, 7.8), STRUT + "mean size of the error, kJ/mol", pos="right", gap=0)
    c.text((7.3, 0.3), STRUT + "what a molecule of twice the size costs")
