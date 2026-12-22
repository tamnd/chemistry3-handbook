"""F2, Chapter 14, fig:emg-problem-plan. A room of 8 m x 5 m from above with four marked things: three make trouble, one is right."""

from _f2_14 import CLOTH, GOOD, SPILL, STEEL, WATER, WOOD, above, tint, words

from chb.figlib import figure

SIZE = 4.77


@figure("f2-14-problem-room-plan", size=(SIZE, 2.95), kind="drawing",
        alt="A room from above, 8 metres by 5 metres, with two benches and one person. A: boxes stand in front of the second door, at the upper left. B: a bottle stands at the edge of the middle bench, beside the way. C: a list of names hangs on the right wall, far from both doors. D: a pail with pads stands beside the door at the lower left.")
def room(c):
    s = 1.4
    c.view(-0.35, 11.71, -0.42, 7.04)

    def p(u, v):
        return (s * u, s * v)
    c.polygon([p(-0.13, -0.13), p(8.13, -0.13), p(8.13, 4.83), p(-0.13, 4.83)], fill=tint("ink", 0.55), color=None)
    c.polygon([p(0, 0), p(8, 0), p(8, 4.7), p(0, 4.7)], fill="white", color=None)
    for y, side in ((0, -1), (4.7, 1)):
        c.polygon([p(0.5, y), p(1.4, y), p(1.4, y + 0.13 * side), p(0.5, y + 0.13 * side)], fill="white", color=None)
        c.segment(p(0.5, y + 0.065 * side), p(1.4, y + 0.065 * side), color=GOOD, width=2.6)
    for x0, y0, x1, y1 in ((2.7, 1.9, 7.0, 2.65), (3.0, 4.05, 7.9, 4.68)):
        c.polygon([p(x0, y0), p(x1, y0), p(x1, y1), p(x0, y1)], fill=tint(WOOD, 0.7), color=WOOD, width=0.9)
    for u, v, r, k in ((4.3, 2.35, 0.13, STEEL), (5.2, 2.2, 0.1, WATER), (6.2, 2.4, 0.14, WATER), (3.8, 4.4, 0.12, STEEL), (5.4, 4.4, 0.13, WATER), (6.9, 4.4, 0.1, STEEL)):
        c.circle(p(u, v), s * r, fill=tint(k, 0.65), color=k, width=0.8)
    # A: boxes in front of the second door
    for x0, y0, x1, y1 in ((0.45, 4.12, 0.95, 4.55), (1.0, 4.15, 1.45, 4.58), (0.62, 3.68, 1.15, 4.07)):
        c.polygon([p(x0, y0), p(x1, y0), p(x1, y1), p(x0, y1)], fill=tint(SPILL, 0.55), color=SPILL, width=0.9)
        c.segment(p(x0, (y0 + y1) / 2), p(x1, (y0 + y1) / 2), color=SPILL, width=0.7)
    # B: a bottle at the edge
    c.circle(p(3.35, 1.93), s * 0.16, fill=tint(SPILL, 0.4), color="ink", width=1.0)
    # C: the list on the far wall
    c.polygon([p(7.86, 1.1), p(7.98, 1.1), p(7.98, 1.75), p(7.86, 1.75)], fill=tint(STEEL, 0.4), color="ink", width=0.8)
    # D: the pail beside the door
    c.circle(p(1.8, 0.33), s * 0.2, fill=tint(GOOD, 0.55), color=GOOD, width=1.2)
    c.circle(p(1.8, 0.33), s * 0.12, fill="white", color=GOOD, width=0.7)
    above(c, *p(4.9, 1.35), cloth=CLOTH[0], r=0.27)
    for name, u, v, text, pos in (("A", 1.85, 3.9, "boxes", "right"), ("B", 3.35, 1.42, "bottle", "right"), ("C", 7.35, 1.42, "list of names", "below"), ("D", 2.35, 0.33, "pail with pads", "right")):
        c.circle(p(u, v), 0.27, fill="ink", color=None)
        c.text(p(u, v), r"\textbf{" + name + "}", color="white", gap=0)
        if pos == "right":
            words(c, s * u + 0.4, s * v, text, size="footnotesize", pos="right")
        else:
            words(c, s * u - 0.35, s * v - 0.5, text, size="footnotesize")
    words(c, s * 0.95, s * 0.32, "door", color=GOOD, size="footnotesize")
    words(c, s * 0.95, s * 3.35, "second door", color=GOOD, size="footnotesize")
