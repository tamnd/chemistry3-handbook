"""S14, Chapter 7, fig:rng-too-poor. Hexane, and six carbon atoms with only six hydrogen atoms."""

from _s14 import SHARED, page
from _s14_06 import letter

from chb.figlib import FULL, figure

B = 0.8


@figure("s14-07-formula-too-poor-in-hydrogen", size=(FULL, 1.45), kind="structure",
        alt="Two rows of six carbon atoms. Left, hexane: a hydrogen atom above and below each carbon atom and one at each end, fourteen in all. Right, "
            "only the six hydrogen atoms above the carbon atoms are there. Eight dashed circles show the places that stay free.")
def poor(c):
    page(c, FULL, 1.45)
    for x0, all_ in ((1.05, True), (8.0, False)):
        free = []
        for k in range(6):
            x = x0 + B * k
            letter(c, (x, 2.15), "C")
            if k:
                c.segment((x - B + 0.22, 2.15), (x - 0.22, 2.15), color=SHARED, width=1.2)
            c.segment((x, 2.39), (x, 2.71), color=SHARED, width=1.2)
            letter(c, (x, 2.95), "H")
            free.append(((x, 1.35), (x, 1.91), (x, 1.59)))
        for s, x in ((-1, x0), (1, x0 + 5 * B)):
            free.append(((x + s * B, 2.15), (x + s * 0.22, 2.15), (x + s * (B - 0.22), 2.15)))
        assert 6 + len(free) == 14
        for p, a, b in free:
            if all_:
                c.segment(a, b, color=SHARED, width=1.2)
                letter(c, p, "H")
            else:
                c.circle(p, 0.2, color="#BE123C", width=1.0, dash="dashed")
        c.label((x0 + 2.5 * B, 0.45), r"\mathrm{C_6H_{14}}" if all_ else r"\mathrm{C_6H_6}", pos="center")
