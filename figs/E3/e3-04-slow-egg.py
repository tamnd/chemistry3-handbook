"""E3, Chapter 4, fig:egg-slow-egg. The time in which 95 percent of the yolk and of the white set, against the temperature."""

from _e3_04 import FULL, egg_map, figure, math, set_time


@figure("e3-04-slow-egg", size=(FULL, 3.3), aspect="auto", kind="map",
        alt="A map with time from 10 seconds to 4 days on a logarithmic axis and temperature from 58 to 82 degrees Celsius. Two lines "
            "fall to the right, a solid one for the yolk and, further right, a dashed one for the white. Left of both nothing has "
            "set. Between them the yolk has set and the white has not. Right of both, both have set.")
def slow(c):
    p = egg_map(c, 3.3)
    assert abs(set_time("yolk", 65) / 60 - 28) < 1 and abs(set_time("white", 65) / 3600 - 7.7) < 0.1
    p.text(0.1, 63.5, "both still liquid")
    p.text(1.85, 66.6, "yolk set,")
    p.text(1.85, 65.0, "white not")
    p.text(2.7, 77, "both set")
    p.show("yolk", (0.05, 71.0), math.log10(set_time("yolk", 72.5) / 60), 72.5, pos="left")
    p.show("white", (2.25, 72.4), math.log10(set_time("white", 71) / 60), 71, pos="right")
