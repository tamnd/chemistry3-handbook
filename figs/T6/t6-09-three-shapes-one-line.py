"""T6, Chapter 9, section 4. Slab, rod and sphere: three curves against the radius, nearly one against the volume over the surface."""

# names
from _t6 import RIGHT, TANK, TUBE, page, says, words
from _t6_09 import ball, loglog, rod, same, slab, trace

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-09-three-shapes-one-line", size=(FULL, H), kind="graph",
        alt="Two graphs with powers of ten on both axes. On the left the working share of a slab, a rod and a sphere against the half thickness or the radius, in reaches: three separate curves, the slab lowest and the sphere highest. On the right the same against the volume divided by the outer surface: the three curves lie nearly on one line.")
def way(c):
    page(c, FULL, H)
    shapes = ((slab, 1, TANK, "slab"), (rod, 2, RIGHT, "rod"), (ball, 3, TUBE, "sphere"))
    for k, (x0, title) in enumerate(((1.2, "against half the thickness, or the radius"), (8.0, "against volume over surface"))):
        at = loglog(c, (x0, 1.6, x0 + 5.0, 5.7), (-1, 1.5), (-1.5, 0.12), "in reaches" if k == 0 else r"$L$ in reaches: $\varphi$", "")
        words(c, x0 + 2.4, 6.75, title)
        words(c, x0 + 0.1, 6.25, r"$\eta_\mathrm{eff}$", colour="mutedtext")
        for f, n, colour, name in shapes:
            m = n if k == 0 else 1
            trace(c, at, lambda u, f=f, m=m: f(u / m), 0.1, 31.6, colour=colour, width=1.7)
    for (f, n, colour, name), y in zip(shapes, (3.35, 2.85, 2.35)):
        c.segment((1.45, y), (1.95, y), color=colour, width=2.0)
        words(c, 2.05, y, name, pos="right", gap=0)
    gap = max(slab(p / 100) / ball(p / 100) for p in range(10, 1000))
    same(gap, 1.164, 3)
    says(c, 13.35, 0.4, "model")
