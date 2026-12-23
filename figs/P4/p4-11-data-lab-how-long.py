"""P4, Chapter 11, fig:hel-data-lab-how-long. Mean rates of real runs, and the constant from the wrong way and the right way."""

from _p4_11 import BACK, FORWARD, FULL, HIDDEN, dots, frame, np, page

from chb.figlib import figure

S = (11.2, 22.3, 35.2, 52.5, 64.3)
FIRST = np.array((0.83, 1.40, 1.76, 1.99, 2.33)) * 10            # µmol/L per min, 6 s
LAST = np.array((6.51, 11.58, 15.35, 18.62, 21.38))              # 60 s
TIMES = (6, 12, 24, 48, 60)
AS_IF, RIGHT = (35, 36, 40, 49, 55), (33, 32, 32, 30, 29)
law = lambda v, k: lambda s: v * s / (k + s)
assert max(abs(law(35.0, 35)(np.array(S)) / FIRST - 1)) < 0.07 and max(abs(law(39.1, 55)(np.array(S)) / LAST - 1)) < 0.04


@figure("p4-11-data-lab-how-long", size=(FULL, 2.75), kind="graph",
        alt="Left, the mean rate against S for the first 6 and the first 60 seconds, five points each with a curve. The points of 60 seconds are lower, "
            "and most so on the left. Right, the constant against the time: from the wrong way it goes from 35 up to 55, and from the right way it "
            "stays near 31.")
def two(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 70), (0, 25), (1.2, 1.05, 4.9, 5.7))
    f.axes("[\\mathrm{S}]_0", "[\\mathrm{P}]/t", "µmol/L", "µmol/(L\\,min)", xticks=(0, 20, 40, 60), yticks=(0, 10, 20), over=0.25)
    for ys, v, k, colour, words, y in ((FIRST, 35.0, 35, FORWARD, "6 s", 21.6), (LAST, 39.1, 55, BACK, "60 s", 13.2)):
        f.curve(law(v, k), 0, 70, color=colour)
        dots(c, f, S, ys, colour, 1.9)
        c.text(f(47 if k == 35 else 40, y), words, pos="center", color=colour)
    g = frame(c, (0, 60), (0, 60), (8.4, 1.05, 11.9, 5.7))
    g.axes("t", "K_\\mathrm{M}", "s", "µmol/L", xticks=(0, 20, 40, 60), yticks=(0, 20, 40, 60), over=0.25)
    for ys, colour in ((AS_IF, BACK), (RIGHT, HIDDEN)):
        c.path([g(t, y) for t, y in zip(TIMES, ys, strict=True)], color=colour, width=1.0)
        dots(c, g, TIMES, ys, colour, 1.9)
    c.text(g(22, 50), "as if initial", pos="center", gap=0, color=BACK)
    c.text(g(30, 24), "S counted as it falls", pos="center", gap=0, color=HIDDEN)
