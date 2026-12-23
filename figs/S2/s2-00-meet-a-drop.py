"""S2, Front matter, fig:s2-meet-a-drop. The four friends and the drop at the end of a finger."""

from _s2 import _s1, page, person, teddy
from _s2_00 import CM, Art, droplet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-00-meet-a-drop", size=(FULL, 2.9), kind="drawing",
        alt="A room. Mai holds up one finger, and a large drop of water with two eyes and a smile hangs from its end. Sam and Grandfather look at "
            "the drop from the other side, and Teddy sits on the floor.")
def meet_a_drop(c):
    page(c, FULL, 2.9)
    b = (0.05, 0.05, 13.4, CM * 2.9 - 0.05)
    _s1.ground(c, *b, floor=1.6)
    person(c, "grandfather", (9.9, 0.7), 0.74, left=(-1.5, 2.3), right=(1.2, 2.0), look=(-1, 0.1))
    p = person(c, "mai", (3.4, 0.6), 0.86, left=(-1.1, 2.0), right=(2.1, 4.7), look=(1, 0.0))
    person(c, "sam", (7.55, 0.6), 0.86, left=(-0.9, 1.6), look=(-1, 0.2))
    teddy(c, (12.2, 0.5), 0.5)
    q = p.T([(2.1, 4.7)])[0]
    f = Art(c)
    f.shape(_s1.tube([(q[0], q[1]), (q[0] + 0.42, q[1] + 0.02)], 0.2, 0.17), _s1.PEOPLE["mai"]["skin"])
    droplet(Art(c, (q[0] + 0.5, q[1] - 0.95)), 0.46)
