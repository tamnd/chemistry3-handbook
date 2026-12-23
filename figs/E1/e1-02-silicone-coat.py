"""E1, Chapter 2, fig:hai-silicone. A short piece of dimethicone, drawn as a zigzag of silicon and oxygen (dodecamethylpentasiloxane)."""

from _e1 import page, polar
from _e1_02 import STRUT

from chb.figlib import FULL, figure

STEP, LOW, HIGH = 1.12, 1.95, 2.6


@figure("e1-02-silicone-coat", size=(FULL, 1.5), kind="structure",
        alt="A chain in which silicon and oxygen atoms take turns, five silicon and four oxygen. Each silicon also carries two groups with one carbon, and the two at the "
            "ends carry three.")
def silicone(c):
    page(c, FULL, 1.5)
    at = [(2.25 + STEP * k, LOW if k % 2 == 0 else HIGH) for k in range(9)]

    def bond(p, q, a, b):
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        c.segment((p[0] + a * (q[0] - p[0]) / d, p[1] + a * (q[1] - p[1]) / d), (q[0] - b * (q[0] - p[0]) / d, q[1] - b * (q[1] - p[1]) / d), color="ink", width=1.1)

    for k in range(8):
        bond(at[k], at[k + 1], *((0.27, 0.2) if k % 2 == 0 else (0.2, 0.27)))
    for k, p in enumerate(at):
        c.text(p, "Si" if k % 2 == 0 else "O", pos="center", color="ink" if k % 2 == 0 else "#B91C1C")
        for a in () if k % 2 else (242, 298):
            q = polar(p, a, 1.05)
            bond(p, q, 0.27, 0.24)
            c.label((q[0] + 0.02, q[1]), r"\mathrm{CH_3}", pos="center")
        if k in (0, 8):
            q = polar(p, 150 if k == 0 else 30, 1.05)
            bond(p, q, 0.27, 0.3)
            c.label((q[0] + (-0.1 if k == 0 else 0.12), q[1] + 0.05), r"\mathrm{H_3C}" if k == 0 else r"\mathrm{CH_3}", pos="center")
    c.text((6.73, 0.35), STRUT + "silicon and oxygen take turns", color="mutedtext")
