"""A1, Chapter 11, fig:cal-runner. The substance and its friend go the same way and lose the same share."""

from _a1_11 import ANALYTE, INDICATOR, STRUT, page

from chb.figlib import FULL, figure

START, FILTER, END = (8, 12), (6, 9), (4, 6)
assert START[0] / START[1] == FILTER[0] / FILTER[1] == END[0] / END[1]
PLACES = ((1.75, START, "at the start"), (6.35, FILTER, "after the filter"), (10.95, END, "after the last cup"))


def crowd(c, x, y, n, ink, square):
    for k in range(n):
        u, v = x + 0.36 * (k % 6) - 0.9, y - 0.36 * (k // 6)
        if square:
            c.polygon([(u - 0.12, v - 0.12), (u + 0.12, v - 0.12), (u + 0.12, v + 0.12), (u - 0.12, v + 0.12)], fill=ink, color=ink, width=0.6)
        else:
            c.circle((u, v), 0.14, n=20, fill=ink, color=ink, width=0.6)


@figure("a1-11-runner-at-your-side", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Three places on a way from left to right. At the start stand 8 blue dots of the substance and 12 purple squares of the friend. After the filter there are 6 and 9, after the last cup 4 and 6. Below each place "
            "stands the ratio, and it is 0.67 each time.")
def runner(c):
    page(c, FULL, 2.05)
    for k, (x, (a, b), words) in enumerate(PLACES):
        c.rounded_rect(x - 1.55, 0.95, x + 1.55, 4.15, 0.15, color="light", width=1.0)
        c.text((x, 4.6), STRUT + words)
        crowd(c, x, 3.75, a, ANALYTE, False)
        crowd(c, x, 2.3, b, INDICATOR, True)
        c.text((x, 0.45), rf"${a}/{b} = {a / b:.2f}$")
        if k:
            c.arrow((x - 2.95, 2.55), (x - 1.65, 2.55), color="muted", width=2.0)
            c.text((x - 2.3, 2.95), STRUT + "a loss", color="mutedtext", size="small")
    c.text((1.75, 2.72), STRUT + "the substance", color=ANALYTE, size="small")
    c.text((1.75, 1.3), STRUT + "the friend", color=INDICATOR, size="small")
