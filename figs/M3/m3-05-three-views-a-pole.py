"""M3, Chapter 5, fig:idx-three-views. A bent pole as the eye sees it, as rows of atoms that are squeezed and stretched, and as two equations."""

from _propmap import (
    FULL,
    LOAD,
    MARK,
    METAL,
    WRONG,
    figure,
    math,
    page,
    pole,
    say,
    tint,
)


@figure("m3-05-three-views-a-pole", size=(FULL, 2.6), kind="three-views",
        alt="Three columns. What you see: a pole on two supports, bent by a load. What the particles do: five bent rows of atoms, close together in the row on top, far apart in the row at the bottom, "
            "and at their usual distance in the middle row. What you write: the stiffness S is 48 E I over L cubed, and the mass is density times pi r squared times L.")
def views(c):
    page(c, FULL, 2.6)
    s = 2.54 * FULL / 3
    for k, head in enumerate(("What you see", "What the particles do", "What you write")):
        say(c, s * (k + 0.5), 6.15, rf"\textbf{{{head}}}")
        if k:
            c.segment((s * k, 0.3), (s * k, 5.85), color="light", width=0.8)
    pole(c, 0.4, 4.1, 3.6, sag=0.5, thick=0.2, word="load")
    say(c, 2.25, 1.0, "It bends, and you", "do not see how much", "it weighs.")
    x0, y0 = 1.5 * s, 9.2
    for j in range(5):
        radius = 5.2 + 0.42 * j
        ink = LOAD if j < 2 else METAL if j == 2 else WRONG
        for i in range(-4, 5):
            a = math.radians(3.3 * i)
            p = (x0 + radius * math.sin(a), y0 - radius * math.cos(a))
            c.circle(p, 0.15, color=ink, width=0.8, fill=tint(ink, 0.55), layer=MARK)
    say(c, x0, 4.65, "squeezed", color=LOAD)
    say(c, x0, 1.72, "stretched", color=WRONG)
    say(c, x0, 0.85, "The middle row", "keeps its length.")
    for y, t in ((4.7, r"$S = \dfrac{48\,E\,I}{L^3}$"), (3.2, r"$I = \dfrac{\pi r^4}{4}$"), (1.95, r"$m = \rho\,\pi r^2 L$")):
        c.text((2.5 * s, y), t)
    say(c, 2.5 * s, 0.85, "for this job and", "any material")
