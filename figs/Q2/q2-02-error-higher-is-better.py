"""Q2, Chapter 2, fig:lev-higher. Two errors as two arrows, in a smaller and in a larger set. Data: data/Q2/many-levels, water-map.csv."""
from _q2_02 import BAD, COLOUR, FORCE, FULL, STRUT, by_others, figure, level, num, page, water_map

METHOD, SMALL, LARGE = "MP2", "cc-pVTZ", "aug-cc-pVQZ"


@figure("q2-02-error-higher-is-better", size=(FULL, 2.3), kind="drawing",
        alt="Two lines with an axis for the error of the energy of making water. In the smaller set the arrow of the method goes to the left of zero and the arrow of the set goes back beyond it, and the sum ends near zero. "
            "In the larger set only the arrow of the method is left, and the sum is farther from zero.")
def higher(c):
    page(c, FULL, 2.3)
    e = {s: water_map()[METHOD, s][0] for s in (SMALL, LARGE)}
    of_method = e[LARGE]
    low, high = min(0, *e.values()), max(0, *e.values())
    unit = 6.2 / (high - low)

    def x(v):
        return 4.4 + (v - low) * unit

    c.segment((x(0), 0.6), (x(0), 5.2), color="muted", width=1.0)
    c.text((x(0), 5.5), STRUT + "reference")
    for y, basis, parts in ((3.6, SMALL, ((0, of_method, COLOUR[METHOD], "method"), (of_method, e[SMALL], FORCE, "set"))), (1.3, LARGE, ((0, of_method, COLOUR[METHOD], "method"),))):
        c.text((0.05, y), STRUT + level(METHOD, basis), pos="right", gap=0, color=COLOUR[METHOD])
        for i, (a, b, colour, word) in enumerate(parts):
            at = y + 0.55 - 0.62 * i
            c.arrow((x(a), at), (x(b), at), color=colour, width=2.2)
            c.text(((x(a) + x(b)) / 2, at + 0.3), STRUT + f"error of the {word} {num(b - a, 0, sign=True)}", color=colour, size="small")
        end = parts[-1][1]
        by_others(c, (x(end), y - 0.6), BAD, r=0.13)
        c.text((x(end), y - 0.55), STRUT + "sum " + num(end, 0, sign=True) + " kJ/mol", pos="right", gap=6)
