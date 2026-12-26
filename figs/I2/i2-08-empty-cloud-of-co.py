"""I2, Chapter 8, fig:mlo-empty-co. The empty cloud of carbon monoxide with its two nodes, and how it meets a cloud of the metal."""

from _i2_08 import BETWEEN, KINDS, WRONG, egg, page, scene
from chb.figlib import FULL, figure


@figure("i2-08-empty-cloud-of-co", size=(FULL, 2.45), aspect="auto", kind="orbital",
        alt="Left: carbon monoxide with its empty cloud. It has a plus and a minus lobe at carbon, larger, and the other way round at oxygen, smaller. Two broken lines show the nodes: one along the "
            "bond and one between carbon and oxygen. Right: a metal with a clover leaf; its plus lobe and its minus lobe on the side of carbon meet the plus and "
            "the minus lobe at carbon. An arrow goes from the metal to the carbon monoxide.")
def empty_cloud_of_co(c):
    page(c, FULL, 2.45)

    def co(x, y, sizes):
        a, b = (x, y), (x + 1.55, y)
        c.segment(a, b, color="ink", width=1.4)
        for p, size, turn in ((a, sizes[0], 1), (b, sizes[1], -1)):
            for e in (1, -1):
                egg(c, p, (0.0 - 0.12 * turn * 0, e), size, e * turn > 0, KINDS["acceptor"], fat=0.55)
        for p, w in ((a, "C"), (b, "O")):
            c.circle(p, 0.2, fill="white", color="ink", width=0.9)
            c.label(p, rf"\mathrm{{{w}}}", pos="center", gap=0, size="footnotesize", tick=True)
    co(1.55, 3.4, (1.45, 1.05))
    c.segment((0.3, 3.4), (4.6, 3.4), color=WRONG, width=1.1, dash="dashed")
    c.segment((2.42, 1.75), (2.42, 5.2), color=WRONG, width=1.1, dash="dashed")
    c.text((2.42, 5.55), r"\strut two nodes", gap=0, color=WRONG)
    c.text((2.4, 0.95), r"\strut empty in the free molecule", gap=0)
    scene(c, (7.7, 3.4), 1.6, "xz", None, turn=-90, tilt=0)
    co(10.0, 3.4, (1.45, 1.05))
    c.label((7.7, 5.2), r"\mathrm{d}_{xz}\text{, with electrons}", pos="center", gap=0, color=BETWEEN)
    c.arrow((8.8, 1.35), (10.9, 1.35), color=BETWEEN, width=1.5)
    c.text((9.85, 0.95), r"\strut a part of the electrons goes over", gap=0, color=BETWEEN)
