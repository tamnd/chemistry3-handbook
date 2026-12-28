"""T6, Chapter 4, section 6. The two shift beds of a hydrogen plant: hot and fast, then cool and far."""

# names
from _t6 import FILL, GREY, LINE, MADE, MAIN, MARK, REMOVED, TUBE, page, rect, says, tint, words
from _t6_04 import FIRST_X, SECOND_X, cool

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-04-hot-then-cool", size=(FULL, H), kind="drawing",
        alt="Gas goes from the left through a hot bed, a cooler and a cool bed. The temperatures are 300, 415, 200 and 205 degrees. Below, three bars show the carbon monoxide that is left: 100 parts, then 4.3, then 0.2.")
def way(c):
    page(c, FULL, H)
    y = 5.3
    for x, share, t in ((4.0, 0.55, "hot bed: fast"), (10.0, 0.88, "cool bed: far")):
        rect(c, x - 1.0, y - 0.75, x + 1.0, y + 0.75, colour=TUBE, width=2.0, fill=tint(MADE, share), layer=FILL)
        for i in range(8):
            for j in range(6):
                c.circle((x - 0.87 + 0.245 * i + (0.03 if j % 2 else -0.03), y - 0.62 + 0.248 * j), 0.1, fill=tint(MADE, share), color=GREY, width=0.6, layer=MAIN)
        words(c, x, y + 1.15, t)
    c.circle((7.0, y), 0.5, fill="#ffffff", color=REMOVED, width=1.8, layer=MAIN)
    cool(c, (7.0, y), (7.0, y - 1.5), width=2.0, layer=MARK)
    words(c, 7.35, y - 1.15, "heat for steam", pos="right", colour=REMOVED)
    words(c, 7.0, y + 1.15, "cooler", colour=REMOVED)
    for a, b, t, col in ((0.7, 2.9, "300 °C", LINE), (5.1, 6.4, "415 °C", MADE), (7.6, 8.9, "200 °C", LINE), (11.1, 12.9, "205 °C", LINE)):
        c.arrow((a, y), (b, y), color=col, width=2.2)
        words(c, (a + b) / 2, y + 0.4, t, colour=col if col == MADE else "ink")
    for x, v, t in ((1.7, 100, "100"), (5.75, 100 * (1 - FIRST_X), "4.3"), (12.0, 100 * (1 - SECOND_X), "0.2")):
        rect(c, x - 0.35, 1.0, x + 0.35, 1.0 + max(0.02, 2.2 * v / 100), colour=LINE, width=0.8, fill=tint(LINE, 0.3))
        words(c, x, 1.0 + 2.2 * v / 100 + 0.28, t)
    c.segment((0.9, 1.0), (12.9, 1.0), color=LINE, width=1.0)
    words(c, 6.7, 0.55, "carbon monoxide that is left, parts of 100", colour="mutedtext")
    says(c, 13.35, 0.2, "computed")
