"""E3, Chapter 11, fig:hur-opening. Three foods on one shelf, over a line of time."""

from _e3_11 import COLD, FULL, HEAT, INK, SUGAR, carton, dashed, figure, jar, lines, math, page, tint, words


@figure("e3-11-opening-three-shelves", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="A shelf with an open carton of milk, a closed carton of milk and a jar of honey. Under the shelf is a line of time from "
            "one day to ten years, with equal steps for equal factors. The open milk stands at some days, the closed milk from the "
            "warm shelf at some months, and the honey at years.")
def opening(c):
    page(c, FULL, 2.85)
    x0, x1 = 0.9, 12.7

    def at(days):
        return x0 + (x1 - x0) * math.log10(days) / math.log10(3650)

    c.segment((0.3, 3.0), (13.2, 3.0), color=INK, width=2.4)
    a, b, d = at(5), at(180), at(1800)
    carton(c, a, 3.05, 1.2, 1.8, COLD)
    carton(c, b, 3.05, 1.2, 1.8, HEAT)
    jar(c, d, 3.05, 1.5, 1.75, 0.8, tint(SUGAR, 0.4))
    lines(c, a, 6.55, ["milk, cold shelf,", "opened"])
    lines(c, b, 6.55, ["milk, warm shelf,", "closed"])
    lines(c, d, 6.55, ["honey"])
    c.arrow((x0 - 0.3, 1.3), (x1 + 0.5, 1.3), color=INK)
    for days, name in ((1, "a day"), (7, "a week"), (30, "a month"), (365, "a year"), (3650, "ten years")):
        c.segment((at(days), 1.2), (at(days), 1.4), color=INK, width=1.0)
        words(c, at(days), 0.8, name)
    words(c, (x0 + x1) / 2, 0.25, "how long it keeps, a rough idea", color="mutedtext")
    for x in (a, b, d):
        dashed(c, (x, 2.9), (x, 1.5))
        c.circle((x, 1.3), 0.12, fill=INK, color=INK)
