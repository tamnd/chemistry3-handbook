"""B1, Chapter 9, fig:inh-error-seat. Two brakes that agree at one amount of substrate and part at another one."""

from _b1 import RIGHT, cross, hook, page
from _b1_08 import dot, line, say, small
from _b1_09 import BRAKE, FREE, other, same, seats
from chb.figlib import FULL, figure

LOW, HIGH, ONE = 1, 25, 3                                 # the brake on the same seat stands at 3 times its K_I
TWO = (1 + ONE + LOW) / (1 + LOW) - 1                     # the amount of the other brake with the same rate at the first dot


@figure("b1-09-error-every-brake-is-on-the-seat", size=(FULL, 2.9), kind="drawing",
        alt="Left, with a red cross: three enzymes with an orange brake in each pocket, and one dot. Right, with a green hook: two curves of the rate meet at the first dot. At the second dot the one of the same seat has gone up to 0.86 and "
            "the one of another seat stands at 0.38. Beside each curve its enzyme.")
def draw(c):
    page(c, FULL, 2.9)
    c.segment((4.75, 0.4), (4.75, 7.0), color="light", width=0.8)
    cross(c, 0.45, 6.8, 0.16)
    say(c, (0.75, 6.8), "one dot, one idea", "right", "ink", gap=2)
    for k, (x, y) in enumerate(((1.1, 5.4), (2.3, 5.15), (3.5, 5.4))):
        seats(c, x, y, 0.45, (110, 90, 70)[k], "I")
    at = small(c, 0.75, 1.2, 3.3, 2.5, (0, 30), (0, 1.05))
    dot(c, at(LOW, same(LOW, ONE)), "ink", 0.12)
    say(c, (0.75, 3.95), "rate", "right", "mutedtext", gap=0)
    say(c, (2.4, 0.85), "substrate", "center", "mutedtext")
    assert abs(same(LOW, ONE) - other(LOW, TWO)) < 1e-12 and same(HIGH, ONE) > 2 * other(HIGH, TWO)
    hook(c, 5.2, 6.8, 0.17, RIGHT)
    say(c, (5.5, 6.8), "two dots tell", "right", "ink", gap=2)
    at = small(c, 5.4, 1.2, 5.6, 4.9, (0, 30), (0, 1.05))
    line(c, at, same, 0, 30, FREE, 1.3, "dashed", power=2)
    line(c, at, lambda s: same(s, ONE), 0, 30, BRAKE, 2.3, power=2)
    line(c, at, lambda s: other(s, TWO), 0, 30, "#7F1D1D", 2.3, power=2)
    dot(c, at(LOW, same(LOW, ONE)), "ink", 0.12)
    for f, i in ((same, ONE), (other, TWO)):
        dot(c, at(HIGH, f(HIGH, i)), "ink", 0.12)
    say(c, (at(9, 0)[0], at(0, same(9))[1]), "no brake", 110, FREE, gap=4)
    say(c, (5.4, 6.3), "rate", "right", "mutedtext", gap=0)
    say(c, (8.2, 0.85), "substrate", "center", "mutedtext")
    seats(c, 12.1, at(0, same(30, ONE))[1] - 0.2, 0.55, 90, "I")
    seats(c, 12.1, at(0, other(30, TWO))[1], 0.55, 90, "S", True)
    say(c, (12.1, at(0, same(30, ONE))[1] - 0.8), "same seat", "below", BRAKE, gap=3)
    say(c, (12.1, at(0, other(30, TWO))[1] - 0.75), "another seat", "below", "#7F1D1D", gap=3)
