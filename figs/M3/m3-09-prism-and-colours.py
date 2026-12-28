"""M3, Chapter 9, fig:lum-prism. The index of silica against the wavelength, and a prism that turns violet more than red."""

import math

from _m3_09 import BACK, CERAMIC, FILL, GLASS, MAIN, WINDOW, bend, curve, page, plot, rainbow, says, silica, to, visible, words

from chb.figlib import FULL, figure

H = 2.75
COLOURS = "real"
TIMES = 9                                                   # the spread of the indices in the drawing of the prism, against the true one


def turned(n, first):
    """The angle of the ray behind the second face of a prism of 60 degrees, and the angle inside, both from the upright lines."""
    inside = bend(first, 1, n)
    return bend(60 - inside, n, 1), inside


FIRST = 49.6
for wave, want in zip((0, 2), (40.1, 39.0), strict=True):
    low = min(i / 20 + turned(WINDOW[wave], i / 20)[0] - 60 for i in range(700, 1300))
    assert abs(low - want) < 0.05                           # the smallest turn, as in the text


@figure("m3-09-prism-and-colours", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left a graph: the index of fused silica falls from 1.470 at 400 nanometres to 1.455 at 700, fast in the violet and slowly in the red. Right a prism: a white ray comes from "
            "the left, turns at the first face and again at the second, and leaves as a fan of colours, with violet turned most and red least.")
def prism(c):
    page(c, FULL, H)
    at = plot(c, (1.55, 1.55, 6.5, 5.9), (400, 700), (1.452, 1.472), (400, 500, 600, 700), (1.455, 1.460, 1.465, 1.470), "wavelength in nm", "index of fused silica",
              grid=True, ytick=lambda v: f"{v:.3f}", drop=1.12)
    rainbow(c, lambda w: at(w, 1.46)[0], 0.72, 0.96)
    curve(c, at, lambda w: silica(w / 1000), 400, 700, colour=CERAMIC)
    # the prism
    top, left, right = (9.75, 5.75), (7.85, 2.46), (11.65, 2.46)
    assert abs(math.dist(top, left) - math.dist(left, right)) < 0.02
    c.polygon([left, right, top], color="#5B8FA3", width=1.2, fill=GLASS, layer=BACK)
    hit = (left[0] + 0.52 * (top[0] - left[0]), left[1] + 0.52 * (top[1] - left[1]))
    out = -30                                               # the upright line of the first face points away from the prism at 150 degrees
    start = to(hit, out + 180 + FIRST, 1.6)
    c.path([start, hit], color="#9CA3AF", width=3.6, layer=FILL)
    c.path([start, hit], color="#FFFFFF", width=2.4, layer=FILL)
    words(c, start[0] + 0.45, start[1] + 0.95, "white light")
    for w in range(420, 700, 14):
        n = WINDOW[1] + TIMES * (silica(w / 1000) - silica(0.5461)) * (WINDOW[0] - WINDOW[2]) / (silica(0.4358) - silica(0.6563))
        last, inside = turned(n, FIRST)
        d = out + inside                                    # direction inside the glass
        ux, uy = math.cos(math.radians(d)), math.sin(math.radians(d))
        ex, ey = right[0] - top[0], right[1] - top[1]
        t = ((top[0] - hit[0]) * ey - (top[1] - hit[1]) * ex) / (ux * ey - uy * ex)
        q = (hit[0] + t * ux, hit[1] + t * uy)
        far = to(q, 30 - last, 2.15)
        ink = visible(w)
        c.path([hit, q], color=ink, width=1.0, layer=MAIN)
        c.path([q, far], color=ink, width=1.7, layer=MAIN)
        if w == 420:
            words(c, far[0] - 0.1, far[1] - 0.25, "violet", pos="left", gap=0)
        ends = far
    words(c, ends[0] + 0.05, ends[1] + 0.3, "red", pos="left", gap=0)
    words(c, 9.9, 1.55, ["a prism of window glass;", "the fan is drawn too wide"], colour="mutedtext")
    says(c, 13.35, 0.25, r"computed with the six constants", pos="left")
