"""O2, Chapter 8, fig:mic-two-hills. One enone between two valleys. The heights are drawn and not measured."""

from _o2_08 import FAR, FULL, NEAR, figure, go, page, say, smooth

H = 2.5


@figure("o2-08-two-hills-again", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="An energy profile with the enone and its partner in the middle, drawn and not measured. To the left a low hill leads to a valley of middle depth, the near product. To the right a higher hill leads to the deepest valley, the far product. An arrow from the near valley back over the low hill says the way back.")
def hills(c):
    page(c, FULL, H)
    top, foot = 6.0, 0.75
    c.path([(0.6, foot), (0.6, top)], color="ink", width=0.7, arrow="->")
    say(c, 0.75, top - 0.05, "energy", "mutedtext", "right")
    say(c, 13.35, top - 0.05, "drawn, not measured", "mutedtext", "left")
    e, n, f = 3.6, 2.45, 1.25
    left = smooth([(6.9, e), (4.9, 4.65), (2.9, n)])
    right = smooth([(6.9, e), (9.0, 5.35), (11.1, f)])
    c.path([(2.1, n), *reversed(left)], color=NEAR, width=2.0)
    c.path([*right, (11.9, f)], color=FAR, width=2.0, dash="dashed")
    c.circle((6.9, e), 0.09, fill="ink", color=None)
    say(c, 6.9, e - 0.35, "enone and partner")
    say(c, 2.6, n - 0.35, "near product", NEAR)
    say(c, 11.4, f - 0.35, "far product", FAR)
    say(c, 4.9, 4.95, "the lower hill: first", NEAR)
    say(c, 9.0, 5.65, "the higher hill", FAR)
    c.segment((3.1, f), (10.6, f), color="muted", width=0.6, dash="dashed")
    go(c, (6.9, n - 0.0), (6.9, f + 0.03), "muted", 0.9)
    say(c, 7.05, (n + f) / 2 - 0.05, "this valley is lower: last", "mutedtext", "right")
    go(c, (3.35, 3.35), (4.15, 4.15), "#BE123C", 1.6)
    say(c, 3.55, 3.95, "the way back", "#BE123C", "left")
