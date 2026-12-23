"""A2, Chapter 10, fig:crs-slips-through. The pair of spots of the CH3 G at both sides of its own proton signal."""

from _a2_10 import CARBON, FULL, HMBC, PROTON, STRUT, WRONG, Axis, figure, frame, lines, page, trace


@figure("a2-10-one-bond-slips-through", size=(FULL, 2.85), aspect="auto", kind="spectrum",
        alt="A cut from the measured HMBC map of linalool at the level of the carbon line G, 27.9 ppm. Two spots stand at 1.407 and 1.155 ppm. The proton "
            "signal i, drawn on top at 1.28, stands in the middle, and under it the map is empty. A double arrow between the spots is marked 126 Hz.")
def slips(c):
    page(c, FULL, 2.85)
    across, down = Axis([(1.5, 1.06, 1.3, 9.0)]), Axis([(24.5, 31.5, 5.3, 1.35)])
    frame(c, across, down, (1.5, 1.4, 1.3, 1.2, 1.1), (26, 28, 30), "across: proton, down: carbon, shifts in ppm")
    y, x = down.at(27.89), across.at(1.281)
    trace(c, across, 5.37, 1.1, (0.5,))
    c.text((x + 0.5, 6.35), STRUT + "i", color=PROTON)
    c.segment((x, 5.3), (x, 1.35), color=PROTON, width=0.8, dash="dashed")
    lines(c, "1138-hmbc", across, down, (15, 25, 45, 80), HMBC, 0.9)
    c.segment((1.22, y), (0.85, y), color=CARBON, width=1.8)
    c.text((0.55, y), STRUT + "G", color=CARBON)
    p, q = across.at(1.407), across.at(1.155)
    c.path([(p, 2.35), (q, 2.35)], color=WRONG, width=1.3, arrow="<->")
    c.text((x + 1.05, 2.02), STRUT + "126 Hz", color=WRONG)
    for k, words in enumerate(("the bond H-C itself", "one carbon atom,", "one hydrogen atom,", "one bond: 126 Hz")):
        c.text((11.85, 4.4 - 0.6 * k - (0.25 if k else 0)), STRUT + words, color="ink" if not k else "mutedtext")
