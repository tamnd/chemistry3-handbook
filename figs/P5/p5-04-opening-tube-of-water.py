"""P5, Chapter 4, fig:shk-opening. White light behind a long tube of air and behind a long tube of water, from the side and
from the end."""

from _p5 import lamp
from _p5_04 import FULL, GREY, figure, page, say, says, tint

H = 2.35
WATER = "#2B8FC4"


@figure("p5-04-opening-tube-of-water", size=(FULL, H), kind="drawing",
        alt="Two long white tubes, one above the other, each with a white lamp at its left end. In the upper tube is air, and the round window at its right end is white. In the lower tube is water, and its round window is blue.")
def draw(c):
    page(c, FULL, H)
    for y, name, pale, end, words in ((4.25, "air", "white", "white", "white"), (1.6, "water", tint(WATER, 0.72), tint(WATER, 0.25), "blue")):
        lamp(c, 0.6, y, 0.33)
        for d in (-0.22, 0, 0.22):
            c.arrow((1.1, y + d), (1.75, y + d), color=GREY, width=0.9)
        c.rounded_rect(1.95, y - 0.55, 9.6, y + 0.55, 0.08, color=GREY, width=2.2, fill=pale)
        say(c, 5.8, y, name, pos="center", size="normalsize")
        for d in (-0.22, 0, 0.22):
            c.arrow((9.8, y + d), (10.45, y + d), color=GREY if name == "air" else WATER, width=0.9)
        c.circle((11.85, y), 0.8, color=GREY, width=2.2, fill=end)
        say(c, 11.85, y, words, pos="center", size="normalsize", color="ink")
    c.segment((1.95, 3.05), (9.6, 3.05), color=GREY, width=0.8)
    for x in (1.95, 9.6):
        c.segment((x, 2.93), (x, 3.17), color=GREY, width=0.8)
    say(c, 5.8, 2.72, "several metres", pos="center", color="mutedtext")
    say(c, 5.8, 5.4, "from the side", pos="center", color="mutedtext")
    say(c, 11.85, 5.4, "from the end", pos="center", color="mutedtext")
    says(c, 13.3, 0.3, "drawn, not built")
