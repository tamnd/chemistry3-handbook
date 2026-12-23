"""A1, Chapter 11, fig:cal-dilution. Portions from one stock, and a staircase, with one bad step in each."""

from _a1_11 import STRUT, WRONG, cell, page, yellow

from chb.figlib import FULL, figure

COLOURS = "real"


def glass(c, x, y, v, bad=False):
    cell(c, x, y, 0.75, 1.05, yellow(v), 0.75)
    if bad:
        c.rounded_rect(x - 0.12, y - 0.12, x + 0.87, y + 1.17, 0.1, color=WRONG, width=1.6)


@figure("a1-11-one-big-dilution-or-many", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left: a stock bottle with five arrows to five glasses from deep to pale yellow. One arrow is red, and only its glass has a red frame. Right: a stair. The stock fills the first glass, "
            "the first glass the second, and so on. The second arrow is red, and the second glass and the three below it have red frames.")
def ways(c):
    page(c, FULL, 2.55)
    c.text((3.2, 6.15), STRUT + "one portion for each glass")
    c.text((10.1, 6.15), STRUT + "a staircase")
    cell(c, 2.55, 4.2, 1.3, 1.45, yellow(40), 0.85)
    c.text((4.05, 5.0), STRUT + "stock", pos="right", color="mutedtext")
    for k, v in enumerate((10, 8, 6, 4, 2)):
        x = 0.3 + 1.25 * k
        c.arrow((3.2 + 0.2 * (k - 2), 4.1), (x + 0.375, 2.2), color=WRONG if k == 1 else "ink", width=2.0 if k == 1 else 1.0)
        glass(c, x, 1.0, v, k == 1)
    c.text((3.2, 0.4), STRUT + "one glass is wrong", color=WRONG)
    cell(c, 7.15, 4.65, 0.95, 1.05, yellow(40), 0.85)
    c.text((7.6, 4.35), STRUT + "stock", color="mutedtext")
    v = 16
    for k in range(5):
        x, y = 8.35 + 1.03 * k, 4.0 - 0.75 * k
        c.path([(x - 0.12 - (0.18 if k else 0.1), y + 1.55), (x + 0.38, y + 1.55), (x + 0.38, y + 1.12)], color=WRONG if k == 1 else "ink", width=2.0 if k == 1 else 1.0, arrow="->")
        glass(c, x, y, v, k >= 1)
        v /= 2
    c.text((9.0, 0.4), STRUT + "four glasses are wrong", color=WRONG)
