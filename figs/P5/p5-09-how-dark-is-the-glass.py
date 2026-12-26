"""P5, Chapter 9, fig:cfl-how-dark. The absorbance and the part that passes, against the amount of beta-carotene."""

from _p5_09 import CAROTENE, FULL, Frame, W, axes, colour, curve, dye, figure, np, page, say, says, square

H = 2.85
PER = dye("beta_carotene").max() / 536.9 / 1000      # absorbance for one milligram in a litre and one centimetre


@figure("p5-09-how-dark-is-the-glass", size=(FULL, H), kind="graph",
        alt="Two graphs against the amount of beta-carotene from 0 to 12 mg in a litre. Left, the absorbance grows in a straight line and reaches 1 at 3.8 mg and 3 near 12 mg. Right, the part of the light that passes falls from 1 to 0.1 at 3.8 mg and is near zero at 12 mg. Four squares over the right graph go from white to a strong yellow-orange.")
def draw(c):
    page(c, FULL, H)
    m = np.linspace(0, 12, 200)
    one = 1 / PER
    for k in range(2):
        x = 0.95 + 6.5 * k
        f = Frame(c, (0, 12), (0, 3.2 if k == 0 else 1.05), (x, 1.45, x + 5.3, 5.3))
        axes(c, f, range(0, 13, 3), (0, 1, 2, 3) if k == 0 else (0, 0.5, 1), y="absorbance" if k == 0 else "part of the light that passes")
        curve(c, f, m, PER * m if k == 0 else 10 ** (-PER * m), CAROTENE, 1.7)
        h = 1 if k == 0 else 0.1
        c.segment(f(one, 0), f(one, h), width=0.7, dash="dashed")
        c.segment(f(0, h), f(one, h), width=0.7, dash="dashed")
        c.circle(f(one, h), 0.07, color="ink", fill="ink", width=0.5)
        say(c, *f(one + 0.4, h - 0.1 if k == 0 else 0.17), "3.8 mg/L")
    for v in (0, 1.5, 3.8, 9):
        square(c, f(v, 0)[0] + (-0.2 if v == 0 else 0), 6.35, colour(10 ** (-PER * v * dye("beta_carotene") / dye("beta_carotene").max())), 0.55)
    say(c, 0.95, 6.35, "squares: the light that you see", color="mutedtext")
    c.arrow((5.95, 6.35), (7.2, 6.35), color="mutedtext", width=0.6)
    say(c, 0.95, 0.5, "beta-carotene, mg in one litre", color="mutedtext")
    says(c, W - 0.3, 0.5, "computed from the measured top")
