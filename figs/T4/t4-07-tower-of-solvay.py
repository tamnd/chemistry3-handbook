"""T4, Chapter 7: the idea of the tower."""

from _t4_07 import arrow, GREY, IONS, MASS, page, SALT_INK, says, SODA_INK, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-tower-of-solvay", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="A tall closed tower with five plates. Salt water with ammonia enters at the top and runs down from plate to plate. Carbon dioxide enters at the bottom and bubbles up. At the bottom water with white powder leaves. A curve beside it shows: fresh liquid at the top, spent liquid at the bottom.")
def f(c):
    page(c, FULL, H)
    x0, x1 = 5.4, 8.0
    c.rounded_rect(x0, 0.8, x1, 6.9, 0.3, fill="#ffffff", color="ink", width=1.6)
    for k in range(5):
        y = 1.9 + 1.0 * k
        left = k % 2 == 0
        a, b = (x0, x1 - 0.5) if left else (x0 + 0.5, x1)
        c.polygon([(a, y), (b, y), (b, y + 0.42), (a, y + 0.42)], fill=tint(SALT_INK, 0.55 + 0.08 * k), color=None)
        c.segment((a, y), (b, y), color="ink", width=1.4)
        e = b if left else a
        c.segment((e, y), (e, y + 0.42), color="ink", width=1.4)
        for i in range(5):
            c.circle((a + 0.3 + 0.38 * i, y + 0.14 + 0.13 * (i % 2)), 0.07, fill="#ffffff", color=GREY, width=0.7)
        s = b + 0.2 if left else a - 0.2
        arrow(c, [(s, y + 0.35), (s, y - 0.35)], colour=SALT_INK, width=1.2)
    c.polygon([(x0 + 0.1, 0.95), (x1 - 0.1, 0.95), (x1 - 0.1, 1.45), (x0 + 0.1, 1.45)], fill=tint(SALT_INK, 0.5), color=None)
    for i in range(9):
        c.circle((x0 + 0.35 + 0.24 * i, 1.08 + 0.1 * (i % 3)), 0.06, fill="#ffffff", color=SODA_INK, width=0.8)
    arrow(c, [(3.9, 6.5), (5.35, 6.5)], colour=SALT_INK)
    words(c, 2.2, 6.5, ["salt water", "with ammonia"], colour=SALT_INK)
    arrow(c, [(3.9, 1.65), (5.35, 1.65)])
    words(c, 2.4, 1.65, "carbon dioxide", colour=MASS)
    arrow(c, [(8.05, 1.2), (9.5, 1.2)], colour=SODA_INK)
    words(c, 11.3, 1.2, ["water with the", "white powder"], colour=SODA_INK)
    words(c, 10.9, 6.0, ["here the gas is nearly used up,", "and the liquid is fresh"])
    words(c, 10.9, 3.0, ["here the gas is strong, and", "the liquid has done its work"])
    arrow(c, [(2.4, 2.4), (2.4, 5.5)], colour=GREY)
    words(c, 3.55, 3.9, "gas goes up", colour=GREY)
    says(c, 13.3, 0.35, "drawn without sizes")
