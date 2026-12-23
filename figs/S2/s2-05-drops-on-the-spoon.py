"""S2, Chapter 5, fig:stm-drops-on-the-spoon. The white patch on the spoon, and a part of it in a lens: small drops side by side."""

from _s2 import TABLE, Art, box, lens, oval, page, spoon
from _s2_05 import drops, patch

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-drops-on-the-spoon", size=(FULL, 2.6), kind="drawing",
        alt="On the left a metal spoon with a white patch lies on a table. On the right a large lens shows a part of the patch: many small clear drops of different sizes on the "
            "grey metal, close to each other.")
def drops_on_the_spoon(c):
    page(c, FULL, 2.6)
    Art(c).shape(box(0.05, 0.05, 13.41, 6.55, 0.3), TABLE, "#C9B99C", 1.0)
    m = Art(c, (0.7, 1.35), 1.3, turn=-66)
    spoon(m, "metal")
    patch(m)
    p, a = m.T([(0.1, 3.2)])[0], Art(c, (8.7, 3.65))
    for q in ((-2.0, 1.15), (-2.1, -0.95)):
        Art(c).stroke([p, a.T([q])[0]], "#5B4632", 1.5, soft=False)
    a.shape(oval((0, 0), 2.3, 2.3, n=80), "#AEB8C3", None)
    drops(a, 2.3, seed=9, size=(0.12, 0.3), n=95, fill="#DDF0F9")
    lens(c, (8.7, 3.65), 2.3, handle=-30)
