"""E1, Chapter 8, fig:lau-events. An invented programme at 40 °C, minute by minute, with the time in which each helper works."""

from _e1 import page, tint
from _e1_08 import JOBS, STRUT, job

from chb.figlib import FULL, figure

BARS = (("softeners take calcium", 2, 2, 12), ("surfactants loosen fat", 1, 3, 60), ("enzymes cut", 3, 5, 45), ("the bleach takes colour", 4, 8, 35),
        ("brightener goes to the fibre", 5, 12, 60))
assert all(a < b <= 60 for _, _, a, b in BARS)


@figure("e1-08-order-of-events", size=(FULL, 2.5), kind="story",
        alt="Bars on a line of 90 minutes. Water runs in and warms to 40 °C in the first 15 minutes. Softeners work from minute 2 to 12, surfactants from 3 to 60, enzymes "
            "from 5 to 45, the bleach from 8 to 35, the brightener from 12 to 60. From 60 to 80 clean water rinses, and then the drum spins.")
def events(c):
    page(c, FULL, 2.5)
    x0, k = 4.75, 0.093
    for t in range(0, 91, 15):
        c.segment((x0 + k * t, 0.75), (x0 + k * t, 6.05), color="light", width=0.5)
        c.text((x0 + k * t, 0.48), str(t), size="footnotesize")
    c.text((x0 - 0.3, 0.48), STRUT + "minutes", pos="left", gap=0, color="mutedtext")
    for a, b, words in ((0, 15, "warms up"), (15, 60, "wash at 40 °C"), (60, 80, "rinse"), (80, 90, "spin")):
        c.path([(x0 + k * a, 5.4), (x0 + k * b, 5.4), (x0 + k * b, 6.0), (x0 + k * a, 6.0)], closed=True, color="muted", width=0.8, fill=tint("#6B7280", 0.88 if a else 0.75))
        c.text((x0 + k * (a + b) / 2, 5.7), STRUT + words, size="footnotesize")
    c.text((x0 - 0.3, 5.7), STRUT + "the machine", pos="left", gap=0)
    for j, (words, n, a, b) in enumerate(BARS):
        y = 4.75 - 0.85 * j
        job(c, (0.3, y), n)
        c.text((0.62, y), STRUT + words, pos="right", gap=0)
        c.path([(x0 + k * a, y - 0.27), (x0 + k * b, y - 0.27), (x0 + k * b, y + 0.27), (x0 + k * a, y + 0.27)], closed=True, color=JOBS[n][1], width=1.0, fill=tint(JOBS[n][1], 0.6))
