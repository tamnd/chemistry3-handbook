"""A3, Chapter 9, fig:clm-check-wide. Three bad days and a good one."""

from _a3_09 import FIRST, GREY, SECOND, hills, model, page, plot, words
from chb.figlib import FULL, figure

H = 3.6


@figure("a3-09-check-why-wide", size=(FULL, H), kind="graph",
        alt="Four traces from 0 to 16 minutes. A good day has a hump at 2 and peaks at 4 and 6 minutes. In A the hump comes at 5 and the peaks at 10 "
            "and 15 minutes, and they are wide, the late one most. In B all comes before 4 minutes, and the peaks are wide and lean to the late "
            "side. In C the times are those of the good day, and each peak has a small front runner before it.")
def draw(c):
    page(c, FULL, H)
    rows = (("a good day", [(2, 0.07, 0.25, 0, GREY), (4, 0.1, 1, 0, SECOND), (6, 0.15, 0.7, 0, FIRST)]),
            ("A", [(5, 0.2, 0.25, 0, GREY), (10, 0.42, 0.75, 0, SECOND), (15, 0.75, 0.42, 0, FIRST)]),
            ("B", [(1, 0.05, 0.25, 0, GREY), (2, 0.16, 1, 0.22, SECOND), (3.1, 0.22, 0.7, 0.32, FIRST)]),
            ("C", [(1.6, 0.06, 0.1, 0, GREY), (2, 0.07, 0.25, 0, GREY), (3.2, 0.1, 0.3, 0, SECOND), (4, 0.1, 1, 0, SECOND),
                   (4.8, 0.14, 0.2, 0, FIRST), (6, 0.15, 0.7, 0, FIRST)]))
    for k, (name, peaks) in enumerate(rows):
        y = 6.95 - 1.88 * k
        f = plot(c, (2.7, y, 12.9, y + 1.5), (0, 16.8), (0, 1.15), range(0, 17, 2) if k == 3 else (), x="minutes" if k == 3 else "")
        hills(c, f, (0, 16.8), peaks, width=1.2)
        words(c, 0.2, y + 0.65, name, "mutedtext" if k == 0 else "ink", "right")
    model(c, 12.9, 8.75)
