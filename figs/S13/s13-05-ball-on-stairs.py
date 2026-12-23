"""S13, Chapter 5, fig:fla-ball-on-stairs. A ball on a slope can lie at any height, and a ball on stairs at some heights only."""

from _s13 import page

from chb.figlib import FULL, figure, tint

BALL = "#B45309"


@figure("s13-05-ball-on-stairs", size=(FULL, 2.2), kind="drawing",
        alt="On the left a slope with a peg, and a ball that lies against it halfway up; pale balls show other places. On the right a staircase with three steps of unequal height and a ball on the middle one. "
            "Lines go from the three steps to a scale at the side, which has three marks only.")
def stairs(c):
    page(c, FULL, 2.2)
    g = 0.85
    c.path([(0.4, g), (5.4, g), (5.4, 4.2)], closed=True, color="ink", fill="light", width=1.0)
    for t, pale in ((0.2, 1), (0.36, 1), (0.52, 0), (0.7, 1), (0.88, 1)):
        x, y = 0.4 + 5.0 * t - 0.15, g + 3.35 * t + 0.21
        c.circle((x, y), 0.24, color="muted" if pale else "ink", fill=tint(BALL, 0.88 if pale else 0.35), width=0.6 if pale else 0.9)
    c.text((2.9, 0.4), r"\strut a slope: any height", gap=0)
    tops = (0.45, 2.1, 3.0)
    x0, w = 7.2, 1.35
    pts = [(x0, g)]
    for i, h in enumerate(tops[::1]):
        pts += [(x0 + i * w, g + h), (x0 + (i + 1) * w, g + h)]
    pts.append((x0 + 3 * w, g))
    c.path(pts, closed=True, color="ink", fill="light", width=1.0)
    c.circle((x0 + 1.55 * w, g + tops[1] + 0.24), 0.24, color="ink", fill=tint(BALL, 0.35), width=0.9)
    xs = 12.3
    c.segment((xs, g), (xs, 4.5), color="ink", width=0.9)
    for i, h in enumerate(tops):
        c.segment((x0 + (i + 1) * w, g + h), (xs, g + h), color="muted", width=0.6)
        c.segment((xs - 0.14, g + h), (xs + 0.14, g + h), color="ink", width=1.4)
        c.text((xs + 0.25, g + h), str(i + 1), pos="right", gap=0)
    c.text((9.3, 0.4), r"\strut stairs: three heights", gap=0)
    c.text((xs, 4.85), "height", gap=0, size="small")
