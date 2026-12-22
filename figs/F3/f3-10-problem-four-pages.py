"""F3, Chapter 10, fig:odd-problem-four-pages. Four pages of a notebook, each with one far value and one remark."""

from _f3_10 import FAR, tint

from chb.figlib import FULL, figure

W, H = 5.6, 2.5
PAGES = (
    ("(a) mass of one bottle, in g", (52.14, 52.16, 51.25, 52.15, 52.13), 2, 2, "display after weighing 3: 52.15"),
    ("(b) water from one pipette, in g", (9.71, 9.97, 9.98, 9.99, 9.98), 0, 2, "balance switched on just before"),
    ("(c) colour of one solution, no unit", (0.412, 0.415, 0.631, 0.409, 0.414), 2, 3, "a drop ran down the glass"),
    ("(d) lead in five bags of soil, in mg/kg", (14, 12, 88, 15, 13), 2, 0, "same bag, analysed again: 86"),
)


@figure("f3-10-problem-four-pages", size=(FULL, 3.2), kind="drawing",
        alt="Four notebook pages with five numbers each. (a) Mass of one bottle in grams: 52.14, 52.16, 51.25, 52.15, 52.13; the display after "
            "weighing 3 said 52.15. (b) Water from one pipette in grams: 9.71, 9.97, 9.98, 9.99, 9.98; the balance was switched on just before. "
            "(c) Colour of one solution: 0.412, 0.415, 0.631, 0.409, 0.414; a drop ran down the glass. (d) Lead in five bags of soil in "
            "milligrams per kilogram: 14, 12, 88, 15, 13; the same bag analysed again gave 86.")
def four_pages(c):
    a = PAGES[0][1]
    assert sorted(str(a[2])) == sorted("52.15") and all(len(p[1]) == 5 for p in PAGES)
    for k, (title, values, far, digits, remark) in enumerate(PAGES):
        x, y = k % 2 * (W + 0.4), -(k // 2) * (H + 0.45)
        c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill="#FBF9F3", color="muted", width=0.7)
        c.text((x + 0.2, y + H - 0.35), title, pos="right", gap=0)
        for j, v in enumerate(values):
            xx = x + 0.6 + 1.1 * j
            if j == far:
                c.rounded_rect(xx - 0.48, y + 1.0, xx + 0.48, y + 1.6, 0.1, fill=tint(FAR, 0.8), color=FAR, width=0.7)
            c.label((xx, y + 1.3), f"{v:.{digits}f}", pos="center", color=FAR if j == far else "ink")
        c.text((x + 0.2, y + 0.4), remark, pos="right", gap=0)
