"""Q1, Chapter 3, fig:ope-momentum-of-hydrogen. The chance of each momentum of the electron in hydrogen, 32 p^2/(pi (1 + p^2)^4), p in hbar/a0."""

from _q1_03 import INK, KINETIC, W90, frame, math, np, page, text, under

from chb.figlib import figure

H = 2.35
W = lambda p: 32 * p * p / (math.pi * (1 + p * p) ** 4)
grid = np.linspace(0, 60, 600001)
v = W(grid) * 1e-4
assert abs(v.sum() - 1) < 1e-4 and f"{v[grid <= 1].sum():.2f}" == "0.71" and f"{v[grid <= 2].sum():.2f}" == "0.97"
assert abs((v * grid ** 2).sum() - 1) < 1e-3 and abs(grid[v.argmax()] - 3 ** -0.5) < 1e-3


@figure("q1-03-momentum-of-hydrogen", size=(W90, H), kind="graph",
        alt="A curve that starts at zero, rises to a top at 0.58 and falls in a long tail that nearly reaches zero at 3. The area up to the momentum one is filled darker and marked 71 percent.")
def momentum(c):
    page(c, W90, H)
    f = frame(c, (0, 3.2), (0, 1.2), (0.9, 1.25, 11.0, 5.3))
    f.axes("p", "", "", "", xticks=(0, 0.58, 1, 2, 3), yticks=(), over=0.3)
    under(c, f, W, 0, 1, KINETIC, 0.65)
    under(c, f, W, 1, 3.2, KINETIC, 0.9)
    f.curve(W, 0, 3.2, color=KINETIC, width=1.9)
    c.segment(f(1, 0), f(1, 1.12), color=INK, width=1.1, dash="dashed")
    text(c, f(0.68, 0)[0], f(0, 0.42)[1], "71 percent", INK)
    text(c, f(1, 0)[0] + 0.15, f(0, 1.1)[1], r"Bohr's momentum: $2.19\times10^6$ m/s", INK, "right", gap=0)
    text(c, f(2.0, 0)[0], f(0, 0.42)[1], "a long tail to high speeds", KINETIC)
    text(c, 1.1, 5.65, "chance of each momentum", KINETIC, "right", gap=0)
    text(c, 6.0, 0.35, r"momentum in $\hbar/a_0$", INK)
