"""T4, Chapter 1, Section 4. The yield of the indigo fields of India, computed from the records (data/F6/indigo-trade)."""

from _t4_01 import FIELDS, FULL, GREY, INDIGO, WRONG, dot, figure, page, plot, says, words

H = 2.75
LOW, HIGH = min(FIELDS, key=lambda s: s[2]), max(FIELDS, key=lambda s: s[2])
assert round(LOW[2], 1) == 13.2 and round(HIGH[2], 1) == 26.2


@figure("t4-01-fields-of-indigo", size=(FULL, H), kind="graph", aspect="auto",
        alt="A graph of the yield of indigo in kilograms for a hectare against the season from 1894 to 1925. The dots go up and down between 13 and 26. The first is at 17.7. A shaded time from 1914 to 1918 is the war.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.6, 12.8, 6.0), (1893, 1927), (0, 30), range(1895, 1926, 5), (0, 10, 20, 30), "season that begins in", "kg of dye from one hectare", grid=True)
    a, b = at(1914, 0), at(1918, 30)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, width=0, fill="#EEF0F3", layer=0)
    words(c, (a[0] + b[0]) / 2, 1.95, "war", colour=GREY)
    c.path([at(y, v) for y, _, v in FIELDS], color=INDIGO, width=0.8, dash="dotted")
    for y, _, v in FIELDS:
        dot(c, *at(y, v), "measured", INDIGO)
    p = at(FIELDS[0][0], FIELDS[0][2])
    words(c, p[0] + 0.15, p[1] - 0.95, "17.7", pos="right", colour=INDIGO)
    c.segment((p[0] + 0.4, p[1] - 0.72), (p[0] + 0.05, p[1] - 0.12), color=INDIGO, width=0.8)
    says(c, 13.2, 0.3, "computed from land and crop in the records")
