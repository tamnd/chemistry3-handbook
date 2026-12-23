"""Q1, Chapter 9, fig:nud-add-a-bump. The lowest level against the height of a bump in the middle tenth: first order and right answer.
The moving figure starts here."""

from _q1_09 import E1, FULL, INK, KINETIC, PLUS, SQUARE, TOTAL, W, area, frame, line, mixture, np, page, psi, share, solve, text, under, walls

from chb.figlib import figure

H = 3.0
START = 1.0
S = share(1, 1, 0.45, 0.55)
rise = lambda h: solve(lambda i, j: h * share(i, j, 0.45, 0.55), 160)[0][0] - E1
assert round(S, 3) == 0.198 and round(rise(0.5), 4) in (0.0947, 0.0948) and round(rise(2), 2) == 0.33 and round(2 * S, 2) == 0.40 and round(rise(-1), 3) == -0.218


@figure("q1-09-add-a-bump", size=(FULL, H), kind="graph",
        alt="Left: a box with a bump of 1 eV in its middle tenth, the cloud of the flat box in grey and the new cloud, which has a small dent over the bump. Right: the change of the lowest level against the height of the bump from "
            "-1 to 2 eV. The straight line of the first order touches the curve of the right answer at zero, and the curve lies under it on both sides.")
def bump(c):
    page(c, FULL, H)
    b = frame(c, (0, 1), (0, 2.6), (0.6, 1.2, 4.6, 6.2))
    walls(c, 0.6, 4.6, 1.2, 6.4)
    new = mixture(solve(lambda i, j: START * share(i, j, 0.45, 0.55), 80)[1][:, 0])
    area(c, b, [(0.45, 0), (0.55, 0), (0.55, 1.1), (0.45, 1.1)], KINETIC, 0.6)
    c.path([b(0.45, 0), b(0.45, 1.1), b(0.55, 1.1), b(0.55, 0)], color=KINETIC, width=1.4)
    under(c, b, lambda x: new(x) ** 2, 0, 1, SQUARE, 0.88)
    line(c, b, lambda x: psi(1, x) ** 2, 0, 1, "#94A3B8", 1.2, "dashed")
    line(c, b, lambda x: new(x) ** 2, 0, 1, SQUARE, 1.8)
    text(c, *b(0.5, 0), "bump of 1 eV", KINETIC, "below", gap=5)
    text(c, *b(0.5, 2.08), "cloud before", INK, "above", gap=3)
    f = frame(c, (-1, 2), (-0.3, 0.45), (6.6, 1.2, W - 0.95, 6.0))
    f.axes("h", r"\Delta E", "eV", "eV", xticks=[-1, 0, 1, 2], yticks=[-0.2, 0, 0.2, 0.4], over=0.2)
    c.segment(f(-1, -S), f(2, 2 * S), color=PLUS, width=1.5, dash="dashed")
    hs = np.linspace(-1, 2, 31)
    c.path([f(h, rise(h)) for h in hs], color=TOTAL, width=1.9)
    c.point(f(1, S), color=PLUS, r=2.6)
    c.point(f(1, rise(1)), color=TOTAL, r=2.6)
    text(c, *f(1.15, 0.25), "first order", PLUS, "above left", gap=3)
    text(c, *f(1.35, 0.235), "right answer", TOTAL, "below right", gap=4)
