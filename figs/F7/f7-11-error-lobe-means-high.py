"""F7, Chapter 11, fig:oct-error-lobe. Lobes that touch, against squares that add up."""

from _f7_11 import balls, cross, d_cloud, edges, hook, page, paint, sticks

from chb.figlib import FULL, figure


@figure("f7-11-error-lobe-means-high", size=(FULL, 2.5), kind="orbital",
        alt="Two rows of words beside two pictures of orbitals among six balls. For z squared the count of lobes that touch is 2, and for x squared minus y squared it is 4. This row has a cross. The sums of the squares are 1 plus 1 plus 4 times one quarter, which is 3, and 4 times three quarters, which is 3. This row has a hook.")
def slip(c):
    page(c, FULL, 2.5)
    for k, n in enumerate(("z2", "x2")):
        v = (28, 20, 1.25, (5.6 + 5.1 * k, 4.5))
        paint(edges(c, v) + sticks(c, v, metal=False) + balls(c, v, r=0.11) + d_cloud(c, v, n, 0.84))
    cross(c, (0.45, 2.1))
    hook(c, (0.45, 0.85))
    c.text((0.95, 2.1), "lobes that touch", size="small", pos="right", gap=0)
    c.text((0.95, 0.85), "squares, added", size="small", pos="right", gap=0)
    for x, a, b in ((5.6, "2", r"1 + 1 + 4\cdot\tfrac14 = 3"), (10.7, "4", r"4\cdot\tfrac34 = 3")):
        c.label((x, 2.1), a, pos="center")
        c.label((x, 0.85), b, pos="center")
    c.segment((0.2, 1.5), (13.2, 1.5), color="#CBD5E1", width=0.8)
