"""T4, Chapter 1, Section 3. A house of a dye works, after a description in words of 1914 (gardner1915, page 327)."""

from _t4_01 import FILL, FULL, GREY, INDIGO, MAUVE, TAR, arrow, drum, figure, flask, page, person, rect, tint, words

COLOURS = "real"
H = 3.2


@figure("t4-01-works-laboratory", size=(FULL, H), kind="drawing",
        alt="A house with four floors cut open. On the top floor people work at benches with flasks. On the floor below stand a few vessels as high as a person. On the two lower floors stand large vessels and barrels. Arrows on the left lead down from floor to floor, and one arrow leads back up from the trial floor. Words on the right: laboratory, grams; trial floor, kilograms; works, tonnes.")
def way(c):
    page(c, FULL, H)
    x0, x1, h, y0 = 2.6, 9.6, 1.62, 0.35
    rect(c, x0, y0, x1, y0 + 4 * h, width=1.6, fill="#FBF7F0", layer=FILL)
    rect(c, x0, y0, x1, y0 + 4 * h, width=1.6)
    c.path([(x0 - 0.25, y0 + 4 * h), (x1 + 0.25, y0 + 4 * h), (x1 - 0.5, y0 + 4 * h + 0.7), (x0 + 0.5, y0 + 4 * h + 0.7)], closed=True, color="ink", width=1.2, fill=tint("#A65E45", 0.35))
    for k in (1, 2, 3):
        c.segment((x0, y0 + k * h), (x1, y0 + k * h), width=1.4)
    y = y0 + 3 * h
    for k, u in enumerate((3.5, 5.5, 7.5)):
        rect(c, u, y, u + 1.1, y + 0.55, width=0.9, fill=tint("#A9793F", 0.5))
        flask(c, u + 0.3, y + 0.55, 0.55, (MAUVE, "#D0342C", INDIGO)[k])
        flask(c, u + 0.8, y + 0.55, 0.4, ("#E3B341", MAUVE, "#0F6868")[k])
        person(c, u + 1.45, y, 1.15)
    y = y0 + 2 * h
    for u in (3.6, 5.2, 6.8):
        drum(c, u, y, 0.75, 1.0, MAUVE if u < 4 else INDIGO if u < 6 else GREY, 0.55)
        c.segment((u, y + 0.95), (u, y + 1.35), width=1.2)
    person(c, 8.2, y, 1.15)
    for f in (0, 1):
        y = y0 + f * h
        for j in range(3):
            drum(c, 3.6 + 1.75 * j, y, 1.4, 1.38, (MAUVE, INDIGO, "#D0342C")[(j + f) % 3], 0.5)
        person(c, 8.75, y, 1.15)
    for k, (a, b) in enumerate((("laboratory", "grams"), ("trial floor", "kilograms"), ("works", "tonnes"))):
        yy = y0 + (3.5 if k == 0 else 2.5 if k == 1 else 1.0) * h
        words(c, 9.85, yy, [a, b], pos="right")
    for k, w in ((3, 3.2), (2, 1.6)):
        arrow(c, [(2.0, y0 + (k + 0.6) * h), (2.0, y0 + (k - 0.6) * h)], colour=MAUVE, width=w)
    arrow(c, [(1.3, y0 + 2.4 * h), (1.3, y0 + 3.6 * h)], colour=GREY, width=1.6, dash="dashed")
    words(c, 0.6, y0 + 3 * h, ["no", "good"], colour=GREY)
