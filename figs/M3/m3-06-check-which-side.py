"""M3, Chapter 6, fig:jnc-check-side. Two junctions between wires. The reader says in which one a current flows; the figure does not tell."""

from _m3_06 import ATOM, BACK, FILL, FULL, MAIN, N_SIDE, P_SIDE, figure, page, pl, say


def circuit(c, x, name, left, right):
    c.polygon([(x - 1.5, 3.3), (x, 3.3), (x, 4.4), (x - 1.5, 4.4)], color=None, fill=left[1], layer=BACK)
    c.polygon([(x, 3.3), (x + 1.5, 3.3), (x + 1.5, 4.4), (x, 4.4)], color=None, fill=right[1], layer=BACK)
    c.polygon([(x - 1.5, 3.3), (x + 1.5, 3.3), (x + 1.5, 4.4), (x - 1.5, 4.4)], color=ATOM, width=0.9, fill=None, layer=MAIN)
    c.segment((x, 3.3), (x, 4.4), color="ink", width=1.3, layer=FILL)
    say(c, x - 0.75, 3.85, left[0])
    say(c, x + 0.75, 3.85, right[0])
    c.path([(x - 1.5, 3.85), (x - 2.4, 3.85), (x - 2.4, 1.6), (x - 0.12, 1.6)], color=ATOM, width=1.3)
    c.path([(x + 1.5, 3.85), (x + 2.4, 3.85), (x + 2.4, 1.6), (x + 0.12, 1.6)], color=ATOM, width=1.3)
    c.segment((x - 0.12, 1.15), (x - 0.12, 2.05), color="ink", width=1.4)                    # the long thin plate is plus
    c.segment((x + 0.12, 1.35), (x + 0.12, 1.85), color="ink", width=3.4)
    pl.charge(c, (x - 0.75, 2.05), 1, r=0.18)
    pl.charge(c, (x + 0.75, 2.05), -1, r=0.18)
    say(c, x, 5.05, name)


@figure("m3-06-check-which-side", size=(FULL, 2.2), kind="apparatus",
        alt="Two circuits, each with a source below and a crystal with two halves above. In circuit 1 the plus wire goes to the half marked p and the minus wire to the half marked n. In "
            "circuit 2 the plus wire goes to the half marked n and the minus wire to the half marked p.")
def two(c):
    page(c, FULL, 2.2)
    circuit(c, 3.4, "circuit 1", ("p", P_SIDE), ("n", N_SIDE))
    circuit(c, 9.9, "circuit 2", ("n", N_SIDE), ("p", P_SIDE))
