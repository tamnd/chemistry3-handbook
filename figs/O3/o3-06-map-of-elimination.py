"""O3, Chapter 6: map of elimination."""

from _o3_06 import PASS, Land, lines, page, shade, the_map, words

from chb.figlib import FULL, figure


@figure("o3-06-map-of-elimination", size=(FULL, 2.95), aspect="auto", kind="phase-map",
        alt="A square map with lines of equal height each 20 kilojoule per mole. Start below left at 0 and alkene above right at minus 20 are light. "
            "The corners above left and below right are dark, at 150. A road goes from corner to corner over a ring near the middle, at "
            "110.")
def map_of_elimination(c):
    page(c, FULL, 2.95)
    at = the_map(c, 2.4, 0.85, 5.9, Land())
    for p, name, pos in (((0.04, 0.95), "150", "right"), ((0.96, 0.05), "150", "left"), ((0.15, 0.05), "0", "right"), ((0.86, 0.95), "$-20$", "left")):
        words(c, *at(*p), name, pos=pos)
    words(c, 2.4, 7.03, "cation")
    words(c, 8.3, 0.53, "carbanion")
    x, y = at(*Land().top())
    c.segment((x + 0.16, y - 0.05), (8.75, 3.0), color=PASS, width=0.7)
    words(c, 8.85, 3.0, "the pass, 110 kJ/mol", PASS, "right")
    words(c, 8.85, 6.55, "height, kJ/mol", pos="right")
    for k, v in enumerate((140, 100, 60, 20, -20)):
        c.polygon([(9.0, 5.85 - 0.5 * k), (9.55, 5.85 - 0.5 * k), (9.55, 6.25 - 0.5 * k), (9.0, 6.25 - 0.5 * k)], fill=shade(v + 10), color="ink", width=0.5)
        words(c, 9.75, 6.05 - 0.5 * k, f"{v} to {v + 20}" if v >= 0 else "below 0", pos="right")
    lines(c, 8.85, 1.6, ["one line for", "each 20 kJ/mol"], "mutedtext", "right")
