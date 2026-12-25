"""O3, Chapter 8, fig:kie-check-reasons. Three passes with letters, without the names of the reasons."""

from _o3_08 import FULL, LIGHT, atom, bond, figure, frame, letter, page, road, say
@figure("o3-08-check-three-reasons", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Three frames. A: carbon, hydrogen and base on one line, the hydrogen atom close to carbon and far from the base. B: two joined carbon "
            "atoms with the hydrogen atom over the bond, dashed bonds to both. C: a way with two passes, the C-H bond breaks at the second, lower one.")
def check_reasons(c):
    page(c, FULL, 2.35)
    for k, t in enumerate("ABC"):
        x = 0.1 + 4.45 * k
        frame(c, x, 0.2, x + 4.25, 5.5)
        letter(c, x + 0.4, 5.1, t)
        say(c, x + 2.12, 0.6, "effect near 3", "mutedtext")
    a, h, b = (0.95, 3.0), (1.85, 3.0), (3.7, 3.0)
    atom(c, a, "C")
    atom(c, h, "H", LIGHT)
    atom(c, b, "B")
    bond(c, a, h, a=0.22, b=0.22)
    bond(c, h, b, "half", 0.24, 0.24)
    bond(c, a, (0.45, 3.7), a=0.22, b=0)
    bond(c, a, (0.5, 2.25), "front", a=0.22, b=0)
    a, b, h = (5.8, 2.4), (7.6, 2.4), (6.7, 3.75)
    atom(c, a, "C")
    atom(c, b, "C")
    atom(c, h, "H", LIGHT)
    bond(c, a, b, a=0.22, b=0.22)
    bond(c, a, h, "half", 0.24, 0.24)
    bond(c, h, b, "half", 0.24, 0.24)
    for p, s in ((a, -1), (b, 1)):
        bond(c, p, (p[0] + s * 0.75, p[1] + 0.3), a=0.22, b=0)
        bond(c, p, (p[0] + s * 0.65, p[1] - 0.6), "front", a=0.22, b=0)
    road(c, [(9.4, 1.4), (10.5, 4.3), (11.4, 2.4), (12.1, 3.9), (12.95, 1.2)], width=1.4)
    say(c, 11.95, 4.7, "C−H breaks here")
    c.arrow((12.1, 4.45), (12.1, 4.0), color="ink", width=0.8)
