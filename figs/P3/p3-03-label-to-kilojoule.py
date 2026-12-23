"""P3, Chapter 3, fig:tab-label. The label of the biscuit, computed again."""

from _p3_03 import GREY, HEAT, STOCK, STRUT, page, rect, tint, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
ROWS = (("fat", 22, 9, 37), ("carbohydrate", 63, 4, 17), ("protein", 6, 4, 17), ("fibre", 3, 2, 8))


@figure("p3-03-label-to-kilojoule", size=(W, 2.5), aspect="auto", kind="drawing",
        alt="A table. Fat 22 g times 9 kcal is 198, carbohydrate 63 g times 4 is 252, protein 6 g times 4 is 24, fibre 3 g times 2 is 6, together 480 kcal. With 37, 17, 17 "
            "and 8 kJ the sum is 2011 kJ.")
def label(c):
    page(c, W, 2.5)
    kcal, kj = sum(g * a for _, g, a, _ in ROWS), sum(g * b for _, g, _, b in ROWS)
    assert (kcal, kj) == (480, 2011)
    x = (0.3, 4.3, 6.1, 7.7, 9.6, 11.3)
    for q, t in zip(x[1:], ("in 100 g", "kcal/g", "kcal", "kJ/g", "kJ")):
        words(c, q, 5.75, t, STOCK)
    c.segment((0.1, 5.35), (12.0, 5.35), color="ink", width=1.0)
    for k, (name, g, a, b) in enumerate(ROWS):
        y = 4.85 - 0.83 * k
        if k % 2:
            rect(c, 0.1, y - 0.41, 12.0, y + 0.41, tint(GREY, 0.93), None)
        words(c, x[0], y, name, pos="right")
        for q, t in zip(x[1:], (f"{g} g", rf"$\times\ {a}$", str(g * a), rf"$\times\ {b}$", str(g * b))):
            words(c, q, y, t)
    c.segment((0.1, 1.8), (12.0, 1.8), color="ink", width=0.8)
    words(c, x[0], 1.3, "on the packet", HEAT, pos="right")
    c.text((x[3], 1.3), STRUT + "480", color=HEAT, gap=0)
    c.text((x[5], 1.3), STRUT + "2011", color=HEAT, gap=0)
    words(c, 6.05, 0.4, "the factors are from the law of the European Union", GREY)
