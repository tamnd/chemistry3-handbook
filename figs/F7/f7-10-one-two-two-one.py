"""F7, Chapter 10, fig:cmb-one-two-two-one. The four floors of benzene with their patterns, changes of sign and electrons."""

from _f7_10 import DARK, TURN, beads, page, shelf, small_row

from chb.figlib import FULL, figure

FLOORS = [("A2u", r"\alpha + 2\beta", [(1, 1, 1, 1, 1, 1)]), ("E1g", r"\alpha + \beta", [(2, 1, -1, -2, -1, 1), (0, 1, 1, 0, -1, -1)]),
          ("E2u", r"\alpha - \beta", [(2, -1, -1, 2, -1, -1), (0, 1, -1, 0, 1, -1)]), ("B2g", r"\alpha - 2\beta", [(1, -1, 1, -1, 1, -1)])]


def changes(values):
    """How often the sign changes round the ring. A zero counts for nothing."""
    signs = [x for x in values if x]
    return sum(a * b < 0 for a, b in zip(signs, signs[1:] + signs[:1], strict=True))


@figure("f7-10-one-two-two-one", size=(FULL, 3.5), kind="drawing",
        alt="Four floors. Lowest, alpha plus 2 beta: one level with two electrons, the pattern 1, 1, 1, 1, 1, 1, no change of sign. Second, alpha plus beta: two levels with four electrons, the patterns 2, 1, minus 1, minus 2, minus 1, 1 and 0, 1, 1, 0, minus 1, minus 1, two changes. Third, alpha minus beta: two empty levels, four changes. Top, alpha minus 2 beta: one empty level with alternating signs, six changes.")
def floors(c):
    page(c, FULL, 3.5)
    c.arrow((0.65, 0.4), (0.65, 8.3), color="muted", width=0.9)
    c.label((0.5, 8.2), "E", pos="left", gap=0)
    for x, w in ((2.9, "levels"), (8.0, "patterns"), (12.0, "changes of sign")):
        c.text((x, 8.55), w)
    for k, (name, energy, sets) in enumerate(FLOORS):
        y, many = 1.05 + 2.1 * k, len(sets)
        w = 2.0 if many == 2 else 0.93
        c.label((0.9, y), energy, pos="right", gap=0, size="small")
        shelf(c, 3.3 - w / 2, y, w, small_row(name), many=many, electrons=2 * many if k < 2 else 0, color=TURN if k < 2 else DARK)
        for j, values in enumerate(sets):
            assert changes(values) == 2 * k
            beads(c, (8.0 + (2.5 * (j - 0.5) if many == 2 else 0), y), 0.72, values, big=0.34, size="footnotesize")
        c.text((12.0, y), str(2 * k))
