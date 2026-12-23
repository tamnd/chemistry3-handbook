"""E1, Chapter 13, fig:cla-twenty-people-again. Twenty tests of a cream that does nothing, and the share of all answers so far."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, WARN, note
from _e1_13b import ASKED, TESTS

from chb.figlib import BACK, FILL, FULL, figure, tint


@figure("e1-13-twenty-people-again", size=(FULL, 2.7), kind="graph",
        alt="Twenty dots from left to right, one for each test with twenty people, between 25 and 75 percent. Three dots reach 65 percent: test 2, test 7 and "
            "test 14. A line shows the share of all answers so far. It swings at the start and ends near 51 percent.")
def tests(c):
    page(c, FULL, 2.7)
    x0, y0, up, step = 1.35, 1.2, 0.066, 0.575
    for p in range(20, 81, 10):
        y = y0 + up * (p - 20)
        c.segment((x0, y), (x0 + step * 20.5, y), color=tint(GREY, 0.65) if p > 20 else "ink", width=0.6 if p > 20 else 1.0, layer=BACK)
        note(c, x0 - 0.12, y, rf"{p}\,\%", "left")
    y = y0 + up * 45
    c.segment((x0, y), (x0 + step * 20.5, y), color=WARN, width=1.0, dash="dashed")
    seen, line = 0, []
    for k, yes in enumerate(TESTS, 1):
        seen += yes
        x = x0 + step * k
        line.append((x, y0 + up * (100 * seen / (ASKED * k) - 20)))
        good = yes >= 13
        c.circle((x, y0 + up * (100 * yes / ASKED - 20)), 0.15 if good else 0.12, color=WARN if good else BACK_SIDE, width=0.9,
                 fill=tint(WARN if good else BACK_SIDE, 0.3))
        if k % 2 == 0:
            note(c, x, y0 - 0.3, str(k), "center")
    c.path(line, color=FRONT, width=1.6)
    note(c, x0 + step * 10.2, y0 - 0.75, "test, with twenty new people each", "center", "mutedtext")
    left = x0 + step * 8.0
    c.polygon([(left - 0.05, y + 0.1), (left + 2.75, y + 0.1), (left + 2.75, y + 0.5), (left - 0.05, y + 0.5)], fill="white", color=None, layer=FILL)
    note(c, left, y + 0.3, "13 of 20 or more", colour=WARN)
    note(c, x0 + step * 20.4, y0 + up * 5, "line: all answers so far", "left", FRONT)
