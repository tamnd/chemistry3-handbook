"""Q1, Chapter 7, fig:gue-mix-two. The states 1 and 2 in one mixture, and its energy against the ratio. The moving figure starts here."""

from _q1_07 import FULL, GREY, INK, KINETIC, MINUS, PLUS, STEP, TOTAL, frame, math, np, page, psi, solve, text, walls

from chb.figlib import figure

H = 3.1
T = 0.5                                                            # the start of the slider, c2/c1
E = lambda t: (STEP[0, 0] + 2 * t * STEP[0, 1] + t * t * STEP[1, 1]) / (1 + t * t)
LOW, V = solve(STEP[:2, :2])
BEST = V[1, 0] / V[0, 0]
assert round(BEST, 4) == 0.2633 and round(E(BEST), 4) == 1.7765 and round(E(T), 3) == 1.921


@figure("q1-07-mix-two", size=(FULL, H), kind="graph",
        alt="Left: state 1, half as much of state 2 and their sum, a hill that leans far to the left. Right: the energy against the ratio of the shares from minus 1 to 1.5. It is 2 at the ratio zero, falls to its lowest "
            "place 1.78 at 0.26 and rises again. A dot stands at the ratio 0.5.")
def mix(c):
    page(c, FULL, H)
    f = frame(c, (0, 1), (-1, 2), (0.9, 0.9, 5.9, 6.9))
    n = 1 / math.sqrt(1 + T * T)
    xs = np.linspace(0, 1, 201)
    c.path([f(x, n * psi(1, x)) for x in xs], color=PLUS, width=1.1, dash="dashed")
    c.path([f(x, n * T * psi(2, x)) for x in xs], color=MINUS, width=1.1, dash="dash dot")
    c.path([f(x, n * (psi(1, x) + T * psi(2, x))) for x in xs], color=TOTAL, width=1.9)
    walls(c, 0.9, 5.9, 0.9, 6.9, floor=False)
    c.segment(f(0, 0), f(1, 0), color=INK, width=0.6)
    text(c, *f(0.48, 1.68), "the mixture", TOTAL, "right", gap=0)
    text(c, *f(0.63, 1.17), r"$c_1\psi_1$", PLUS, "right", gap=4)
    text(c, *f(0.72, -0.7), r"$c_2\psi_2$", MINUS)
    g = frame(c, (-1, 1.5), (1, 5), (7.7, 0.95, 12.6, 6.6))
    g.axes("c_2/c_1", "E/E_1", xticks=[-1, -0.5, 0, 0.5, 1, 1.5], yticks=[1, 2, 3, 4, 5], over=0.12)
    c.path([g(t, E(t)) for t in np.linspace(-1, 1.5, 201)], color=KINETIC, width=1.8)
    c.segment(g(-1, 2), g(1.5, 2), color=GREY, width=0.8, dash="dashed")
    c.point(g(T, E(T)), color=TOTAL, r=3.2)
    text(c, *g(0.35, 1.45), "lowest place", INK)
    c.point(g(BEST, E(BEST)), color=KINETIC, r=2.2)
