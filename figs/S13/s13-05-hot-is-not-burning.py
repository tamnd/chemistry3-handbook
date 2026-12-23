"""S13, Chapter 5, fig:fla-hot-is-not-burning. What happens to a grain of table salt in a gas flame, in three steps from below."""

from _s13 import page
from _s13_05 import FLAME, burner, flame, ripple

from chb.figlib import FULL, figure, tint

YELLOW, GREY, TEAL = "#B45309", "#6B7280", "#0F766E"


@figure("s13-05-hot-is-not-burning", size=(FULL, 3.1), kind="drawing",
        alt="A burner with a tall flame, and three steps beside it. One: a grain of salt melts on the rod and turns into vapour. Two: single sodium atoms rise in the hot gas. Hits from hot molecules "
            "give them energy, and they give it away as yellow light. Three: the atoms leave the flame at the top and are still sodium. At the foot, the gas burns with oxygen and gives the heat.")
def vapour(c):
    page(c, FULL, 3.1)
    x = 3.1
    burner(c, x, 1.55, h=1.0, w=0.8)
    flame(c, x, 1.55, 2.4, FLAME["gas"], w=0.72)
    flame(c, x, 2.75, 4.6, FLAME["Na"], w=0.95)
    c.segment((0.35, 2.55), (2.95, 2.85), color="ink", width=2.2)
    for u, v in ((2.72, 2.95), (2.85, 3.0), (2.97, 2.97)):
        c.circle((u, v), 0.075, color="ink", fill="white", width=0.6)
    atoms = ((3.05, 3.55), (3.5, 3.95), (2.75, 4.2), (3.25, 4.75), (2.85, 5.3), (3.35, 5.65))
    for u, v in atoms:
        c.circle((u, v), 0.2, color=YELLOW, fill=tint(YELLOW, 0.75), width=0.7)
        c.label((u, v), r"\mathrm{Na}", pos="center", size="scriptsize", tick=True)
    ripple(c, (3.75, 4.05), (5.0, 4.45), YELLOW, waves=3, high=0.1)
    ripple(c, (2.5, 4.3), (1.25, 4.75), YELLOW, waves=3, high=0.1)
    ripple(c, (3.6, 5.72), (4.85, 6.15), YELLOW, waves=3, high=0.1)
    for y, n, head, words, at in ((6.95, 3, "Out at the top.", "Cooler, dark, and still sodium.", (3.15, 7.15)),
                                  (5.35, 2, "Atoms in the hot gas.", "A hit gives energy. Light takes it away.", (3.6, 4.75)),
                                  (3.45, 1, "A grain on the rod.", "It melts and becomes vapour.", (3.15, 2.98)),
                                  (1.75, 0, "The gas burns with oxygen.", "This is the fire. It gives the heat.", (3.75, 1.95))):
        c.segment(at, (6.0, y), color="muted", width=0.5)
        if n:
            c.circle((6.25, y), 0.24, color="ink", fill="white", width=0.8)
            c.label((6.25, y), str(n), pos="center", size="footnotesize")
        c.text((6.7, y + 0.2), r"\strut \textbf{" + head + "}", pos="right", gap=0)
        c.text((6.7, y - 0.24), r"\strut " + words, pos="right", gap=0)
