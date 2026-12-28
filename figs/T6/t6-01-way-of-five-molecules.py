"""T6, Chapter 1, section 1. Five ways through each vessel."""

from _t6 import GREY, TANK, TUBE, mol, page, panel, rect, says, tint, words
from _t6_01 import FULL, figure

H = 3.0


@figure("t6-01-way-of-five-molecules", size=(FULL, H), kind="particles",
        alt="Five molecules in three vessels, with a bar for the time that each one stays. In the batch all five bars have one length. In the tube too. In the stirred tank the five bars are different: one is tiny, one is three times as long as the bars of the tube.")
def way(c):
    page(c, FULL, H)
    unit = 1.0
    sets = (("Batch", GREY, (1, 1, 1, 1, 1), "all wait for the same time"), ("Stirred tank", TANK, (0.1, 0.35, 0.7, 1.2, 2.65), "each has its own time"), ("Tube", TUBE, (1, 1, 1, 1, 1), "all take the same time"))
    assert abs(sum(sets[1][2]) / 5 - 1) < 1e-9
    for k, (name, colour, times, note) in enumerate(sets):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.55, x0 + 4.35, 7.5, name, colour)
        for i, t in enumerate(times):
            y = 6.35 - 0.95 * i
            mol(c, x0 + 0.45, y, "A", r=0.15)
            rect(c, x0 + 0.85, y - 0.2, x0 + 0.85 + unit * t, y + 0.2, colour=colour, width=1.0, fill=tint(colour, 0.55))
        c.segment((x0 + 0.85 + unit, 2.05), (x0 + 0.85 + unit, 6.75), color="mutedtext", width=0.8, dash="dotted")
        words(c, x0 + 0.85 + unit, 1.75, "mean", colour="mutedtext")
        words(c, x0 + 2.17, 1.0, note)
    says(c, 13.3, 0.25, "invented times, one mean")
