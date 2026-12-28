"""P8, Chapter 11, fig:dlv-sixth-or-second. How much less salt is needed when the ion has a higher charge"""

from _p8_11 import BLUE, ORANGE, Paper, dot, ion, page, sign, words

from chb.figlib import figure


@figure("p8-11-sixth-or-second", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="A graph with steps of ten on both axes. The charge number goes from 1 to 4. The steep line of the sixth power reaches 729 at 3 and 4096 at 4. The gentle line of the square reaches 9 at 3 and 16 at 4. Measured points for charge 2 lie at 3.0, 4.4 and 8.6. For charge 3 they lie at 69 and 1000, and for charge 4 at 8300.")
def sixth_or_second(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (1.9, 13.0), (1.25, 7.1), (0.93, 4.6), (0.7, 2e4), True, True)
    p.bottom([1, 2, 3, 4], "charge number of the ion with the opposite sign", grid=True)
    p.left([1, 10, 100, 1000, 10000], "how many times less salt is needed", ["1", "10", "100", "1000", "10,000"], grid=True)
    p.curve(lambda z: z ** 6.0, 1, 4.5, color=ORANGE, width=2.0)
    p.curve(lambda z: z * z, 1, 4.5, color=BLUE, width=2.0, dash="dashed")
    words(c, *p.at(1.55, 60), "sixth power, $z^6$", colour=ORANGE)
    words(c, *p.at(3.42, 5.2), "square, $z^2$", colour=BLUE)
    dot(c, p.at(1, 1), "dot", "ink", 0.11)
    for z, v, m, t, side in ((2, 3.0, "ring", r"Mg$^{2+}$", "under"), (2, 4.4, "ring", r"Ca$^{2+}$", "left"), (3, 69, "ring", r"La$^{3+}$", "right"), (2, 8.6, "square", r"SO$_4^{2-}$", "right"), (3, 1000, "square", r"Fe(CN)$_6^{3-}$", "left"), (4, 8300, "square", r"Fe(CN)$_6^{4-}$", "left")):
        q = p.at(z, v)
        dot(c, q, m, "ink", 0.11)
        if side == "under":
            words(c, q[0], q[1] - 0.38, t, size="small")
        else:
            words(c, q[0] + (0.22 if side == "right" else -0.22), q[1] + (0.12 if v == 4.4 else 0), t, pos=side, size="small")
    dot(c, (2.35, 6.55), "ring", "ink", 0.11)
    words(c, 2.6, 6.55, "balls with a minus charge", pos="right", size="small")
    dot(c, (2.35, 6.05), "square", "ink", 0.11)
    words(c, 2.6, 6.05, "balls with a plus charge", pos="right", size="small")
