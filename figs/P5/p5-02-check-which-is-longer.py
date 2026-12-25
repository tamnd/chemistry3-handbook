"""P5, Chapter 2, fig:jmp-check-longer. Two invented molecules with the height of the step and the transition dipole."""

from _p5 import levels
from _p5_02 import JUMP, figure, page, say, says

WIDE = 0.9 * 5.3
H = 2.0


@figure("p5-02-check-which-is-longer", size=(WIDE, H), kind="energy-profile",
        alt="Two molecules, A and B, each with a lower and an upper level and an arrow down. The step of A is 20,000 per centimetre and its dipole is 1 debye. The step of B is half as high, 10,000 per centimetre, and its dipole is 2 debye.")
def draw(c):
    page(c, WIDE, H)
    for x, name, top, place, dipole in ((1.2, "A", 3.0, "20,000", "1 D"), (7.4, "B", 1.5, "10,000", "2 D")):
        levels(c, x, x + 2.3, 1.1, 1.1 + top, colour=JUMP, up=False, dash="dotted")
        say(c, x - 0.75, 4.1, name, size="Large")
        say(c, x + 1.35, 1.1 + top / 2 + 0.25, place + " 1/cm")
        say(c, x + 1.35, 1.1 + top / 2 - 0.25, "dipole " + dipole, color=JUMP)
    c.segment((6.1, 0.8), (6.1, 4.6), color="light", width=0.8)
    says(c, 11.9, 0.3, "invented numbers")
