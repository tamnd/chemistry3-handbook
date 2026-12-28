"""M3, Chapter 5, fig:idx-wall. Two bent tubes: one keeps its round section, the other one folds in on the side that is pressed."""

from _propmap import FULL, LOAD, METAL, RIGHT, WRONG, figure, math, page, say, tint


def bow(x0, x1, y, sag, dent=0.0):
    """A line from x0 to x1 that hangs by sag in the middle, with a dent there."""
    out = []
    for i in range(81):
        t = i / 80
        out.append((x0 + (x1 - x0) * t, y - 4 * sag * t * (1 - t) - dent * math.exp(-(((t - 0.5) / 0.07) ** 2))))
    return out


@figure("m3-05-wall-that-folds", size=(FULL, 2.6), kind="drawing",
        alt="Left, a bent tube with a thicker wall: a smooth curve, and its section in the middle is still a round ring. Right, a wide tube with a thin wall: the upper side has folded in at the middle, and the section there is flat.")
def wall(c):
    page(c, FULL, 2.6)
    for x0, half, dent, sag, name, ink in ((0.6, 0.35, 0.0, 0.55, "the wall is thick enough", RIGHT), (7.4, 0.55, 0.75, 0.55, "the wall is too thin", WRONG)):
        top, low = bow(x0, x0 + 5.4, 4.7 + half, sag, dent), bow(x0, x0 + 5.4, 4.7 - half, sag)
        c.polygon([*top, *low[::-1]], color=METAL, width=1.0, fill=tint(METAL, 0.7))
        mid = x0 + 2.7
        c.path([(mid, 6.1), (mid, 4.75 + half - sag - dent)], color=LOAD, width=2.0, arrow="->")
        say(c, mid, 6.35, name, color=ink)
        c.segment((mid, 3.3), (mid, 2.65), color="mutedtext", width=0.7, dash="dashed")
    c.circle((3.3, 1.85), 0.62, color=METAL, width=4.0, fill="white")
    pts = []
    for i in range(121):
        a = 2 * math.pi * i / 120
        x, y = 1.05 * math.cos(a), 0.5 * math.sin(a)
        if y > 0:
            y *= 1 - 1.15 * math.exp(-((x / 0.5) ** 2))
        pts.append((10.1 + x, 1.8 + y))
    c.polygon(pts, color=METAL, width=1.6, fill="white")
    say(c, 3.3, 0.75, "still far from the middle")
    say(c, 10.1, 0.75, "flat, and the stiffness is gone")
