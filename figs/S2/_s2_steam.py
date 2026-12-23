"""Shared by the figures of S2 that show steam: a kettle, the white cloud of tiny drops, a window that is white inside, a ring.

Steam is clear, so no picture draws it: between the spout and the white cloud there is always a gap with nothing in it. Never use lines
of heat, and never blue dots in the air."""

import math

from _s2 import INK, MATERIALS, Art, box, oval, spline, tube

EDGE, SHADE = "#8D97A3", "#D9DEE4"
SPOUT = (1.88, 1.98)                                        # the mouth of the spout, in units of the kettle
KETTLE = [(-1.25, 0.06), (-1.34, 0.6), (-1.05, 1.35), (-0.5, 1.72), (0.5, 1.72), (1.05, 1.35), (1.34, 0.6), (1.25, 0.06), (0, 0.0)]
SPOUT_LINE = [(0.95, 1.2), (1.4, 1.36), (1.6, 1.74), (1.7, 2.06), (2.06, 1.92), (1.96, 1.5), (1.72, 0.86), (1.1, 0.42)]
PLUME = [(0.0, 0.3, 0.3), (0.4, 0.62, 0.4), (-0.28, 0.82, 0.4), (0.15, 1.22, 0.5), (0.68, 1.3, 0.34), (-0.36, 1.5, 0.32), (0.3, 1.86, 0.36)]
DRIFT = [(0.0, 0.0, 0.3), (0.42, 0.34, 0.42), (0.5, -0.1, 0.32), (0.98, 0.52, 0.52), (1.02, -0.02, 0.38), (1.55, 0.3, 0.5), (1.6, 0.82, 0.38), (2.1, 0.56, 0.4), (2.48, 0.88, 0.24)]
PUFF = [(-0.42, 0.0, 0.34), (0.0, 0.24, 0.44), (0.02, -0.2, 0.36), (0.46, 0.02, 0.36)]


def kettle(a):
    """A kettle of metal on the line y = 0, 3.4 units wide and 3 high. The spout is on the right and ends in SPOUT."""
    wood, wood_line, _ = MATERIALS["wood"]
    arch = [(-0.8, 1.4), (-0.92, 2.3), (-0.5, 2.82), (0, 2.94), (0.5, 2.82), (0.92, 2.3), (0.8, 1.4)]
    a.shape(tube(arch, 0.22), wood, wood_line, 1.3)
    a.shape(spline(SPOUT_LINE), MATERIALS["metal"][0], MATERIALS["metal"][1], 1.4)
    a.made(spline(KETTLE), "metal", step=1.4, width=1.4)
    a.shape(spline([(-0.6, 1.66), (-0.4, 1.95), (0, 2.03), (0.4, 1.95), (0.6, 1.66), (0, 1.6)]), "#D5DCE3", MATERIALS["metal"][1], 1.2)
    a.dot((0, 2.12), 0.14, wood, wood_line, 1.2)


def whitecloud(a, rounds, line=EDGE, fill="#FFFFFF", shade=SHADE):
    """A soft cloud of round pieces (x, y, radius) with one thin edge round all of them. PLUME goes up, DRIFT goes to the right, PUFF is small."""
    for x, y, r in rounds:
        a.shape(oval((x, y), r, r, n=36), fill, line, 2.2)
    for x, y, r in rounds:
        a.shape(oval((x, y), r, r, n=36), fill, None)
    for x, y, r in rounds[::2]:
        t = [math.radians(v) for v in (200, 235, 270, 305)]
        a.stroke([(x + 0.66 * r * math.cos(q), y + 0.66 * r * math.sin(q)) for q in t], shade, 1.8)


def window(a, w=1.6, h=2.2, sky="#A9D4EE", white=True):
    """A window with one pane, 2 w units wide and h high, on its sill at y = 0. With `white` its inside is covered with tiny drops."""
    a.shape(box(-w - 0.18, 0.0, w + 0.18, h + 0.36, 0.05), "#C98B4E", "#7A4B22", 1.4)
    a.shape(box(-w, 0.18, w, h + 0.18, 0.03), sky, "#7A4B22", 1.1)
    if white:
        a.shape(box(-w, 0.18, w, h + 0.18, 0.03), "#F4F7F9", None, opacity=0.93)
    a.shape(box(-w - 0.32, -0.16, w + 0.32, 0.06, 0.05), "#DDAE74", "#7A4B22", 1.3)


def ring(c, p, r, color="#B3261E", width=3.6):
    """A ring round a place on the page, in centimetres."""
    Art(c).stroke(list(oval(p, r, r, n=60)) + [(p[0] + r, p[1])], "#FFFFFF", width + 2.4, soft=False)
    Art(c).stroke(list(oval(p, r, r, n=60)) + [(p[0] + r, p[1])], color, width, soft=False)


def tag(a, p, words, least=0.0):
    """A word on a white label with its middle at p; half of the label is at least `least` wide."""
    w = max(0.155 * len(words) + 0.3, least)
    a.shape(box(p[0] - w, p[1] - 0.34, p[0] + w, p[1] + 0.34, 0.14), "#FFFFFF", "#C9B99C", 1.0)
    a.word(p, words, color=INK)
