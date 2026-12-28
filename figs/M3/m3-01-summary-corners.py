"""M3, Chapter 1, Summary. The job asks from above, the history answers from below."""

# names
from _m3 import METAL, arrow, page, says, words
from _m3_01 import corners

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("m3-01-summary-corners", size=(FULL, H), kind="map",
        alt="The four corners. Orange arrows go from process to structure, property and performance. Blue arrows go back the other way, from the job at the top down to the process.")
def draw(c):
    page(c, FULL, H)
    x, y, a, b = 6.7, 3.75, 4.6, 2.3
    corners(c, x, y, a, b, {"process": ("what was done",), "structure": ("what sits where",), "property": ("a number and a state",), "performance": ("the job, in four lines",)}, w=3.9, h=1.1, colour=METAL)
    up, down = "#B45309", "#1D4ED8"
    arrow(c, x - 2.0, y - b + 0.05, x - a - 0.6, y - 0.62, colour=up)
    arrow(c, x - a + 2.0, y + 0.17, x + a - 2.0, y + 0.17, colour=up)
    arrow(c, x + a + 0.6, y + 0.62, x + 2.0, y + b - 0.05, colour=up)
    arrow(c, x - a + 0.7, y - 0.6, x - 1.2, y - b + 0.6, colour=down)
    arrow(c, x + a - 2.0, y - 0.17, x - a + 2.0, y - 0.17, colour=down)
    arrow(c, x + 1.2, y + b - 0.6, x + a - 0.7, y + 0.6, colour=down)
    words(c, 0.3, 0.95, "orange:", pos="right", gap=0, colour=up)
    words(c, 0.3, 0.5, "the history answers", pos="right", gap=0, colour=up)
    words(c, 13.3, 6.45, "blue:", pos="left", gap=0, colour=down)
    words(c, 13.3, 6.0, "the job asks", pos="left", gap=0, colour=down)
    says(c, 13.35, 0.25, "drawn")
