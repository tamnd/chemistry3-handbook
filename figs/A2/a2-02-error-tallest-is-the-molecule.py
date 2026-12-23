"""A2, Chapter 2, fig:mas-tallest. Hexane with the wrong label on the base peak."""

from _a2_02 import FULL, GREY, STRUT, WRONG, cross, figure, mass, page, record


@figure("a2-02-error-tallest-is-the-molecule", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="The mass spectrum of hexane. The tallest bar is at 57, and a note with a cross says: the molecule weighs 57 u. To the "
            "right of it stand bars at 71 and at 86 with 23 percent, and an arrow points at 86.")
def tallest(c):
    page(c, FULL, 2.75)
    peaks = record("N_HEXANE", 4)
    s = mass(c, (0.5, 13.0, 1.3, 5.2), peaks, 24, 92, (30, 40, 50, 60, 70, 80, 90), width=2.6)
    for at, dx in ((41, -0.1), (43, 0.12), (56, -0.22), (71, 0), (86, 0), (29, 0)):
        s.name(at, max(h for m, h in peaks if round(m) == at) / 100, str(at), dx=dx)
    c.rounded_rect(6.05, 5.85, 10.95, 6.75, 0.12, color=WRONG, width=1.2, fill="white")
    c.text((8.2, 6.3), STRUT + "the molecule weighs 57 u")
    cross(c, 10.6, 6.3, 0.16)
    c.segment((s.x(57), 5.27), (s.x(57), 5.85), color=WRONG, width=1.0)
    c.arrow((s.x(86), 4.25), (s.x(86), 2.85), color="ink", width=1.2)
    c.text((s.x(86) - 0.2, 4.6), STRUT + "and who is this?")
