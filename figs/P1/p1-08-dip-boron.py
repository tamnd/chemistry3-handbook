"""P1, Chapter 8, fig:pul-dip-boron. The price of the loosest electron of Be and of B, with their boxes."""

from _p1_08 import FIRST, LEFT, PULL, PUSH

from chb.figlib import WIDE, figure

DEEP = 8.298019 + 4.63      # eV: a 2s electron of boron; the ion is left in 2s2p, 4.63 eV up (NIST ASD, as in Chapter 7)


def box(c, x, y, spins, w=0.62, h=0.62, lost=False):
    """One orbital as a box with its electrons as arrows; the arrow of the electron that leaves is in colour."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color="ink", width=0.8)
    for i, s in enumerate(spins):
        px = x + (0.13 * (2 * i - 1) if len(spins) == 2 else 0)
        colour = PULL if lost and i == len(spins) - 1 else "ink"
        ends = ((px, y + 0.1), (px, y + h - 0.1))
        c.arrow(*(ends if s > 0 else ends[::-1]), color=colour, width=1.4 if colour == PULL else 0.9)


@figure("p1-08-dip-boron", size=(WIDE, 2.9), kind="energy-profile",
        alt="Energy levels of the outer electrons of beryllium and boron below a dashed line for the free electron. In "
            "beryllium the loosest electron is one of a pair in 2s, 9.3 electronvolts below the line. In boron the 2s pair "
            "lies deeper, at 12.9 electronvolts, and the loosest electron is in 2p, only 8.3 electronvolts below the line.")
def dip_boron(c):
    k = 0.42
    top = 0.0
    assert FIRST["Be"] > FIRST["B"]
    c.path([(-0.6, top), (9.0, top)], color="muted", width=0.8, dash="dashed")
    c.text((4.2, top), "the electron is free", pos="above")
    be, b = -k * FIRST["Be"], -k * FIRST["B"]
    # Be
    c.segment((0.1, be), (1.9, be), width=1.4)
    box(c, 1.0, be + 0.06, (1, -1), lost=True)
    c.arrow((2.3, be), (2.3, top), color=LEFT, width=1.6)
    c.label((2.3, (be + top) / 2), "9.3\\ \\mathrm{eV}", pos="right", color=LEFT)
    s = -k * DEEP
    c.segment((5.0, s), (6.8, s), width=1.4)
    box(c, 5.9, s + 0.06, (1, -1))
    c.segment((5.0, b), (7.4, b), width=1.4)
    for i, spins in enumerate(((1,), (), ())):
        box(c, 5.38 + 0.82 * i, b + 0.06, spins, lost=True)
    c.arrow((7.8, b), (7.8, top), color=PUSH, width=1.6)
    c.label((7.8, (b + top) / 2), "8.3\\ \\mathrm{eV}", pos="right", color=PUSH)
    c.label((7.0, s), "12.9\\ \\mathrm{eV}\\ \\text{deep}", pos="right")
    for x, y, name in ((0.0, be, "2s"), (4.9, s, "2s"), (4.9, b, "2p")):
        c.text((x, y + 0.3), name, pos="left")
    c.text((1.0, s - 0.6), "beryllium")
    c.text((5.9, s - 0.6), "boron")
