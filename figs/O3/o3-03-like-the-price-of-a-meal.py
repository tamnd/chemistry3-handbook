"""O3, Chapter 3: like the price of a meal."""

from _o3_03_draw import FULL, page, EMPTY_INK, FULL_INK, GREY, way, words, figure


@figure("o3-03-like-the-price-of-a-meal", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two ways to split a receipt of 24 euros for a large pizza. In the upper row the small pizza for one costs 14 "
            "with Ada, and Bo adds 10. In the lower row the small pizza is with Bo, and Ada adds 10.")
def like_the_price_of_a_meal(c):
    page(c, FULL, 2.4)
    for y, first, second, a, b in ((4.35, "Ada", "Bo", FULL_INK, EMPTY_INK), (1.35, "Bo", "Ada", EMPTY_INK, FULL_INK)):
        for x, r, text in ((1.35, 0.12, "nobody eats"), (6.75, 0.72, f"{first} eats alone"), (12.0, 1.05, "both eat")):
            if r > 0.2:
                c.circle((x, y), r, fill="#F2D9A6", color="#B7791F", width=1.6)
                c.circle((x, y), 0.8 * r, fill="#E9A15B", color=None)
                for k in range(8):
                    u = way(45 * k + 20)
                    c.circle((x + 0.5 * r * u[0], y + 0.5 * r * u[1]), 0.09, fill="#B4532A", color=None)
            else:
                c.circle((x, y), 0.5, color=GREY, width=1.0, dash="dashed")
            words(c, x, y - 1.25 if r > 0.8 else y - 1.05, text, "mutedtext")
        for p, q, who, v, ink in ((2.15, 5.7, first, 14, a), (7.75, 10.7, second, 10, b)):
            c.arrow((p, y), (q, y), color=ink, width=1.2)
            words(c, (p + q) / 2, y + 0.3, f"{who}: {v} euros", ink)
