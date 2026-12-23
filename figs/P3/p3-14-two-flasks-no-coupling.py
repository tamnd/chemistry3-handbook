"""P3, Chapter 14, fig:cou-two-flasks-no-coupling. Two closed flasks, each at rest, and one flask in which the oxygen moves."""

from _p3_14 import (
    CARBON,
    FULL,
    METAL,
    OXYGEN,
    PAY,
    SUM,
    UP,
    bow,
    co,
    figure,
    o2,
    page,
    solid,
    words,
)

H = 3.0


def flask(c, x, y, w, h):
    c.rounded_rect(x, y, x + w, y + h, 0.3, color="ink", width=1.2)


def ore(c, x, y):
    solid(c, (x, y), ["omoomo", "omoomo"], {"m": METAL, "o": OXYGEN}, 0.16)


def coal(c, x, y):
    solid(c, (x, y), ["ccccc", " cccc"], {"c": CARBON}, 0.16)


@figure("p3-14-two-flasks-no-coupling", size=(FULL, H), kind="drawing",
        alt="Left: two closed flasks at 1000 K. In the first one tin ore with 6.5 times ten to the minus 20 bar of oxygen over it, in the second one carbon and carbon monoxide with 1.3 "
            "times ten to the minus 21 bar. Both are at rest. Right: one flask with both solids. An arrow takes oxygen from the ore to the carbon, and carbon monoxide leaves.")
def flasks(c):
    page(c, FULL, H)
    words(c, (3.3, 7.25), "two flasks, and each comes to rest")
    words(c, (10.2, 7.25), "one flask, one reaction", colour=SUM)
    flask(c, 0.2, 1.7, 2.9, 4.9)
    flask(c, 3.5, 1.7, 2.9, 4.9)
    ore(c, 0.85, 2.0)
    coal(c, 4.3, 2.0)
    o2(c, (1.1, 4.9), turn=0.5)
    o2(c, (2.3, 5.8), turn=-0.4)
    o2(c, (2.2, 3.9), turn=0.2)
    o2(c, (4.4, 5.6), turn=0.3)
    co(c, (5.6, 4.4), turn=0.6)
    co(c, (4.3, 3.9), turn=-0.6)
    co(c, (5.7, 5.8), turn=2.2)
    words(c, (1.65, 0.95), [r"$p_{\ce{O2}} = 6.5 \times 10^{-20}$", "bar"], colour=UP)
    words(c, (4.95, 0.95), [r"$p_{\ce{O2}} = 1.3 \times 10^{-21}$", "bar"], colour=PAY)
    c.segment((6.85, 0.4), (6.85, 7.4), color="light", width=0.8)
    c.path([(7.5, 6.6), (7.5, 1.7), (13.0, 1.7), (13.0, 6.6)], width=1.2)
    ore(c, 7.85, 1.9)
    coal(c, 11.0, 1.9)
    bow(c, [(8.6, 2.6), (8.9, 3.9), (10.2, 4.6), (11.35, 3.9), (11.7, 2.65)], OXYGEN, 1.6)
    o2(c, (10.2, 4.15), turn=0.1)
    c.arrow((12.2, 2.75), (12.2, 6.95), color=CARBON, width=1.2)
    co(c, (12.6, 5.6), turn=0.9)
    co(c, (11.8, 6.0), turn=-0.5)
    words(c, (9.4, 5.6), [r"$\ce{O2}$ goes from the ore", "to the carbon"], colour=OXYGEN)
    words(c, (10.25, 0.95), ["50 times too much for the carbon,", "again and again"], colour=SUM)
