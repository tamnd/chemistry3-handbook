"""A1, Chapter 4, fig:spc-three-views. A glass of lemonade, a hundred of its acid molecules at pH 3.3, and the four formulas."""

from _a1_04 import CIT, CITRIC, STRUT, counts, crowd, form, frame, page, places

from chb.figlib import FULL, figure

COLOURS = "real"
N = counts(CITRIC, 3.3)
assert N == [39, 59, 2, 0]


@figure("a1-04-three-views-citrate", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three views. What you see: a glass of yellow lemonade. What the particles do: a crowd of a hundred dots, 39 pale with the digit 0, 59 light blue with "
            "the digit 1 and 2 darker with the digit 2. What the symbols say: the formulas of the four forms, with three, two, one and no protons to give.")
def views(c):
    page(c, FULL, 2.6)
    y0, y1 = 0.72, 5.85
    frame(c, 0.1, y0, 3.5, y1, "What you see", "one drink")
    frame(c, 3.75, y0, 8.75, y1, "What the particles do", "a crowd at pH 3.3")
    frame(c, 9.0, y0, 13.36, y1, "What the symbols say", "four forms")
    c.polygon([(0.98, 1.27), (0.82, 4.0), (2.78, 4.0), (2.62, 1.27)], fill="#F5EDA6", color=None)
    c.path([(0.75, 4.8), (0.95, 1.22), (2.65, 1.22), (2.85, 4.8)], color="#5B6472", width=1.1)
    c.segment((1.9, 1.6), (2.75, 5.5), color="#D05A4E", width=3.0)
    for x, y in places(12, (1.1, 1.5, 2.4, 3.7), 0.3, 6):
        c.circle((x, y), 0.06, n=12, fill="white", color="#C8B84A", width=0.4)
    crowd(c, (4.0, 0.97, 8.5, 5.6), N, 3, apart=0.385)
    for k, name in enumerate(CIT):
        y = 5.1 - 1.18 * k
        form(c, 9.45, y, k, 0.2)
        c.text((9.85, y), STRUT + name, pos="right")
        left = 3 - k
        c.text((13.2, y), STRUT + ("no proton left" if not left else "1 to give" if left == 1 else f"{left} to give"), pos="left", color="mutedtext")
