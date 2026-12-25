"""P5, Chapter 3, fig:rgd-two-factors. Carbon monoxide at 100 K: the directions, the factor of the energy, and their product."""

from _p5_03 import CO_B, FULL, GREY, SHAKE, TURN, Frame, base, figure, heat, math, page, say, says

H = 2.45
N = range(14)
WAYS = [2 * j + 1 for j in N]
FEW = [math.exp(-CO_B * j * (j + 1) / heat(100.0)) for j in N]
BOTH = [a * b for a, b in zip(WAYS, FEW)]
assert max(N, key=BOTH.__getitem__) == 4 and round(BOTH[4], 2) == 5.18


@figure("p5-03-two-factors-one-hill", size=(FULL, H), kind="graph",
        alt="Three small graphs against J from 0 to 13 for carbon monoxide at 100 kelvin. The number of directions grows in a straight line from 1 to 27. The factor of the energy falls from 1 to nearly nothing. Their product is a hill with its top, 5.2, at J = 4.")
def draw(c):
    page(c, FULL, H)
    for k, (title, line, vals, top, colour) in enumerate((("directions", "$2J+1$", WAYS, 30, GREY), ("share for each", r"$\mathrm{e}^{-hc\tilde BJ(J+1)/kT}$", FEW, 1.1, SHAKE),
                                                          ("the crowd", "the product", BOTH, 5.9, TURN))):
        x0 = 0.75 + 4.5 * k
        f = Frame(c, (-0.7, 13.7), (0, top), (x0, 1.35, x0 + 3.15, 4.35))
        base(c, f, "$J$", (0, 5, 10), over=0.2)
        c.segment(f(-0.7, 0), f(-0.7, top), width=0.8)
        for t in ((0, 10, 20, 30), (0, 0.5, 1), (0, 2, 4))[k]:
            c.tick(f(-0.7, t), (1, 0))
            say(c, x0 - 0.12, f(0, t)[1], f"{t:g}", pos="left", size="footnotesize")
        for j in N:
            c.segment(f(j, 0), f(j, vals[j]), color=colour, width=3.4)
        say(c, x0 + 1.55, 5.65, title, pos="center", size="normalsize")
        say(c, x0 + 1.55, 5.05, line, pos="center", color="mutedtext")
        if k < 2:
            say(c, x0 + 3.62, 2.9, "×" if k == 0 else "=", pos="center", size="Large")
        else:
            say(c, *(f(4, vals[4]) + (0, 0.2)), "$J = 4$", pos="center", color=TURN)
    says(c, 0.1, 0.3, "calculated for carbon monoxide at 100 K", pos="right")
