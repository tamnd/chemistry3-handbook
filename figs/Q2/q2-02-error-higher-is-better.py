"""Q2, Chapter 2, fig:lev-higher. Two errors as two arrows, in a small and in a large set. Data: data/Q2/water-map, map.csv."""
from _q2_02 import BAD, COLOUR, FORCE, FULL, STRUT, computed, figure, level, num, page, table

METHOD, SMALL, LARGE, REFERENCE = "LDA", "6-31g*", "cc-pvqz", 974.8


@figure("q2-02-error-higher-is-better", size=(FULL, 2.3), kind="drawing",
        alt="Two lines with an axis for the error of the energy that takes water apart. In the small set the arrow of the method goes to the right of zero and the arrow of the set goes back, and the sum ends near zero. "
            "In the large set only the arrow of the method is left, and the sum is far from zero.")
def higher(c):
    page(c, FULL, 2.3)
    e = {r["set"]: float(r["to_atoms_kJ_mol"]) - REFERENCE for r in table("water-map", "map") if r["method"] == METHOD}
    of_method = e[LARGE]
    ends = (0, of_method, e[SMALL])
    low, high = min(ends), max(ends)
    unit = 7.6 / (high - low)

    def x(v):
        return 4.3 + (v - low) * unit

    c.segment((x(0), 0.6), (x(0), 5.2), color="muted", width=1.0)
    c.text((x(0), 5.5), STRUT + "reference")
    for y, basis, parts in ((3.6, SMALL, ((0, of_method, COLOUR[METHOD], "method"), (of_method, e[SMALL], FORCE, "set"))), (1.3, LARGE, ((0, of_method, COLOUR[METHOD], "method"),))):
        c.text((0.05, y), STRUT + level(METHOD, basis), pos="right", gap=0, color=COLOUR[METHOD])
        for i, (a, b, colour, word) in enumerate(parts):
            at = y + 0.55 - 0.62 * i
            c.arrow((x(a), at), (x(b), at), color=colour, width=2.2)
            c.text(((x(a) + x(b)) / 2, at + 0.3), STRUT + f"error of the {word} {num(b - a, 0, sign=True)}", color=colour, size="small")
        end = parts[-1][1]
        computed(c, (x(end), y - 0.55), BAD, r=3.0)
        c.text((x(end), y - 0.55), STRUT + "sum " + num(end, 0, sign=True) + " kJ/mol", pos="right" if x(end) < 9 else "left", gap=6)
