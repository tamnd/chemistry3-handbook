"""O2, Chapter 8, fig:mic-problem-ring. A ring of six for a problem."""

from _o2_08 import FULL, figure, general, page, ringback

W, H = 0.75 * FULL, 1.75


@figure("o2-08-problem-ring-backwards", size=(W, H), aspect="auto", kind="structure",
        alt="A ring of six carbon atoms with a C=O at the top. The C=C begins at the next carbon atom. The carbon atom at its other end has a CH3 group, and the one after it has the group CO-CH3.")
def ring(c):
    page(c, W, H)
    ringback(c, 2.54 * W / 2, 2.54 * H / 2, 0.92)
