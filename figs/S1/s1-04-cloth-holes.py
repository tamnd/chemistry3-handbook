"""S1, Chapter 4, fig:wet-cloth-holes. Threads with holes between them, and plastic with no hole."""

from _s1 import MATERIALS, Art, lens, oval, page, thing, weave

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-cloth-holes", size=(FULL, 2.5), kind="drawing",
        alt="Two round hand lenses. The first one lies on a violet cloth. It shows threads that go over and under each other, with a little hole between them each time. The second one lies on a red plastic sheet. It shows a smooth red face with no hole.")
def cloth_holes(c):
    page(c, FULL, 2.5)
    for x, m in ((3.0, "cloth"), (9.75, "plastic")):
        thing(Art(c, (x - 1.0, 0.75), 2.3), "sheet", m)
        a = Art(c, (x, 3.6))
        if m == "cloth":
            weave(a, 2.05, 0.86, 0.36)
        else:
            a.shape(oval((0, 0), 2.05, 2.05, n=80), MATERIALS[m][0], None)
            a.stroke([(-1.35, 0.35), (-1.05, 0.95), (-0.5, 1.4)], "#FFFFFF", 5.0)
        lens(c, (x, 3.6), 2.05, handle=-42)
