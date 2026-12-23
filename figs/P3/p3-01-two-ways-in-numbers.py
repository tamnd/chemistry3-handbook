"""P3, Chapter 1, fig:zer-two-ways-in-numbers. Heat, work and the change of the energy on the two ways, as bars."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_01 import HEATING, WORK_1, WORK_2
from _p3_border import balance

from chb.figlib import WIDE, figure

W, H = WIDE + 0.35, 2.15
WAYS = (("way 1", round(HEATING - WORK_1), round(WORK_1)), ("way 2", round(HEATING - WORK_2), round(WORK_2)))
assert [w[1:] for w in WAYS] == [(2823, -2075), (2477, -1729)]
for _, q, w in WAYS:
    balance([q, w], 748)


@figure("p3-01-two-ways-in-numbers", size=(W, H), kind="drawing",
        alt="Three columns of bars for the two ways. Heat: plus 2823 joules on way 1 and plus 2477 on way 2. Work: minus 2075 and minus 1729. Change of the energy: plus 748 both times, and "
            "a dashed line joins the ends of the two equal bars.")
def numbers(c):
    page(c, W, H)
    k = 3.5 / 2823
    x = (1.6, 5.9, 9.6)
    for x0, words, colour in ((x[0], "heat $q$", HEAT), (x[1], "work $w$", WORK), (x[2], r"energy $\Delta U$", GREY)):
        c.text((x0, 4.95), STRUT + words, pos="right", gap=0, color=colour)
    for n, (name, q, w) in enumerate(WAYS):
        y = 3.35 - 2.0 * n
        c.text((0.1, y + 0.3), STRUT + name, pos="right", gap=0)
        for x0, value, colour in ((x[0], q, HEAT), (x[1], w, WORK), (x[2], 748, GREY)):
            c.polygon([(x0, y), (x0 + k * abs(value), y), (x0 + k * abs(value), y + 0.6), (x0, y + 0.6)], fill=tint(colour, 0.6), color=colour, width=0.9)
            if value == 748:
                c.text((x0 + k * 748 + 0.12, y + 0.3), STRUT + "$+748$ J", pos="right", gap=0, color=colour)
                continue
            c.text((x0, y + 0.62), STRUT + f"${'+' if value > 0 else '-'}{abs(value)}$ J", pos="above right", gap=0, color=colour)
    e = x[2] + k * 748
    c.path([(e, 1.0), (e, 4.3)], color="ink", width=0.9, dash="dashed")
    c.text((e + 0.1, 2.72), STRUT + "equal", pos="right", gap=0)
