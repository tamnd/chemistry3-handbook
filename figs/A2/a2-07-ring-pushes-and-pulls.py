"""A2, Chapter 7, fig:shi-pushes. The hydrogens on the ring of 4-hydroxybenzaldehyde beside the one of benzene, record 582."""

from _a2_07 import ALIEN, CLOUD, FULL, GREY, STRUT, Sheet, draw, figure, letters_at, page, shifts

NAME = "4-hydroxybenzaldehyde"


@figure("a2-07-ring-pushes-and-pulls", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="On the left the formula of 4-hydroxybenzaldehyde with two hydrogens a beside the CHO and two hydrogens b beside the OH. On the "
            "right an axis from 8.2 to 6.6 ppm: a stands at 7.76, b at 6.93, and a dashed line for benzene at 7.37 between them.")
def pushes(c):
    page(c, FULL, 2.5)
    d = draw(c, NAME, 2.9, 3.5, 0.95)
    letters_at(c, d, NAME, ((4, "a", ALIEN), (9, "a", ALIEN), (5, "b", CLOUD), (8, "b", CLOUD)))
    v = {round(r[0], 2) for r in shifts(582)}
    assert {7.76, 6.93} <= v
    s = Sheet(c, (6.6, 13.2, 1.15, 5.35), 8.2, 6.6, "proton", (8, 7.5, 7), "shift in ppm", mark=False)
    s.bar(7.37, 0.86, colour=GREY, width=1.2, dash="dashed")
    s.name(7.37, 0.86, "benzene 7.37", colour=GREY)
    for v, word, ink in ((7.76, "a", ALIEN), (6.93, "b", CLOUD)):
        s.bar(v, 0.6, colour=ink, width=2.4)
        s.name(v, 0.6, f"{word}  {v}", colour=ink)
    c.arrow((s.x(7.41), s.y(0.35)), (s.x(7.72), s.y(0.35)), color=ALIEN, width=1.4)
    c.arrow((s.x(7.33), s.y(0.35)), (s.x(6.97), s.y(0.35)), color=CLOUD, width=1.4)
    c.text((s.x(7.565), s.y(0.22)), STRUT + "CHO pulls", color=ALIEN)
    c.text((s.x(7.15), s.y(0.22)), STRUT + "OH pushes", color=CLOUD)
