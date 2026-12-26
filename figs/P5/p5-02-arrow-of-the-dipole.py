"""P5, Chapter 2, fig:jmp-arrow. One flat molecule in three positions to the field, and the share cos squared of the strength."""

from _p5_02 import FULL, GREY, JUMP, MARK, SHAKE, figure, math, page, say, says

H = 2.1


def ladder(c, x, y, angle, rings=3, r=0.36):
    """A flat molecule of rings in a row, seen from above, with its long direction at this angle."""
    u, v = (math.cos(math.radians(angle)), math.sin(math.radians(angle))), None
    v = (-u[1], u[0])
    for k in range(rings):
        s = (k - (rings - 1) / 2) * r * math.sqrt(3)
        ring = [(s + r * math.sin(math.tau * m / 6), r * math.cos(math.tau * m / 6)) for m in range(6)]
        c.path([(x + a * u[0] + b * v[0], y + a * u[1] + b * v[1]) for a, b in ring], closed=True, color=GREY, width=1.5)


@figure("p5-02-arrow-of-the-dipole", size=(FULL, H), kind="drawing",
        alt="A molecule of three rings in a row, three times, with a violet arrow along its long direction. The field points up each time. When the arrow is along the field the share is 1. At 45 degrees it is 0.50. Across it is 0.")
def draw(c):
    page(c, FULL, H)
    for k, angle in enumerate((90, 45, 0)):
        x, y = 2.9 + 4.3 * k, 3.15
        c.arrow((x - 1.75, y - 1.0), (x - 1.75, y + 1.0), color=SHAKE, width=2.0)
        ladder(c, x, y, angle)
        t = math.radians(angle)
        c.arrow((x - 1.15 * math.cos(t), y - 1.15 * math.sin(t)), (x + 1.15 * math.cos(t), y + 1.15 * math.sin(t)), color=JUMP, width=2.0, both=True, layer=MARK)
        off = 90 - angle
        say(c, x, 1.45, ("along the field", "45° to the field", "across the field")[k], pos="center", color="mutedtext")
        say(c, x, 0.95, f"{math.cos(math.radians(off)) ** 2:.2f}" if 0 < off < 90 else ("1", "", "0")[k], pos="center", size="Large", color=JUMP)
    say(c, 0.1, 4.9, "orange: the field", color=SHAKE)
    say(c, 3.6, 4.9, "violet: the transition dipole", color=JUMP)
    says(c, 13.3, 0.25, "calculated, on a drawn molecule")
