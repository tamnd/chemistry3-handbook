"""I2, Chapter 10, fig:stb-where. All ammonia is free or held, and the circle of the two unknowns. 0.10 mol/L of ammonia with 0.010 of nickel."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, free_from_totals, mean

from chb.figlib import FULL, figure, tint

H = 2.4
OPEN, HELD = "#0E7490", "#1D4ED8"


@figure("i2-10-where-is-the-ammonia", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A long bar, all ammonia, cut into a longer free part and a shorter held part. Below it a circle of two boxes: free ammonia gives the mean "
            "number, and the mean number gives what is held and so what is free.")
def where(c):
    page(c, FULL, H)
    free = free_from_totals(AMMONIA["Ni"], 0.010, 0.10)
    assert abs(free - 0.0646) < 5e-5 and abs(free + 0.010 * mean(AMMONIA["Ni"], free) - 0.10) < 1e-9
    a, b = 0.3, 13.1
    m = a + (b - a) * free / 0.10
    for p, q, hue, words in ((a, m, OPEN, "free ammonia"), (m, b, HELD, "held by nickel")):
        c.polygon([(p, 4.1), (q, 4.1), (q, 4.95), (p, 4.95)], fill=tint(hue, 0.78), color=hue, width=1.1)
        c.text(((p + q) / 2, 4.52), STRUT + words, gap=0, color=hue)
    c.text((a, 5.55), STRUT + "all ammonia that was put in", pos="right", gap=0)
    for x, hue, words in ((3.2, OPEN, "what is free"), (10.2, HELD, "the mean number")):
        c.rounded_rect(x - 1.9, 1.35, x + 1.9, 2.15, 0.12, color=hue, width=1.3, fill="white")
        c.text((x, 1.75), STRUT + words, gap=0, color=hue)
    c.path([(3.2, 2.2), (3.9, 2.7), (5.2, 3.0), (6.7, 3.08), (8.2, 3.0), (9.5, 2.7), (10.15, 2.24)], color="ink", width=1.3, arrow="->")
    c.path([(10.2, 1.3), (9.5, 0.8), (8.2, 0.5), (6.7, 0.42), (5.2, 0.5), (3.9, 0.8), (3.25, 1.26)], color="ink", width=1.3, arrow="->")
    c.text((6.7, 2.7), STRUT + "with the constants", gap=0, color="mutedtext")
    c.text((6.7, 0.82), STRUT + "with the amounts", gap=0, color="mutedtext")
