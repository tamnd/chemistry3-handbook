"""O1, Chapter 6, fig:mir-ring-two. The three forms of 1,2-dimethylcyclopropane."""

from _o1_06 import OTHER, grey, mid, named, page, plane, words

from chb.figlib import FULL, figure, molecules


@figure("o1-06-ring-with-two-groups", size=(FULL, 1.7), aspect="auto", kind="structure",
        alt="Three drawings of 1,2-dimethylcyclopropane. In cis both methyl groups stand on wedges of the same kind, and a broken line runs between "
            "them. In the two trans forms, (1R,2R) and (1S,2S), one group stands on a full wedge and the other on a broken one.")
def ring(c):
    page(c, FULL, 1.7)
    d = mid(c, molecules.structure("structures/1-2-dimethylcyclopropane-cis.yaml"), 2.2, 2.75, 1.0)
    a, b, t = d.atom(2), d.atom(4), d.atom(3)            # the two ring atoms with a methyl group and the third corner
    m = (a + b) / 2
    u = (m - t) / ((m - t) @ (m - t)) ** 0.5
    plane(c, *(t - 0.45 * u), *(m + 0.85 * u))
    words(c, 2.2, 1.05, "\\emph{cis}, meso")
    grey(c, 2.2, 0.5, "with a mirror plane")
    for x, path, letters in ((6.85, "structures/1-2-dimethylcyclopropane-1r2r.yaml", "1R,2R"),
                             (11.2, "structures/1-2-dimethylcyclopropane-1s2s.yaml", "1S,2S")):
        mid(c, molecules.structure(path), x, 2.75, 1.0)
        words(c, x, 1.05, "\\emph{trans}, " + named(letters))
    grey(c, 9.0, 0.5, "mirror images of each other")
    c.path([(8.35, 2.75), (9.65, 2.75)], color=OTHER, width=1.6, arrow="->")
    c.path([(9.65, 2.75), (8.35, 2.75)], color=OTHER, width=1.6, arrow="->")
    c.segment((4.5, 0.3), (4.5, 4.0), color="light", width=0.8)
    c.fixed = 0
