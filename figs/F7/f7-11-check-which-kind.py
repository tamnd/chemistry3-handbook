"""F7, Chapter 11, fig:oct-check-kind. A round cloud, a p cloud and a d cloud in the middle of an octahedron."""

from _f7_11 import balls, d_cloud, edges, p_cloud, page, paint, s_cloud, sticks

from chb.figlib import WIDE, figure


@figure("f7-11-check-which-kind", size=(WIDE, 1.75), kind="orbital",
        alt="Three octahedra of six balls. In the middle of the first one is a round cloud with one sign. In the second one is a cloud with a plus lobe on top and a minus lobe at the bottom, along one axis. In the third one is a clover leaf with four lobes that point between the balls.")
def three(c):
    page(c, WIDE, 1.75)
    for k in range(3):
        v = (6 if k == 2 else 28, 20, 1.45, (1.9 + 3.5 * k, 2.45))
        cloud = [s_cloud(c, v, (0, 0, 0), 0.4, 1, "small", up=0), p_cloud(c, v, (0, 0, 0), (0, 0, 1), 0.75, size="small"), d_cloud(c, v, "yz", 0.82)][k]
        paint(edges(c, v) + sticks(c, v, metal=False) + balls(c, v, r=0.12) + cloud)
        c.text((v[3][0] - 1.5, 3.95), str(k + 1), size="small")
