"""P6, Chapter 5, fig:stp-co-levels. The first six levels of CO that turns, one short line for each state."""

from _p6_05 import CO, ENERGY, FULL, GREY, MANY, SMALL, WAY, page, words

from chb.figlib import figure


@figure("p6-05-co-levels-with-numbers", size=(FULL, 3.3), kind="energy-profile",
        alt="Six levels, J from 0 to 5, at 0, 5.5, 16.6, 33.2, 55.3 and 83.0 kelvin. The levels have 1, 3, 5, 7, 9 and 11 short "
            "lines, one for each state. The distance of two levels grows from 5.5 to 27.7 kelvin.")
def f(c):
    page(c, FULL, 3.3)
    y0, k = 0.75, 6.35 / 83
    words(c, 1.0, 7.95, "level")
    words(c, 5.7, 7.95, "states, one short line each", color=MANY)
    words(c, 10.35, 7.95, "states", color=MANY)
    words(c, 12.2, 7.95, "energy / K", color=ENERGY)
    for j in range(6):
        e = j * (j + 1) * CO
        assert f"{e:.1f}" == ("0.0", "5.5", "16.6", "33.2", "55.3", "83.0")[j]
        y = y0 + k * e
        words(c, 1.0, y, f"$J = {j}$")
        for m in range(-j, j + 1):
            c.segment((5.7 + 0.66 * m - 0.27, y), (5.7 + 0.66 * m + 0.27, y), color=WAY, width=1.8)
        words(c, 10.35, y, str(2 * j + 1), color=MANY)
        words(c, 12.2, y, f"{e:.1f}" if j else "0", color=ENERGY)
    c.segment((9.6, y0), (9.6, y0 + k * 2 * CO), color=GREY, width=0.8, arrow="<->")
    c.segment((9.6, y0 + k * 20 * CO), (9.6, y0 + k * 30 * CO), color=GREY, width=0.8, arrow="<->")
    words(c, 9.45, y0 + k * 25 * CO, "27.7", size=SMALL, color=GREY, pos="left")
    words(c, 9.45, y0 + k * CO, "5.5", size=SMALL, color=GREY, pos="left")
    assert round(10 * CO, 1) == 27.7
