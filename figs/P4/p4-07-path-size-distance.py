"""P4, Chapter 7, fig:hit-three-lengths. The size of a molecule, the way to its neighbour and the free path, on one ruler."""

from _p4_07 import D, EDGE, FULL, GREY, LAM, ONE, READY, label, page, random

from chb.figlib import figure

H = 1.85
X0, X1, Y = 0.7, 12.95, 2.5
U = (X1 - X0) / 70                                        # cm for one nm


@figure("p4-07-path-size-distance", size=(FULL, H), kind="drawing",
        alt="One long ruler of 70 nanometres. A molecule of nitrogen is a dot 0.37 nanometres wide. The neighbour is 3.4 nanometres away. The free path of "
            "67 nanometres goes from one end of the ruler nearly to the other.")
def path_size_distance(c):
    page(c, FULL, H)
    def at(nm):
        return X0 + U * nm
    c.segment((X0, 1.0), (X1, 1.0), color="muted", width=0.8)
    for i in range(0, 71, 10):
        c.tick((at(i), 1.0), (0, -1), color="muted")
        label(c, at(i), 0.95, str(i), "muted", "below", 4)
    label(c, X1 + 0.12, 1.32, "nm", "muted", "left")
    rnd = random.Random(11)
    for i in range(21):
        for j in range(-1, 2):
            if (i, j) != (0, 0):
                c.circle((at(EDGE * i + rnd.uniform(-0.9, 0.9)), Y + U * (EDGE * j + rnd.uniform(-0.9, 0.9)) + (0.06 if j == 0 and i < 20 else 0)), U * D / 2,
                         n=16, color=None, fill=GREY)
    c.arrow((X0, Y), (at(LAM), Y), color=ONE, width=1.3)
    c.circle((X0, Y), U * D / 2, n=24, color=ONE, width=0.5, fill=ONE)
    c.circle((at(LAM + 0.4), Y), U * D / 2, n=24, color=READY, width=0.5, fill=READY)
    c.brace((at(LAM), 1.75), (X0, 1.75), color=ONE)
    label(c, at(LAM / 2) + 1.9, 1.42, "free path, 67 nm", ONE, "center")
    label(c, X0 - 0.2, 4.2, "a molecule, 0.37 nm", ONE)
    c.segment((X0, 4.0), (X0, Y + 0.12), color=ONE, width=0.4)
    c.segment((X0, 3.55), (at(EDGE), 3.55), color="ink", width=0.9)
    for q in (0, EDGE):
        c.segment((at(q), 3.45), (at(q), 3.65), color="ink", width=0.9)
    label(c, at(EDGE) + 0.15, 3.55, "to the neighbour, 3.4 nm")
