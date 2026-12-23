"""Q1, Chapter 9, fig:nud-error-moves. Wrong: the first order with the new cloud. Right: the first order with the old one."""

from _q1_09 import COUPLING, E1, FULL, GAP, GREY, INK, KINETIC, SQUARE, TE, cards, frame, line, math, page, psi, text, under, walls

from chb.figlib import figure

H = 3.2
SHOW = 0.2
N = 1 / math.sqrt(1 + SHOW * SHOW)
old = lambda x: psi(1, x) ** 2
new = lambda x: (N * (psi(1, x) + SHOW * psi(2, x))) ** 2
assert round(E1 + 0.1, 3) == 0.476 and round(1000 * COUPLING ** 2 / GAP, 2) == 1.15 and round(TE[0], 5) == round(E1 + 0.1 - COUPLING ** 2 / GAP, 5)


def box(c, x0, wide, y0, high):
    walls(c, x0, x0 + wide, y0, y0 + high, 0.12, floor=False)
    c.path([(x0, y0), (x0 + wide, y0), (x0 + wide, y0 + 0.4)], closed=True, color=KINETIC, width=0.8, fill="#F3D3DA")
    f = frame(c, (0, 1), (0, 2.8), (x0, y0 + 0.4, x0 + wide, y0 + high - 0.1))
    c.segment(f(0, 0), f(1, 0), color=INK, width=0.5)
    return f


@figure("q1-09-error-first-order-moves-the-cloud", size=(FULL, H), kind="graph",
        alt="Two cards. The left one is crossed out: a tilted box with a cloud that leans to the low side, and under it the energy of the first order, 0.4760 eV. The right one has two boxes: with the first order the old cloud in the middle and 0.4760 eV, and with the second order the cloud that leans and 1.15 meV less.")
def moves(c):
    page(c, FULL, H)
    a, b = cards(c, H, 0.35)
    f = box(c, a + 1.5, 3.2, 2.2, 4.0)
    under(c, f, new, 0, 1, SQUARE, 0.78)
    line(c, f, new, 0, 1, SQUARE, 1.9)
    text(c, a + 3.09, 1.5, "first order: 0.4760 eV", INK)
    text(c, a + 3.09, 0.9, "with the new cloud", INK)
    c.segment((a + 0.35, 0.6), (a + 5.85, 6.9), color=KINETIC, width=1.6)
    for x0, g, one, two in ((b + 0.45, old, "first order:", "0.4760 eV"), (b + 3.5, new, "second order:", "1.15 meV less")):
        f = box(c, x0, 2.25, 2.2, 4.0)
        under(c, f, g, 0, 1, SQUARE, 0.78)
        if g is new:
            line(c, f, old, 0, 1, GREY, 1.1, "dashed")
        line(c, f, g, 0, 1, SQUARE, 1.9)
        text(c, x0 + 1.12, 1.5, one, INK)
        text(c, x0 + 1.12, 0.9, two, INK)
