"""E3, Chapter 4, fig:egg-check-map. The map of fig:egg-slow-egg with three eggs P, Q and R."""

from _e3_04 import FULL, egg_map, figure, math, set_time


@figure("e3-04-check-egg-map", size=(FULL, 2.9), aspect="auto", kind="map",
        alt="The map of time and temperature with the solid line of the yolk and the dashed line of the white, and three dots. P is at "
            "67 degrees Celsius and 60 minutes, between the lines. Q is at 75 degrees and 30 minutes, right of both. R is at 65 "
            "degrees and 10 minutes, left of both.")
def check(c):
    eggs = (("P", 60, 67), ("Q", 30, 75), ("R", 10, 65))
    p = egg_map(c, 2.9, eggs)
    done = {n: (set_time("yolk", u) < 60 * m, set_time("white", u) < 60 * m) for n, m, u in eggs}
    assert done == {"P": (True, False), "Q": (True, True), "R": (False, False)}
    p.show("yolk", (0.05, 71.0), math.log10(set_time("yolk", 72.5) / 60), 72.5, pos="left")
    p.show("white", (2.4, 72.4), math.log10(set_time("white", 71) / 60), 71, pos="right")
