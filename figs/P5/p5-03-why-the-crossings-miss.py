"""P5, Chapter 3, fig:rgd-deeper. One lopsided valley, a light and a heavy molecule in it, and the middle of their motion."""

from _p5_03 import FULL, SHAKE, TURN, Frame, figure, math, page, say, says

H = 2.5
A = 0.9


def valley(x):
    return (1 - math.exp(-A * x)) ** 2


def ends(e):
    r = math.sqrt(e)
    return -math.log(1 + r) / A, -math.log(1 - r) / A


@figure("p5-03-why-the-crossings-miss", size=(FULL, H), kind="graph",
        alt="A valley that is steep on the left and flat on the right. Two levels lie in it. The upper one, of the light molecule, reaches farther to the right, and the middle of its motion lies to the right of the lowest point. The lower one, of the heavy molecule, has its middle nearer to the lowest point.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (-1.0, 3.0), (0, 0.85), (1.2, 1.05, 9.0, 5.6))
    xs = [-0.72 + 0.02 * k for k in range(160)]
    keep = [(x, valley(x)) for x in xs if valley(x) <= 0.85 and x <= 2.8]
    f.curve(([x for x, _ in keep], [y for _, y in keep]), color="ink", width=1.6)
    c.arrow(f(-1.0, 0) - (0, 0.15), f(3.0, 0) + (0.2, -0.15), width=0.9)
    say(c, 9.2, 0.45, "distance of the atoms", pos="left", color="mutedtext")
    c.arrow(f(-1.0, 0) - (0, 0.15), f(-1.0, 0.85) + (0, 0.2), width=0.9)
    say(c, 0.4, 6.05, "energy", color="mutedtext")
    c.segment(f(0, 0) - (0, 0.15), f(0, 0.62), color="light", width=1.0)
    say(c, *(f(0, 0) - (0, 0.42)), r"$R_\mathrm{e}$", pos="center")
    for e, colour, name, dash in ((0.5, SHAKE, "light", "dashed"), (0.24, TURN, "heavy", "solid")):
        a, b = ends(e)
        c.segment(f(a, e), f(b, e), color=colour, width=1.8, dash=dash)
        m = (a + b) / 2
        c.circle(f(m, e), 0.1, fill=colour, color=colour)
        c.arrow(f(m, e) - (0, 0.12), f(m, 0) - (0, 0.1), color=colour, width=0.9, dash=dash)
        say(c, *(f(b, e) + (0.2, 0.0)), f"{name} molecule", color=colour, size="normalsize")
        say(c, *(f(b, e) + (0.2, -0.42)), "the dot is the middle of its motion", color="mutedtext", size="footnotesize")
    says(c, 13.2, 0.45, "drawn, much too large")
