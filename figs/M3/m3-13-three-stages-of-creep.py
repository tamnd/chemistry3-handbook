"""M3, Chapter 13. Strain against time of an invented bar at three temperatures."""

from _m3 import CERAMIC, CRACK, PULL, cross, curve, page, plot, says, words
from _m3_13 import creep_strain, hours_to_break

from chb.figlib import FULL, figure


@figure("m3-13-three-stages-of-creep", size=(FULL, 3.3), kind="graph",
        alt="Graph of the strain in percent against the time in hours for one bar under one load at three temperatures. Each curve "
            "rises fast at first, then steadily, and at the end steeply until it breaks at a cross. At 820 kelvin the bar breaks "
            "after 275 hours, at 800 kelvin after 1000 hours and at 790 kelvin after 1955 hours. On the last curve three words mark "
            "the stages: slower and slower, steady, faster and faster.")
def views(c):
    page(c, FULL, 3.3)
    assert [round(hours_to_break(T)) for T in (820, 800, 790)] == [275, 1000, 1955]
    at = plot(c, (1.5, 1.6, 12.6, 7.1), (0, 2200), (0, 5), range(0, 2001, 500), range(0, 6), "time in hours", "strain in percent", grid=True)
    for T, col in ((820, CRACK), (800, CERAMIC), (790, PULL)):
        end = hours_to_break(T)
        curve(c, at, lambda h: creep_strain(h, T), 0, end, colour=col, width=2.0, n=400)
        x, y = at(end, creep_strain(end, T))
        cross(c, x, y, colour=col, r=0.13)
        words(c, x + 0.2, y, f"{T} K", pos="right", colour=col)
    for h, v, t in ((330, 0.5, "slower and slower"), (1250, 1.55, "steady"), (1235, 3.5, "faster and faster")):
        words(c, *at(h, v), t, colour=PULL)
    says(c, 13.2, 0.25, "model with invented numbers")
