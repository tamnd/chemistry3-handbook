"""T6, Chapter 4, opening. A bed of grains that nobody heats, and the temperature of the gas on its way."""

# names
from _t6 import GREY, MADE, MAIN, TUBE, page, plot, rect, says, tint, words
from _t6_04 import RISE, reach, same

from chb.figlib import FULL, figure
# end

H = 3.35
LONG = 1.2


@figure("t6-04-opening-bed-that-heats-itself", size=(FULL, H), kind="drawing",
        alt="A lying tube full of grains, cut open. Gas goes in at the left with 300 degrees and leaves at the right with 415 degrees. No flame and no heating wire touches the tube. The grains are pale at the left and deep red at the right. Below stands the curve of the temperature along the tube: it climbs faster and faster and then goes level at 415.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 2.6, 11.4, 5.7, 7.5
    warmth = lambda s: (300 + RISE * reach(300, LONG * s, 200) - 300) / 115 if s > 0 else 0.0
    for x, y in [(x0 + 0.2 + 0.35 * i + (0.17 if j % 2 else 0), y0 + 0.2 + 0.35 * j) for j in range(5) for i in range(25 if j % 2 == 0 else 24)]:
        s = (x - x0) / (x1 - x0)
        c.circle((x, y), 0.17, fill=tint(MADE, 0.92 - 0.75 * min(1, warmth(round(s, 2)))), color=GREY, width=0.7, layer=MAIN)
    rect(c, x0, y0, x1, y1, colour=TUBE, width=2.4)
    c.arrow((0.9, 6.6), (2.45, 6.6), width=2.0)
    c.arrow((11.55, 6.6), (13.1, 6.6), width=2.0)
    words(c, 1.4, 7.25, "300 °C")
    words(c, 12.45, 7.25, "415 °C", colour=MADE)
    words(c, 7.0, 7.95, "grains; no flame, no wire")
    at = plot(c, (x0, 1.4, x1, 4.4), (0, LONG), (300, 420), (), (300, 350, 400), "", "gas, °C", grid=True)
    pts = [(LONG * i / 40, 300 + RISE * reach(300, LONG * i / 40, 200) if i else 300) for i in range(41)]
    same(pts[-1][1], 415, 0)
    c.path([at(u, v) for u, v in pts], color=MADE, width=2.4)
    words(c, 2.6, 0.85, "way through the bed", pos="right", colour="mutedtext")
    says(c, 13.35, 0.35, "computed with a model; not to scale")
