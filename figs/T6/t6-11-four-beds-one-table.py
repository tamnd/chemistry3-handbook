"""T6, Chapter 11, section 6. Four ways to put a catalyst in a vessel, side by side."""

# names
from _t6 import FILL, GREY, LINE, page, rect, says, scatter, tint, words
from _t6_09 import CLAY
from _t6_11 import FIRE, LIQUID, bed, grain, packed

from chb.figlib import FULL, figure
# end

H = 3.35


@figure("t6-11-four-beds-one-table", size=(FULL, H), kind="drawing",
        alt="A table with four small drawings at the top: grains at rest, flying grains, grains under a trickling liquid, and a honeycomb. Rows: width of a grain, one temperature, how long it stays in, and what it costs.")
def way(c):
    page(c, FULL, H)
    xs = (4.0, 6.9, 9.8, 12.2)
    y0, y1 = 5.75, 7.95
    for x in xs[:3]:
        c.path([(x - 0.75, y1), (x - 0.75, y0), (x + 0.75, y0), (x + 0.75, y1)], color=LINE, width=1.6)
    bed(c, xs[0] - 0.72, y0 + 0.03, xs[0] + 0.72, y1 - 0.4, 0.16)
    for x, y in scatter(30, xs[1] - 0.63, y0 + 0.1, xs[1] + 0.63, y1 - 0.1, 0.085, seed=4):
        grain(c, x, y, 0.08)
    for x, y in packed(xs[2] - 0.7, y0 + 0.03, xs[2] + 0.7, y1 - 0.4, 0.2):
        c.circle((x, y), 0.2, fill=tint(LIQUID, 0.5), color=LIQUID, width=0.6, layer=FILL)
        grain(c, x, y, 0.15)
    rect(c, xs[3] - 0.75, y0, xs[3] + 0.75, y1 - 0.4, colour=CLAY, width=1.2, fill=tint(CLAY, 0.45))
    for i in range(5):
        for j in range(6):
            rect(c, xs[3] - 0.67 + 0.28 * i, y0 + 0.08 + 0.29 * j, xs[3] - 0.67 + 0.28 * i + 0.21, y0 + 0.08 + 0.29 * j + 0.22, colour=CLAY, width=0.6, fill="#ffffff")
    rows = (("", ("at rest", "flying", "trickle", "honeycomb")),
            ("size", ("millimetres", ["a tenth of a", "millimetre"], "millimetres", ["a thin coat", "on a wall"])),
            ("temperature", (["a hill", "is possible"], ["the same", "everywhere"], ["the liquid", "carries heat"], ["little goes", "sideways"])),
            ("a grain stays", ("for years", ["and leaves", "at any time"], "for years", "for years")),
            ("price", (["pressure,", "the hill"], ["wear, dust,", "bubbles"], ["dry places,", "slow A"], ["much space", "is empty"])))
    y = 5.4
    for i, (name, cells) in enumerate(rows):
        h = 0.5 if i == 0 else 1.0 if i != 3 else 1.0
        if i:
            c.segment((0.35, y), (13.4, y), color=GREY, width=0.6)
        words(c, 0.4, y - h / 2, name, pos="right", gap=0)
        for x, t in zip(xs, cells):
            words(c, x, y - h / 2, t, colour=FIRE if i == 0 else "ink")
        y -= h
    says(c, 13.35, 0.3, "drawn, not to scale")
