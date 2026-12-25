"""M1, Chapter 6, fig:gel-epoxide-opens. An amine group opens two rings."""

from _m1_06 import ONE, TWO, WRONG, arm, page, words

from chb.figlib import FULL, figure

def ring(c, x, y):
    """The small ring with its rest."""
    a, b, o = (x - 0.3, y), (x + 0.3, y), (x, y + 0.5)
    c.path([a, b], color="ink", width=1.2)
    c.segment(a, (x - 0.12, y + 0.32), color="ink", width=1.2)
    c.segment(b, (x + 0.12, y + 0.32), color="ink", width=1.2)
    c.label(o, r"\mathrm{O}", pos="center", color="#C80000")
    c.segment(b, (x + 0.72, y - 0.22), color="ink", width=1.2)
    c.label((x + 1.0, y - 0.28), r"\mathrm{R'}", pos="center", color=TWO)


def branch(c, p, up):
    """The opened ring: N, CH2, CH with OH, and the rest, in a zigzag that goes to the right."""
    pts = [p, (p[0] + 0.62, p[1] + 0.32 * up), (p[0] + 1.24, p[1]), (p[0] + 1.72, p[1] + 0.25 * up)]
    c.segment((p[0] + 0.2, p[1] + 0.1 * up), pts[1], color=WRONG, width=2.0)
    c.path(pts[1:], color="ink", width=1.2)
    c.segment(pts[2], (pts[2][0], pts[2][1] - 0.42 * up), color="ink", width=1.2)
    c.label((pts[2][0] + 0.12, pts[2][1] - 0.66 * up), r"\mathrm{OH}", pos="center", color="#C80000")
    c.label((p[0] + 2.0, p[1] + 0.36 * up), r"\mathrm{R'}", pos="center", color=TWO)


@figure("m1-06-epoxide-opens", size=(FULL, 2.1), kind="structure",
        alt="Three states in a row with arrows. First R with an NH2 group. Then R, NH and one chain CH2, CH with an OH group, and R prime. Then R and a nitrogen atom with two such chains. Over each arrow stands a ring with an oxygen atom and R prime.")
def epoxide_opens(c):
    page(c, FULL, 2.1)
    y = 2.7
    c.label((0.45, y), r"\mathrm{R}", pos="center", color=ONE)
    c.segment((0.65, y), (1.05, y), color="ink", width=1.2)
    c.label((1.4, y), r"\mathrm{NH_2}", pos="center")
    c.arrow((2.1, y), (4.0, y), color="ink", width=1.3)
    ring(c, 2.85, y + 0.55)
    c.label((4.5, y), r"\mathrm{R}", pos="center", color=ONE)
    c.segment((4.7, y), (5.1, y), color="ink", width=1.2)
    c.label((5.3, y), r"\mathrm{N}", pos="center")
    c.label((5.3, y - 0.42), r"\mathrm{H}", pos="center")
    branch(c, (5.3, y), 1)
    c.arrow((7.9, y), (9.8, y), color="ink", width=1.3)
    ring(c, 8.65, y + 0.55)
    c.label((10.3, y), r"\mathrm{R}", pos="center", color=ONE)
    c.segment((10.5, y), (10.9, y), color="ink", width=1.2)
    c.label((11.1, y), r"\mathrm{N}", pos="center")
    for up in (1, -1):
        c.segment((11.2, y + 0.18 * up), (11.42, y + 0.92 * up), color=WRONG, width=2.0)
        m = (11.42, y + 0.92 * up)
        q = (12.0, y + 1.18 * up)
        c.path([m, q, (12.45, y + 0.9 * up)], color="ink", width=1.2)
        c.segment(q, (12.0, y + 1.6 * up), color="ink", width=1.2)
        c.label((12.12, y + 1.84 * up), r"\mathrm{OH}", pos="center", color="#C80000")
        c.label((12.72, y + 0.74 * up), r"\mathrm{R'}", pos="center", color=TWO)
    words(c, 1.0, 0.4, "2 arms free")
    words(c, 5.9, 0.4, "1 arm free")
    words(c, 11.4, 0.4, "0 arms free")
