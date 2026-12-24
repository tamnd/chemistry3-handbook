"""O2, Chapter 5, fig:acy-sulfur. An ester and a thioester, drawn alike, with the pair of the neighbour."""

import numpy as np
from _o2_05 import OUT, acyl, lines, page, panel, words

from chb.figlib import FILL, FULL, figure, tint

H = 2.45


def lobes(c, p, long, wide, colour, turn=0.0):
    """A p orbital at p: two lobes, up and down, long and wide in cm."""
    t = np.linspace(0, 2 * np.pi, 60)
    for s in (1, -1):
        r = long * np.abs(np.sin(t / 2))
        x, y = wide * np.sin(t) * np.sin(t / 2), s * r * np.sin(t / 2)
        a, b = np.cos(turn), np.sin(turn)
        c.polygon(np.stack([p[0] + a * x - b * y, p[1] + b * x + a * y], axis=1), fill=tint(colour, 0.7), color=colour, width=0.7, layer=FILL)


@figure("o2-05-sulfur-is-not-oxygen", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Two fields. Left an ester: the orbitals of the carbon atom and of the oxygen atom beside it are alike in size, stand close and touch well; the number of the "
            "leaving group is 15.9. Right a thioester: the orbital of the sulfur atom is larger and stands further away, so it touches badly; the number is 10.61.")
def sulfur(c):
    page(c, FULL, H)
    for x0, kind, d, size, wide, name, num, by, said in ((0.05, "ester", 0.8, 0.72, 0.36, "ester", "15.9", "ethanol", ("the pair overlaps", "with the C=O")),
                                                         (6.8, "thioester", 1.18, 1.0, 0.52, "thioester", "10.61", "ethanethiol", ("larger, further out,", "overlaps badly"))):
        panel(c, x0, 0.75, x0 + 6.6, 5.6)
        words(c, x0 + 3.3, 5.9, name)
        acyl(c, kind, x0 + 0.3, 3.9, OUT, pairs=(4,), bond=0.8)
        p, q = (x0 + 4.4, 3.75), (x0 + 4.4 + d, 3.75)
        c.segment(p, q, color="ink", width=1.0)
        lobes(c, p, 0.72, 0.36, "#0F6868")
        lobes(c, q, size, wide, OUT)
        words(c, p[0] - 0.42, 3.75, "C")
        words(c, q[0] + 0.55, 3.75, "O" if kind == "ester" else "S", OUT)
        lines(c, x0 + 4.75, 1.75, said)
        words(c, x0 + 0.35, 1.95, by + ":", pos="right")
        words(c, x0 + 0.35, 1.5, r"p$K_\mathrm{a}$ = " + num, OUT, "right")
    words(c, 6.73, 0.35, "The orbitals are drawn for the eye.", "muted")
