"""S13, Chapter 5, fig:fla-drops-on-the-ladder. The fifteen drops between six steps of hydrogen, sorted by the step where they end.
The still picture of interactive/drops-on-the-ladder. The steps are drawn with equal gaps, so the heights are not to scale."""

from _s13 import page
from _s13_05 import HYDROGEN, SEEN, packet, step
from _s13_lines import colour

from chb.figlib import FULL, figure

COLOURS = "real"
GROUPS = ((1, 1.75, "ultraviolet"), (2, 5.05, "4 drops you can see"), (3, 7.9, "infrared"), (4, 10.0, ""), (5, 11.5, ""))


@figure("s13-05-drops-on-the-ladder", size=(FULL, 2.85), kind="energy-profile",
        alt="Six steps of hydrogen, drawn with equal gaps. Fifteen arrows go down, sorted by the step where they end: five end on step 1 and are ultraviolet, four end on step 2 and have the colours red, blue green, blue and violet, "
            "three end on step 3, two on step 4 and one on step 5, and these six are infrared.")
def drops(c):
    page(c, FULL, 2.85)
    y = lambda n: 1.35 + 0.98 * (n - 1)
    for n in range(1, 7):
        step(c, 1.35, 12.6, y(n), f"step {n}", side="left", color="muted", width=0.9)
    for low, x0, _ in GROUPS:
        for j, n in enumerate(range(low + 1, 7)):
            nm = packet(HYDROGEN[n - 1] - HYDROGEN[low - 1])
            x = x0 + 0.58 * j
            c.arrow((x, y(n)), (x, y(low) + 0.04), color=colour(SEEN[n]) if low == 2 else "muted", width=2.4 if low == 2 else 1.2)
            assert (low == 2) == (390 < nm < 720)
    for x, words in ((2.9, "ultraviolet"), (5.95, "light that you see"), (9.9, "infrared")):
        c.text((x, 0.7), words, gap=0, size="small")
