"""Q1, Chapter 7, fig:gue-width. A bell beside the right function, and its two costs against the exponent. The moving figure starts here."""

from _q1_07 import BEST, FULL, GREY, INK, KINETIC, PLUS, POTENTIAL, TOTAL, bell, frame, motion, np, page, pull, right, text

from chb.figlib import figure

H = 3.5
G = 0.6                                                            # the start of the slider
E = motion(G) + pull(G)
assert round(motion(G), 3) == 0.9 and round(pull(G), 3) == -1.236 and round(E, 3) == -0.336 and round(BEST, 3) == 0.283


@figure("q1-07-width-of-the-bell", size=(FULL, H), kind="graph",
        alt="Above: a narrow bell with the exponent 0.6 beside the right function, which has a sharp tip and longer tails. Below, against the exponent: the energy of motion rises as a straight line, the energy of the pull "
            "falls like a root, and their sum has its lowest place at 0.283. Dots mark the exponent 0.6.")
def width(c):
    page(c, FULL, H)
    f = frame(c, (-4, 4), (0, 0.62), (2.2, 6.1, 9.8, 8.5))
    xs = np.linspace(-4, 4, 401)
    c.path([f(x, right(x)) for x in xs], color=GREY, width=1.3, dash="dashed")
    c.path([f(x, bell(G)(x)) for x in xs], color=PLUS, width=1.8)
    c.segment(f(-4.1, 0), f(4.1, 0), color=INK, width=0.5)
    c.circle(f(0, 0), 0.08, color=None, fill=INK)
    text(c, *f(0, 0), "nucleus", INK, "below", gap=4)
    text(c, *f(0.75, 0.42), "the bell, $g = 0.6$", PLUS, "right", gap=2)
    text(c, *f(2.0, 0.1), "the right function", INK, "above right", gap=2)
    g = frame(c, (0, 1.5), (-1.5, 1.5), (1.5, 0.95, 10.4, 5.0))
    g.axes("g", r"E/E_\mathrm{h}", xticks=[0, 0.5, 1, 1.5], yticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], over=0.2)
    us = np.linspace(0, 1.5, 301)
    for h, col, dash in ((motion, KINETIC, "dash dot"), (pull, POTENTIAL, "dashed"), (lambda u: motion(u) + pull(u), TOTAL, "solid")):
        c.path([g(u, h(u)) for u in us if abs(h(u)) <= 1.5], color=col, width=1.7, dash=dash)
        c.point(g(G, h(G)), color=col, r=2.6)
    c.helper(g(G, pull(G)), g(G, motion(G)))
    text(c, *g(0.66, 1.25), "motion", KINETIC, "left", gap=4)
    text(c, *g(1.02, -1.28), "pull", POTENTIAL, "left", gap=12)
    text(c, *g(1.18, 0.02), "sum", TOTAL, "above left", gap=3)
    c.segment(g(0, -0.5), g(1.5, -0.5), color=GREY, width=0.8)
    text(c, *g(1.5, -0.5), "the right energy", INK, "right", gap=2)
