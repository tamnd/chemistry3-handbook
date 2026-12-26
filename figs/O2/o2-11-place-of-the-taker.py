"""O2, Chapter 11, fig:dzn-place-of-the-taker, the still picture: the nitro group at place 4. The moving picture is interactive/place-of-the-taker."""

from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, Ring, heading, ion, minus, nitro, panel, say, tint

from chb.figlib import FULL, figure

H = 2.6
B = 0.72


@figure("o2-11-place-of-the-taker", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: a ring with fluorine at place 1 and the numbers 2 to 6 at the other places. The nitro group stands at place 4. Red minus signs mark the places 2, 4 and 6. "
            "Right, in a frame: the drawing in which the pair has gone into the nitro group and both oxygen atoms have a minus. The words say: the minus reaches the taker, and the exchange goes well.")
def place(c):
    page(c, FULL, H)
    r = Ring(c, 3.0, 3.6, B)
    r.guest(1, "F", OUT)
    nitro(c, r, 4, colour=CENTRE)
    for k in range(1, 7):
        say(c, *(r[k] - 0.34 * r.unit(k)), str(k), GREY)
    for k in (2, 6):
        minus(c, r.out(k, 0.5))
    minus(c, r[4] + (0.38, -0.12))
    say(c, 3.0, 0.45, "the minus can stand on 2, 4 and 6")
    panel(c, 6.4, 0.95, 13.1, 6.3, CENTRE, tint(CENTRE, 0.93), 1.2)
    q = Ring(c, 8.1, 3.75, 0.62, ion(1)[1][1])
    q.two(1, "Nu", "F", (IN, OUT))
    nitro(c, q, 4, "taken")
    heading(c, 11.2, 4.3, "yes", CENTRE)
    say(c, 11.2, 3.75, "the minus gets into")
    say(c, 11.2, 3.3, "the nitro group")
    say(c, 9.75, 0.45, "the exchange goes well")
