"""P3, Chapter 9, fig:ice-count. The unknowns, the conditions and the freedoms of six systems, as circles."""

from _p3_09 import HEAT, STOCK, WORK, page, rect, tint, words

from chb.figlib import FULL, figure

ROWS = (("vapour", 1, 1), ("ice and water", 1, 2), ("ice, water, vapour", 1, 3), ("salt water", 2, 1), ("salt water and ice", 2, 2), ("lime kiln: two solids, a gas", 2, 3))


@figure("p3-09-count-freedoms", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Six rows with components, phases and circles for the unknowns. Conditions cross circles out. Left over are 2 for vapour, 1 for ice and water, 0 for ice, water and vapour, 3 for salt water, 2 for salt water and ice, and 1 for the lime kiln.")
def count(c):
    page(c, FULL, 3.4)
    for x, t in ((5.45, "$C$"), (6.35, "$P$"), (12.6, r"$\mathcal{F}$")):
        words(c, x, 8.2, t)
    words(c, 9.2, 8.2, "unknowns (crossed: used up)", "mutedtext")
    for k, (name, C, P) in enumerate(ROWS):
        y = 7.25 - 1.18 * k
        unknowns, conditions = 2 + P * (C - 1), C * (P - 1)
        free = unknowns - conditions
        assert free == C - P + 2 >= 0
        if k % 2 == 0:
            rect(c, 0.05, y - 0.56, 13.4, y + 0.56, "#F3F4F6", None)
        words(c, 0.2, y, name, pos="right", size="small")
        words(c, 5.45, y, str(C))
        words(c, 6.35, y, str(P))
        for j in range(unknowns):
            x = 7.45 + 0.85 * j
            left = j < free
            c.circle((x, y), 0.29, n=40, fill=tint(WORK, 0.75) if left else "white", color=WORK if left else STOCK, width=1.4)
            if not left:
                c.segment((x - 0.27, y - 0.27), (x + 0.27, y + 0.27), color=HEAT, width=1.8)
        words(c, 12.6, y, str(free), WORK, size="normalsize")
