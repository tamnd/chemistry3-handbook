"""P1, Chapter 6, fig:orb-opening. Electrons that land behind two slits, one after the other: a run by chance with the slits
and the numbers of electrons of bach2013. The same run in all four frames, stopped at 7, 209, 1004 and 6235."""

from _p1_06 import dots, page, speckle

from chb.figlib import BACK, FULL, figure

RUN = dots(6235)
STOPS = (7, 209, 1004, 6235)
near = [sum(abs(u - k) < 0.1 for u, _ in RUN) for k in (0, 0.5, 1)]
assert near[1] < 0.08 * near[0] and near[2] > 0.8 * near[0], near         # stripes at 0 and 1, almost nothing between
few = [sum(abs(u - 0.5) < 0.1 for u, _ in RUN[:n]) for n in STOPS]


@figure("p1-06-opening", size=(FULL, 1.75), kind="graph",
        alt="Four square frames with dots. The first has 7 dots without any order. The second has 209 dots, and "
            "perhaps a pattern. In the third, with 1004 dots, upright stripes can be seen. In the fourth, with 6235 dots, five "
            "upright stripes stand clear, with almost empty gaps between them.")
def opening(c):
    w, gap = 3.1, 0.3
    page(c, 4 * w + 3 * gap + 0.1, 3.8)
    for k, n in enumerate(STOPS):
        x0 = 0.05 + k * (w + gap)
        c.polygon([(x0, 0.6), (x0 + w, 0.6), (x0 + w, 3.7), (x0, 3.7)], color="muted", width=0.5, fill="#F8FAFC", layer=BACK)
        size = (2.2, 1.3, 1.0, 0.8)[k]
        speckle(c, ((x0 + w / 2 + u * w / 5.4, 2.15 + 1.48 * y) for u, y in RUN[:n]), size=size)
        c.text((x0 + w / 2, 0.25), f"{n} electrons", pos="center", gap=0)
