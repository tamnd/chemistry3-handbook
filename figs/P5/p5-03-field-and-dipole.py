"""P5, Chapter 3, fig:rgd-field-and-dipole. A dipole that turns between two plates, at eight moments with equal time between them.

The angle comes from the energy: speed squared = 1 + 0.65 cos(angle), with the angle between the dipole and the field. The program
steps through one turn and marks eight equal parts of its time.
"""

from _p5_03 import FULL, GREY, SHAKE, TURN, WRONG, figure, math, page, say, says

H = 2.9
PULL = 0.65


def moments_of_a_turn(n=8, steps=20000):
    """The angles, in radians, at n moments with equal time between them. The turn begins where the dipole points along the field."""
    d = math.tau / steps
    times, t = [0.0], 0.0
    for k in range(steps):
        t += d / math.sqrt(1 + PULL * math.cos((k + 0.5) * d))
        times.append(t)
    out, k = [], 0
    for m in range(n):
        while times[k] < (m + 0.5) * t / n:
            k += 1
        out.append(k * d)
    return out


@figure("p5-03-field-and-dipole", size=(FULL, H), kind="structure",
        alt="A plate with minus signs above and a plate with plus signs below. Between them a turning dipole at eight moments on a circle. The dots of its plus end lie far apart at the top, near the minus plate, and close together at the bottom, near the plus plate.")
def draw(c):
    page(c, FULL, H)
    x, y, r = 4.6, 3.75, 1.55
    for yy, sign, colour in ((6.45, "−", GREY), (1.05, "+", WRONG)):
        c.rounded_rect(1.6, yy - 0.14, 7.6, yy + 0.14, 0.05, color=colour, width=1.0, fill="light")
        for k in range(7):
            say(c, 1.9 + 0.9 * k, yy + (0.36 if yy > 3 else -0.4), sign, pos="center", color=colour)
    c.circle((x, y), r, color="light", width=1.0, dash="dashed")
    for a in moments_of_a_turn():
        ux, uy = math.sin(a), math.cos(a)
        c.segment((x, y), (x + r * ux, y + r * uy), color="light", width=1.2)
        c.circle((x + r * ux, y + r * uy), 0.13, fill=WRONG, color="ink", width=0.6)
    c.circle((x, y), 0.07, fill="ink", color="ink")
    bow = [math.radians(70 - 5 * k) for k in range(16)]
    c.path([(x + 0.62 * math.cos(w), y + 0.62 * math.sin(w)) for w in bow], color=TURN, width=1.4, arrow="->")
    c.arrow((0.75, 1.3), (0.75, 6.2), color=SHAKE, width=1.3)
    say(c, 0.2, 6.75, "field", color=SHAKE)
    say(c, 8.3, 5.25, "along the field: fast,", size="normalsize")
    say(c, 8.3, 4.8, "the dots lie far apart", color="mutedtext")
    say(c, 8.3, 2.65, "against the field: slow,", size="normalsize")
    say(c, 8.3, 2.2, "the dots lie close together", color="mutedtext")
    c.circle((8.45, 3.72), 0.13, fill=WRONG, color="ink", width=0.6)
    say(c, 8.75, 3.72, "plus end of the dipole")
    says(c, 13.2, 0.3, "drawn, much too strong")
