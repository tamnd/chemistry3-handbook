"""P6, Chapter 8, fig:qui-opening. The twelve lines about diamond of the paper of 1907, set again."""

from _p6_08 import CAL, FULL, GREY, SMALL, WAY, WEBER, page, rect, words

from chb.figlib import figure

COLUMNS = (2.2, 4.9, 10.9)


@figure("p6-08-opening-page-of-1907", size=(FULL, 3.4), kind="drawing",
        alt="A page with twelve lines. The temperatures go from 222.4 to 1258.0 kelvin and the heats from 0.762 to 5.507 calories, which is "
        "3.19 to 23.04 joules. The last column goes from 0.1679 to 0.9493, but its tenth number is 9.6638.")
def f(c):
    page(c, FULL, 3.4)
    rect(c, 0.6, 0.25, 12.8, 8.45, color=GREY, fill=GREY, k=0.96, width=0.7)
    rect(c, 6.35, 0.45, 9.0, 8.25, color=WAY, fill=WAY, k=0.92, width=0.7)
    for x, name, unit, color in (
        (COLUMNS[0], "$T$", "in K", "ink"),
        (COLUMNS[1], "heat", "in calories", "ink"),
        (7.7, "heat", "in joules", WAY),
        (COLUMNS[2], "$x$", "", "ink"),
    ):
        words(c, x, 7.95, name, color=color)
        words(c, x, 7.5, unit, size=SMALL, color=color)
    c.segment((1.0, 7.2), (6.0, 7.2), width=0.8)
    c.segment((9.3, 7.2), (12.4, 7.2), width=0.8)
    assert WEBER[0][:2] == (222.4, 0.762) and WEBER[9][2] == "9.6638" and f"{CAL * WEBER[0][1]:.2f} {CAL * WEBER[-1][1]:.2f}" == "3.19 23.04"
    for i, (t, q, x) in enumerate(WEBER):
        y = 6.8 - 0.54 * i
        for at, s in zip(COLUMNS, (f"{t:.1f}", f"{q:.3f}", x)):
            words(c, at + 0.55, y, s, pos="left")
        words(c, 8.25, y, f"{CAL * q:.2f}", pos="left", color=WAY)
