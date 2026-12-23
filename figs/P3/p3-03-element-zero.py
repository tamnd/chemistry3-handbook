"""P3, Chapter 3, fig:tab-sea. Two huts on a mountain, with heights from two zeros."""

from _p3_03 import GREY, HEAT, MATTER, STOCK, WATER, WORK, page, tint, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
VALLEY, LOW, HIGH = 600, 1100, 1800                      # metres from the sea


@figure("p3-03-element-zero", size=(W, 3.0), aspect="auto", kind="drawing",
        alt="A mountain with two huts above a valley, and the sea at the left. From the sea the huts are at 1100 m and 1800 m, from the valley at 500 m and 1200 m. "
            "The climb between them is 700 m in both columns.")
def sea(c):
    page(c, W, 3.0)
    y = lambda m: 1.0 + 5.6 * m / 2100
    assert (HIGH - LOW) == (HIGH - VALLEY) - (LOW - VALLEY) == 700
    c.path([(0, 0.4), (1.7, 0.4), (1.7, y(0)), (0, y(0))], closed=True, fill=WATER, color=None)
    ground = [(1.5, 0.4), (1.7, y(0)), (2.3, y(260)), (2.9, y(700)), (3.5, y(820)), (4.0, y(640)), (4.5, y(VALLEY)), (5.3, y(VALLEY)), (6.0, y(800)), (6.6, y(LOW)),
              (7.1, y(LOW)), (7.6, y(1450)), (8.1, y(HIGH)), (8.5, y(HIGH)), (8.9, y(2050)), (9.3, y(1900)), (9.6, y(1700)), (9.6, 0.4)]
    c.path(ground, closed=True, fill=tint(MATTER, 0.78), color=MATTER, width=1.0)
    for x, m in ((6.85, LOW), (8.3, HIGH)):
        c.path([(x - 0.16, y(m)), (x + 0.16, y(m)), (x + 0.16, y(m) + 0.24), (x, y(m) + 0.42), (x - 0.16, y(m) + 0.24)], closed=True, fill="#8B4513", color="ink", width=0.7)
    for m in (LOW, HIGH):
        c.segment((9.6 if m == HIGH else 9.6, y(m)), (12.6, y(m)), color="muted", width=0.7, dash="dotted")
    for x, zero, col, name in ((10.3, 0, WORK, "sea"), (11.75, VALLEY, GREY, "valley")):
        c.segment((x - 0.55, y(zero)), (x + 0.55, y(zero)), color=col, width=1.6)
        words(c, x, y(zero) - 0.35, "0, the " + name, col, size="footnotesize")
        for m in (LOW, HIGH):
            words(c, x, y(m) + 0.24, f"{m - zero} m", col)
        c.segment((x, y(zero)), (x, y(LOW) - 0.05), color=col, width=0.8)
    c.arrow((12.6, y(LOW)), (12.6, y(HIGH)), color=HEAT, width=1.8)
    c.text((12.05, (y(LOW) + y(HIGH)) / 2 + 0.05), r"\strut 700 m", color=HEAT, pos="center", gap=0, size="footnotesize")
    words(c, 0.75, y(0) + 0.3, "the sea", STOCK)
    words(c, 4.9, y(VALLEY) - 0.35, "the valley", STOCK)
