"""P1, Chapter 11, fig:sha-same-trick-misses. One number from group 15 predicts the angle in group 16, right only once."""

from _p1_11e import FORECAST, MEASURED

from chb.figlib import WIDE, figure


@figure("p1-11-same-trick-misses", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="Four rows with two dots each on a scale from 85 to 106 degrees. For water the predicted and the measured dot fall "
            "on each other at 104.4 and 104.5 degrees. For hydrogen sulfide, hydrogen selenide and hydrogen telluride the "
            "predicted dot is about 4 degrees to the left of the measured one, and below 90 degrees.")
def same_trick_misses(c):
    c.path([(84, 0), (107, 0)], color="ink", width=0.8, arrow="->")
    c.label((107, 0), r"\theta\ (^\circ)", pos="right", gap=3)
    for x in range(85, 106, 5):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", tick=True)
    c.segment((90, 0), (90, 4.6), color="muted", width=0.9, dash="dashed")
    c.text((90, 4.6), "right angle", pos="above", color="mutedtext", gap=1)
    for k, name in enumerate(FORECAST):
        y = 4 - k
        c.segment((FORECAST[name], y), (MEASURED[name], y), color="accent", width=1.0)
        c.point((MEASURED[name], y), r=2.8, color="accent")
        c.point((FORECAST[name], y), r=2.8, hollow=True, color="accent")
        c.label((MEASURED[name], y), r"\mathrm{" + name + "}", pos="right", gap=5)
    c.text((FORECAST["H_2S"], 3), "predicted", pos="left", gap=5)
    c.point((97.5, 2), r=2.8, color="accent")
    c.text((97.5, 2), "measured", pos="right", gap=4)
    c.point((97.5, 1.2), r=2.8, hollow=True, color="accent")
    c.text((97.5, 1.2), "predicted from group 15", pos="right", gap=4)
