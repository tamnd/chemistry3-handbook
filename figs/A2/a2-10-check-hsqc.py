"""A2, Chapter 10, fig:crs-check-hsqc. A table of an HSQC map with two gaps."""

from _a2_10 import CARBON, FULL, GREY, PROTON, STRUT, WRONG, figure, page, tint


@figure("a2-10-check-hsqc", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left the list of four carbon lines: 171.1, 60.4, 21.0 and 14.2. Right a table with the columns proton, hydrogen atoms and "
            "carbon. Row 1: 4.12, 2H, and a gap 1. Row 2: 2.04, 3H, 21.0. Row 3: 1.26, a gap 2, and 14.2.")
def table(c):
    page(c, FULL, 2.0)
    c.rounded_rect(0.3, 0.3, 3.5, 4.8, 0.12, color=GREY, width=0.8, fill="white")
    c.text((1.9, 4.4), STRUT + "carbon lines", color=CARBON)
    for k, v in enumerate(("171.1", "60.4", "21.0", "14.2")):
        c.text((1.9, 3.55 - 0.85 * k), STRUT + v)
    x, w = 4.6, (3.0, 3.0, 2.4)
    c.polygon([(x, 0.3), (x + 8.4, 0.3), (x + 8.4, 4.8), (x, 4.8)], color=GREY, width=0.8, fill="white")
    edges = [x, x + 3.0, x + 6.0, x + 8.4]
    for j, (words, ink) in enumerate((("proton, in ppm", PROTON), ("hydrogen atoms", PROTON), ("carbon", CARBON))):
        c.text(((edges[j] + edges[j + 1]) / 2, 4.3), STRUT + words, color=ink)
    for j in (1, 2):
        c.segment((edges[j], 0.3), (edges[j], 4.8), color=GREY, width=0.5)
    for k, row in enumerate((("4.12", "2H", None), ("2.04", "3H", "21.0"), ("1.26", None, "14.2"))):
        y = 3.2 - 1.15 * k
        c.segment((x, y + 0.6), (x + 8.4, y + 0.6), color=GREY, width=0.5)
        for j, v in enumerate(row):
            m = (edges[j] + edges[j + 1]) / 2
            if v:
                c.text((m, y), STRUT + v)
            else:
                c.rounded_rect(m - 0.75, y - 0.38, m + 0.75, y + 0.38, 0.08, color=WRONG, width=1.2, fill=tint(WRONG, 0.92))
                c.text((m, y), STRUT + ("gap 1" if k == 0 else "gap 2"), color=WRONG)
