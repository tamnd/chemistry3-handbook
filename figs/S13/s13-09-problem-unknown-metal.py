"""S13, Chapter 9, fig:mos-problem-unknown-metal. The strong lines of three things: a coin, a spoon and a grey piece."""

from _s13 import page
from _s13_09 import STRONG
from _s13_lines import Scale

from chb.figlib import FULL, figure, tint

THINGS = (("the coin", (28, 29)), ("the spoon", (24, 26, 28)), ("the grey piece", (25,)))


@figure("s13-09-problem-unknown-metal", size=(FULL, 2.1), kind="graph",
        alt="Three strips over one scale of wavelengths from 0.14 to 0.25 nanometres. The coin has lines at 0.155 and 0.166. The spoon has lines at 0.166, 0.195 and 0.230. The grey piece has one line at 0.211.")
def things(c):
    page(c, FULL, 2.1)
    x0, x1 = 3.0, 2.54 * FULL - 0.4
    for k, (name, metals) in enumerate(THINGS):
        y = 4.2 - 1.15 * k
        strip = Scale(c, (x0, y, x1, y + 0.62), 0.14, 0.25)
        c.polygon([(x0, y), (x1, y), (x1, y + 0.62), (x0, y + 0.62)], color="muted", width=0.7, fill=tint("#6B7280", 0.93))
        for z in metals:
            strip.line(STRONG[z], "", 2.0, "ink")
        c.text((x0 - 0.2, y + 0.31), name, pos="left")
    low = Scale(c, (x0, 1.55, x1, 1.9), 0.14, 0.25)
    ticks = [0.14 + 0.01 * k for k in range(12)]
    low.axis(ticks, "wavelength", "nm", [f"{v:.2f}" for v in ticks])
