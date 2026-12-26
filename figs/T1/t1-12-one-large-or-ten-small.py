"""T1, Chapter 12, Section 3. One plant for 1000 t in a day, or ten for 100 t, by the rule of 0.6, and what the rule does not see."""

from _t1 import page
from _t1_12 import GREY, PLANT, panel, rect, tint, words, works

from chb.figlib import FULL, figure

H = 3.1
SMALL = 500 * 0.1**0.6
assert round(SMALL) == 126 and round(10 * SMALL) == 1256


@figure("t1-12-one-large-or-ten-small", size=(FULL, H), kind="drawing",
        alt="Two panels. On the left is one large plant, with a bar for 500 million dollars; under it stands: cheaper to build, one crew. On the right are ten small plants, with a bar two and a half times as long for 1256 million dollars; under them stands: near the fields, built one after another, nine run while one is repaired.")
def way(c):
    page(c, FULL, H)
    c.view(0, 2.54 * FULL, 0.75, 0.75 + 2.54 * H)
    panel(c, 0.1, 0.85, 5.1, 8.5, "one plant, 1000 t in a day")
    panel(c, 5.35, 0.85, 13.35, 8.5, "ten plants, 100 t in a day each")
    works(c, 0.75, 4.75, 1.25)
    c.segment((0.5, 4.75), (4.75, 4.75), color=GREY, width=1.0)
    for row in range(2):
        y = 4.75 + 1.65 * row
        for k in range(5):
            works(c, 5.75 + 1.5 * k, y, 1.25 * 0.36)
        c.segment((5.6, y), (13.1, y), color=GREY, width=1.0)
    for x, v in ((0.55, 500), (5.8, 10 * SMALL)):
        rect(c, x, 3.2, x + v / 180, 3.75, colour=PLANT, fill=tint(PLANT, 0.62))
        words(c, x + v / 360, 3.47, f"{v:.0f}")
        words(c, x - 0.08, 4.15, "millions of dollars", pos="right", colour="mutedtext")
    words(c, 2.6, 1.9, ["cheaper to build,", "one crew,", "the ammonia travels far"], line=0.46)
    words(c, 9.35, 1.9, ["near the fields,", "built one after another,", "nine run while one is repaired"], line=0.46)
