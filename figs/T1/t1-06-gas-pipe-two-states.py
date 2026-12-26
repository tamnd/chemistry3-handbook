"""T1, Chapter 6, Section 1. Twelve molecules in one second, before and behind a heater. The lengths follow the temperatures."""

from _t1 import ENERGY, arrow, page
from _t1_06 import GREY, WARM, WATER, rect, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.9
COLD, HOT = 288.15, 348.15
assert round(500 * HOT / COLD) == 604


@figure("t1-06-gas-pipe-two-states", size=(FULL, H), kind="particles",
        alt="A pipe with a heater in the middle. Before the heater, at 15 degrees Celsius, twelve molecules fill a piece of the pipe that belongs to 500 cubic metres in an hour. Behind the heater, at 75 degrees, the same twelve molecules fill a piece that is longer by a fifth, for 604 cubic metres in an hour.")
def way(c):
    page(c, FULL, H)
    y0, y1 = 2.3, 4.5
    rect(c, 0.3, y0, 13.1, y1, colour=None, fill=tint(GREY, 0.92))
    c.segment((0.3, y0), (13.1, y0), width=1.3)
    c.segment((0.3, y1), (13.1, y1), width=1.3)
    rect(c, 5.95, y0 - 0.25, 7.05, y1 + 0.25, colour=ENERGY, width=1.1, fill=tint(ENERGY, 0.85))
    words(c, 6.5, (y0 + y1) / 2, ["the", "heater"], colour=ENERGY)
    long = 4.3
    for x0, w, colour, seed in ((1.2, long, WATER, 4), (7.55, long * HOT / COLD, WARM, 6)):
        rect(c, x0, y0 + 0.06, x0 + w, y1 - 0.06, colour=colour, width=1.0, dash="dashed", fill=tint(colour, 0.88))
        pt.fill(c, pt.Vessel(box=(x0 + 0.08, y0 + 0.14, x0 + w - 0.08, y1 - 0.14)), {"N2": 12}, r=0.17, seed=seed, gap=0.15)
        c.path([(x0, y0 - 0.55), (x0 + w, y0 - 0.55)], color=colour, width=1.0, arrow="<->")
        words(c, x0 + w / 2, y0 - 0.95, "in one second", colour=colour)
    words(c, 1.2 + long / 2, 5.9, "500 m³ in an hour")
    words(c, 1.2 + long / 2, 5.35, "15 °C")
    m = 7.55 + long * HOT / COLD / 2
    words(c, m, 5.9, "604 m³ in an hour")
    words(c, m, 5.35, "75 °C")
    words(c, 6.5, 6.75, "twelve molecules here, and the same twelve there")
    arrow(c, [(4.6, 0.65), (8.6, 0.65)], width=1.5)
    pt.not_to_scale(c, (11.0, 0.65))
