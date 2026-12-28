"""T6, Chapter 13, problems. A plant that was stopped once."""

from _t6 import GREY, TUBE, page, plot, rect, ring, says, tint, words

from chb.figlib import BACK, FULL, figure

H = 2.6


@figure("t6-13-problem-plant-with-a-jump", size=(FULL, H), kind="graph",
        alt="Eight open rings for the conversion of a plant. Days 0, 30, 60 and 90: 0.950, 0.880, 0.777 and 0.654. Between day 90 and day 100 stands a grey band with the word stop. Days 100, 130, 160 and 190: 0.933, 0.852, 0.741 and 0.615.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 11.4, 5.4), (0, 200), (0.5, 1), (0, 30, 60, 90, 130, 160, 190), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0), "day", "conversion", grid=True)
    rect(c, *at(90, 0.5), *at(100, 1.0), colour=None, width=0, fill=tint(GREY, 0.7), layer=BACK)
    words(c, at(95, 0)[0], 5.65, "stop")
    for t, x in ((0, 0.950), (30, 0.880), (60, 0.777), (90, 0.654), (100, 0.933), (130, 0.852), (160, 0.741), (190, 0.615)):
        ring(c, *at(t, x), TUBE, r=0.11)
        words(c, at(t, 0)[0] + 0.16, at(0, x)[1] + 0.27, f"{x:.3f}", pos="right", gap=0)
    says(c, 13.35, 0.2, "invented, the axis begins at 0.5")
