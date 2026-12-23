"""Q1, Chapter 9, fig:nud-pull. The function of hydrogen along z in a field, the dipole and the energy. The moving figure starts here."""

from _q1_09 import FULL, GREY, INK, PLUS, SQUARE, TOTAL, W, frame, line, math, page, text

from chb.figlib import figure

H = 2.6
F = 0.03
new = lambda z: (1 - F * z * (1 + abs(z) / 2)) * math.exp(-abs(z))
assert round(4.5 * F, 3) == 0.135 and round(2.25 * F * F, 4) == 0.0020


@figure("q1-09-pull-the-cloud", size=(FULL, H), kind="graph",
        alt="Three graphs. Left, the function of hydrogen along z: a sharp tip at the nucleus, and in the field the left side is higher and the right side is lower than before. Middle, the dipole against the field, a straight line from zero. "
            "Right, the energy against the field, half a parabola that goes down. Dots mark the field 0.03.")
def pull(c):
    page(c, FULL, H)
    f = frame(c, (-5, 5), (0, 1.1), (0.3, 1.2, 4.7, 5.6))
    line(c, f, lambda z: math.exp(-abs(z)), -5, 5, GREY, 1.3, "dashed", 400)
    line(c, f, new, -5, 5, PLUS, 1.9, "solid", 400)
    c.segment(f(-5, 0), f(5, 0), color=INK, width=0.6)
    c.circle(f(0, 0), 0.08, n=24, color=None, fill=INK)
    text(c, *f(0, 0), "nucleus", INK, "below", gap=5)
    text(c, *f(-3.1, 0.3), "in the field", PLUS, "above", gap=0)
    text(c, *f(1.35, 0.32), "before", GREY, "above right", gap=0)
    g = frame(c, (0, 0.05), (0, 0.25), (6.0, 1.2, 8.55, 5.6))
    g.axes("F", r"\mu/ea_0", xticks=[0, 0.05], yticks=[0, 0.1, 0.2], over=0.2)
    line(c, g, lambda x: 4.5 * x, 0, 0.05, SQUARE, 1.9)
    c.point(g(F, 4.5 * F), color=SQUARE, r=2.8)
    h = frame(c, (0, 0.05), (-6.5, 0), (10.35, 1.2, W - 0.7, 5.6))
    h.axes("F", r"10^3\,\Delta E/E_\mathrm{h}", xticks=[0, 0.05], yticks=[-6, -4, -2, 0], over=0.2)
    line(c, h, lambda x: -2250 * x * x, 0, 0.05, TOTAL, 1.9)
    c.point(h(F, -2250 * F * F), color=TOTAL, r=2.8)
