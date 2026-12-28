"""T4, Chapter 7: the hall, the ions at the wall, the equation."""

from _t4_07 import arrow, BACK, chem, CHLORINE_INK, GREY, ion, page, panel, ROUND, SALT_INK, SODA_INK, tint, water, words

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-07-three-views-a-cell", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three panels. Left: a hall with rows of flat cells and thick bars for the current. Middle: sodium ions cross a dashed wall, chloride ions stay on the left, hydroxide ions on the right. Right: two sodium chloride and two water give chlorine, hydrogen and two sodium hydroxide.")
def f(c):
    page(c, FULL, H)
    for k, head in enumerate(("what you see", "what the particles do", "how we write it")):
        x = 0.2 + 4.45 * k
        panel(c, x, 0.2, x + 4.15, 5.7)
        words(c, x + 2.07, 6.15, head)
    for row in range(2):
        y = 1.2 + 1.95 * row
        for k in range(12):
            x = 0.6 + 0.27 * k
            c.polygon([(x, y), (x + 0.2, y), (x + 0.2, y + 1.15), (x, y + 1.15)], fill=tint(SALT_INK if k % 2 else GREY, 0.7), color=GREY, width=0.6)
        c.segment((0.45, y + 1.3), (3.95, y + 1.3), color=GREY, width=2.4)
        c.segment((0.45, y - 0.12), (3.95, y - 0.12), color=GREY, width=1.2)
    words(c, 2.27, 0.65, "a row of cells, side by side")
    water(c, 4.8, 1.2, 6.72, 5.4, CHLORINE_INK, 0.9)
    water(c, 6.72, 1.2, 8.65, 5.4, SODA_INK, 0.92)
    c.segment((6.72, 1.2), (6.72, 5.4), color=ROUND, width=2.2, dash="dashed")
    for x, y in ((5.2, 4.9), (5.9, 4.0), (5.2, 2.2)):
        ion(c, x, y, "Cl")
    for x, y in ((8.2, 4.7), (7.5, 3.9), (8.2, 2.0)):
        ion(c, x, y, "OH")
    for y in (4.75, 3.1, 1.75):
        ion(c, 6.2, y, "Na")
        arrow(c, [(6.5, y), (7.2, y)], colour=SALT_INK)
    words(c, 6.72, 0.7, "the wall lets one kind pass")
    for y, t, ink in ((4.7, chem("2NaCl + 2H2O"), SALT_INK), (3.0, chem("Cl2 + H2"), CHLORINE_INK), (2.3, "$+$ " + chem("2NaOH"), SODA_INK)):
        words(c, 11.17, y, t, colour=ink)
    arrow(c, [(11.17, 4.3), (11.17, 3.45)])
    words(c, 11.17, 1.1, ["two electrons", "for each line"])
