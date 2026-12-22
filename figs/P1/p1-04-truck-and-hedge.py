"""P1, Chapter 4, fig:nuc-truck-and-hedge. A fast alpha particle goes through the electrons of an atom, and a slow atom turns
back at their edge."""

from _p1_04 import ALPHA, NEG, POS

from chb.figlib import BACK, FULL, figure, tint

WARM = 1.5 * 8.617333262e-5 * 300       # eV, the mean energy of motion of an atom at 300 K
assert f"{ALPHA:.2f}" == "7.69" and f"{WARM:.2f}" == "0.04" and round(ALPHA * 1e6 / WARM, -8) == 2e8


def cloud(c, x, y, r):
    """An atom without a sharp edge: the electrons as a pale cloud, and a dot for the nucleus."""
    for i in range(12):
        c.circle((x, y), r * (1 - 0.078 * i), color=None, fill=tint(NEG, 0.95 - 0.05 * i), layer=BACK)
    c.circle((x, y), 0.05, color=None, fill=POS)


@figure("p1-04-truck-and-hedge", size=(FULL, 2.0), panels=2, kind="drawing",
        alt="Two drawings. On the left an alpha particle, a small brown dot, flies on a straight line through the pale blue "
            "cloud of electrons of an atom and passes far from the dot of the nucleus. On the right an atom, also a cloud with "
            "a dot, comes from the left to the same atom. An arrow shows that it turns back where the two clouds touch, "
            "and the two nuclei are still far apart.")
def truck_and_hedge(fast, slow):
    for c in (fast, slow):
        c.view(-3.3, 2.1, -1.75, 1.75)
        cloud(c, 0.6, 0, 1.4)
    fast.caption = "an alpha particle: 7.69 million eV"
    slow.caption = "an atom of your hand: 0.04 eV"
    fast.circle((-3.0, 0.62), 0.09, color=None, fill=POS)
    fast.arrow((-2.85, 0.62), (2.1, 0.62), color=POS, width=1.4)
    cloud(slow, -1.93, 0, 1.1)
    slow.path([(-3.2, 1.35), (-1.2, 1.35), (-0.95, 1.5), (-1.2, 1.65), (-3.2, 1.65)], color="ink", width=1.1, arrow="->", smooth=True)
