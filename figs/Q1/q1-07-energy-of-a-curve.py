"""Q1, Chapter 7, fig:gue-energy-of-a-curve. The two areas behind the energy of a tent."""

from _q1_07 import FULL, INK, KINETIC, PLUS, SQUARE, area, energy, frame, math, np, page, tent, text, under

from chb.figlib import figure

H = 3.1
LOW, STEEP = 1 / 3, 4.0
assert abs(STEEP / LOW / math.pi ** 2 - energy(tent)) < 1e-9 and round(energy(tent), 3) == 1.216


@figure("q1-07-energy-of-a-curve", size=(FULL, H), kind="graph",
        alt="Four graphs over a box of the length 1. Top left: a tent with the height 1. Below it: the square of its height, a pointed hill with the area one third. Top right: its slope, plus 2 and then minus 2. "
            "Below: the square of the slope, a flat line at 4 with the area 4.")
def curve(c):
    page(c, FULL, H)
    ax = dict(xticks=[0, 0.5, 1], over=0.15)
    f = frame(c, (0, 1), (0, 1), (1.0, 4.75, 5.4, 6.8))
    f.axes("", r"\phi", yticks=[0, 1], **ax)
    c.path([f(0, 0), f(0.5, 1), f(1, 0)], color=PLUS, width=1.8)
    g = frame(c, (0, 1), (0, 1), (1.0, 0.95, 5.4, 3.0))
    g.axes("x", r"\phi^2", yticks=[0, 1], **ax)
    under(c, g, lambda x: tent(x) ** 2, 0, 1, SQUARE)
    c.path([g(x, tent(x) ** 2) for x in np.linspace(0, 1, 121)], color=SQUARE, width=1.5)
    text(c, *g(0.5, 0.2), "area $\\frac{1}{3}$", INK)
    s = frame(c, (0, 1), (-2.4, 2.4), (7.6, 4.75, 12.0, 6.8))
    s.axes("", r"\phi'", yticks=[-2, 0, 2], xat=0, xticks=[], over=0.15)
    c.segment(s(0, 2), s(0.5, 2), color=KINETIC, width=1.8)
    c.segment(s(0.5, -2), s(1, -2), color=KINETIC, width=1.8, dash="dashed")
    text(c, *s(0.25, 2), "up", INK, "below", gap=3)
    text(c, *s(0.75, -2), "down", INK, "above", gap=3)
    t = frame(c, (0, 1), (0, 5), (7.6, 0.95, 12.0, 3.0))
    t.axes("x", r"\phi'^2", yticks=[0, 4], **ax)
    area(c, t, [(0, 0), (0, 4), (1, 4), (1, 0)], KINETIC, 0.82)
    c.segment(t(0, 4), t(1, 4), color=KINETIC, width=1.5)
    text(c, *t(0.5, 2), "area 4", INK)
    c.arrow((3.2, 4.05), (3.2, 3.55), color=INK)
    text(c, 3.35, 3.8, "square it", INK, "right", gap=2)
    c.arrow((9.8, 4.4), (9.8, 3.55), color=INK)
    text(c, 9.95, 3.95, "square it", INK, "right", gap=2)
    c.arrow((5.75, 5.8), (6.65, 5.8), color=INK)
    text(c, 6.2, 5.85, "slope", INK, "above", gap=3)
