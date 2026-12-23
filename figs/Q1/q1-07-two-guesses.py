"""Q1, Chapter 7, fig:gue-two-guesses. A guess with a good energy that leans, and one with a bad energy that stays in the middle."""

from _q1_07 import FULL, GREY, INK, KINETIC, PLUS, frame, math, np, page, psi, text, walls

from chb.figlib import figure

H = 2.8
A = lambda x: (psi(1, x) + 0.1 * psi(2, x)) / math.sqrt(1.01)
B = lambda x: (psi(1, x) + 0.05 * psi(10, x)) / math.sqrt(1.0025)
XS = np.linspace(0, 0.5, 20001)
LEFT = [float(np.trapezoid([g(x) ** 2 for x in XS], XS)) for g in (A, B)]
E = (1 + 0.04) / 1.01, (1 + 0.25) / 1.0025
assert [round(v, 3) for v in LEFT] == [0.584, 0.506] and [round(e, 3) for e in E] == [1.030, 1.247]


@figure("q1-07-two-guesses", size=(FULL, H), kind="graph",
        alt="Two boxes, each with the right function dashed. Guess A is smooth and leans to the left: energy 1.030, on the left in 58 percent. Guess B follows the right function with small ripples: energy 1.247, on the left "
            "in 51 percent.")
def guesses(c):
    page(c, FULL, H)
    xs = np.linspace(0, 1, 401)
    for i, (name, g, col) in enumerate((("A", A, PLUS), ("B", B, KINETIC))):
        x0 = 0.6 + i * 6.7
        f = frame(c, (0, 1), (0, 1.6), (x0, 1.75, x0 + 5.6, 6.3))
        c.path([f(x, g(x)) for x in xs], color=col, width=1.7)
        c.path([f(x, psi(1, x)) for x in xs], color=GREY, width=1.2, dash="dashed")
        walls(c, x0, x0 + 5.6, 1.75, 6.5)
        c.segment(f(0.5, 0), f(0.5, 1.5), color=GREY, width=0.6, dash="dotted")
        text(c, x0 + 0.35, 6.1, name, col)
        text(c, *f(0.25, 0.35), f"{100 * LEFT[i]:.0f}\\%", INK)
        text(c, *f(0.75, 0.35), f"{100 - 100 * LEFT[i]:.0f}\\%", INK)
        text(c, x0 + 2.8, 1.15, f"energy {E[i]:.3f} $E_1$", INK)
        text(c, x0 + 2.8, 0.55, ("good energy, wrong place", "bad energy, right place")[i], INK)
