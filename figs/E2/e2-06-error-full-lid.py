"""E2, Chapter 6: the wrong picture of one black lid and the better one of many layers."""

from _e2_06 import FINE, FULL, HEAT, INK, cross, figure, ground, heat, page, tint, words

H = 3.1


@figure("e2-06-error-full-lid", size=(FULL, H), kind="drawing",
        alt="Left, struck out by two red lines: the ground and one black lid over it that stops the light, and a second coat of paint beside it. Right: two piles of layers beside each other. In the left pile light for space leaves from the fourth layer at 5.5 km and 253 K; in the right pile with more CO2 from the fifth layer, higher and colder, and the ray is thinner.")
def draw(c):
    page(c, FULL, H)
    ground(c, 0.2, 4.6, 0.9)
    for k, (y, name) in enumerate(((4.3, "first coat"), (4.62, "second coat"))):
        c.polygon([(0.4, y), (4.4, y), (4.4, y + 0.26), (0.4, y + 0.26)], fill="#1F2937" if k == 0 else "#4B5563", color=INK, width=0.6)
    words(c, 2.4, 5.35, "second coat of black")
    for x in (1.2, 2.4, 3.6):
        heat(c, (x, 1.0), (x, 4.2))
    cross(c, 0.3, 0.7, 4.5, 6.0)
    words(c, 2.4, 6.9, "one lid", "#B91C1C")
    c.segment((5.1, 0.4), (5.1, 7.3), color="muted", width=0.6)
    for x, n, name, gone, wide in ((5.6, 3, "280 ppm", "5.5 km, 253 K", 2.4), (9.7, 4, "560 ppm", "7.9 km, 237 K", 1.5)):
        words(c, x + 1.75, 7.3, name)
        ground(c, x, x + 3.5, 0.9)
        for k in range(5):
            y = 1.35 + 0.85 * k
            inside = k <= n
            c.polygon([(x, y), (x + 3.5, y), (x + 3.5, y + 0.55), (x, y + 0.55)], fill=tint(HEAT, 0.45 + 0.1 * k) if inside else "white", color="muted", width=0.7)
            if k < n:
                heat(c, (x + 0.45, y + 0.32), (x + 0.45, y + 1.0), width=0.9, amp=0.05, long=0.2)
        y = 1.35 + 0.85 * n + 0.3
        heat(c, (x + 0.45, y + 0.02), (x + 0.45, 6.75), width=wide, amp=0.09)
        words(c, x + 0.85, y - 0.02, gone, pos="right", size=FINE)
    words(c, 9.4, 0.3, "the last layer lies higher and is colder")
