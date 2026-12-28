"""E3, Chapter 12, fig:mbc-check-way. Four jars and the molecules that were found in each of them."""

from _e3_12 import (
    ACID,
    ALCOHOL,
    FULL,
    WATER,
    ball,
    drop,
    figure,
    gas,
    jar,
    page,
    tint,
    words,
)


@figure("e3-12-check-which-way", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four jars with numbers. Jar 1 has two balls of lactic acid. Jar 2 has two balls of alcohol and two rings of gas above "
            "it. Jar 3 has six drops of water and six rings of gas. Jar 4 has one lactic acid, one alcohol and one ring of gas.")
def check_which_way(c):
    page(c, FULL, 2.6)
    IN = {1: [ACID] * 2, 2: [ALCOHOL] * 2, 3: [WATER] * 6, 4: [ACID, ALCOHOL]}
    OUT = {1: 0, 2: 2, 3: 6, 4: 1}
    for n in range(1, 5):
        x = 1.85 + 3.25 * (n - 1)
        jar(c, x, 1.75, 2.1, 2.3, 0.8, tint(WATER, 0.92), lid=False)
        for k, color in enumerate(IN[n]):
            u, v = x + 0.62 * (k % 3) - 0.31 * (min(len(IN[n]), 3) - 1), 2.5 + 0.55 * (k // 3)
            if color == WATER:
                drop(c, u, v - 0.08, 0.13)
            else:
                ball(c, u, v, color, 0.17)
        for k in range(OUT[n]):
            gas(c, x + 0.55 * (k % 3) - 0.275 * (min(OUT[n], 3) - 1), 4.65 + 0.5 * (k // 3), 0.17)
        words(c, x, 6.0, f"jar {n}")
    y = 0.65
    ball(c, 1.2, y, ACID, 0.15)
    words(c, 1.5, y, "lactic acid", "right")
    ball(c, 4.5, y, ALCOHOL, 0.15)
    words(c, 4.8, y, "alcohol", "right")
    gas(c, 7.35, y, 0.15)
    words(c, 7.65, y, "carbon dioxide", "right")
    drop(c, 11.2, y - 0.08, 0.13)
    words(c, 11.5, y, "water", "right")
