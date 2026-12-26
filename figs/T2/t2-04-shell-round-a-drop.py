"""T2, Chapter 4, fig:mfx-shell-round-a-drop. The same stream of vapour through two shells round a drop, the second twice as large as the first."""

from _t2 import BACK, FILL, GREY, MOLECULES, flux, page, tint, words
from _t2_04 import drop, math

from chb.figlib import FULL, figure


@figure("t2-04-shell-round-a-drop", size=(FULL, 2.9), kind="drawing",
        alt="A drop with two dashed shells around it. The outer one has twice the radius. Arrows go out in all directions. A window "
            "on the inner shell is one square, the same rays make a window of four squares on the outer shell.")
def views(c):
    page(c, FULL, 2.9)
    m = (3.7, 3.65)
    drop(c, *m, 0.75)
    for r in (1.5, 3.0):
        c.circle(m, r, color=GREY, width=1.0, dash="dashed")
    for k in range(12):
        a = math.pi * (k + 0.5) / 6
        if k in (0, 11):
            continue
        flux(c, (m[0] + 0.85 * math.cos(a), m[1] + 0.85 * math.sin(a)), (m[0] + 3.3 * math.cos(a), m[1] + 3.3 * math.sin(a)), "molecules", width=1.0)
    # the two windows, drawn beside it with the rays that go through both
    eye = (7.6, 3.65)
    near, far = 0.55, 1.1
    rays = [(9.4, near), (11.2, far)]
    for s in (1, -1):
        for q in (1, -1):
            c.segment(eye, (11.2 + 0.35 * q, eye[1] + s * far + 0.18 * q), color=MOLECULES, width=0.8, dash="dashed", layer=BACK)
    drop(c, *eye, 0.3)
    for x, h in rays:
        g = lambda u, v, x=x, h=h: (x + 0.32 * h * u, eye[1] + h * v + 0.16 * h * u)       # noqa: E731
        n = 1 if h == near else 2
        c.polygon([g(-1, -1), g(1, -1), g(1, 1), g(-1, 1)], color=MOLECULES, width=1.3, fill=tint(MOLECULES, 0.8), layer=FILL)
        if n == 2:
            c.segment(g(0, -1), g(0, 1), color=MOLECULES, width=0.9)
            c.segment(g(-1, 0), g(1, 0), color=MOLECULES, width=0.9)
    words(c, 9.4, 1.75, ["distance 1:", "area 1"])
    words(c, 11.8, 1.75, ["distance 2:", "area 4"])
    words(c, 10.3, 0.7, "flux 1 and a quarter")
    words(c, 10.3, 5.7, "the same rays go through both", colour=MOLECULES)
