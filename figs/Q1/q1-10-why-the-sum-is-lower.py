"""Q1, Chapter 10, fig:ion-why-lower. From alpha to the two levels at 2 bohr."""

from _q1_10 import FULL, GREY, INK, ION, KINETIC, MINUS, PLUS, POTENTIAL, SQUARE, figure, frame, np, page, pair, proton, text, tint, upright, wave

H = 3.1
S, taa, tab, vaa, vab = ION.parts(2.0)
ALPHA, BETA = taa + vaa + 0.5, tab + vab + 0.5 * S
LOW, UP = (ALPHA + BETA) / (1 + S), (ALPHA - BETA) / (1 - S)
assert [round(v, 4) for v in (ALPHA, BETA, LOW, UP)] == [-0.4725, -0.4060, -0.5538, -0.1609]
assert round(ALPHA - LOW, 3) == 0.081 and round(UP - ALPHA, 3) == 0.312


@figure("q1-10-why-the-sum-is-lower", size=(FULL, H), kind="graph",
        alt="An energy scale in hartree. Left, a level at minus 0.4725 with one round atom and a proton beside it. Dashed lines lead to two levels on the right: one lower by 0.081 with the sum of two functions, one higher by 0.312 with the difference. A thin line marks the separate parts at minus 0.5.")
def why(c):
    page(c, FULL, H)
    f = frame(c, (0, 1), (-0.62, -0.10), (1.6, 0.4, 12.9, 6.9))
    upright(c, f, (-0.6, -0.5, -0.4, -0.3, -0.2), over=0.3)
    c.segment(f(0, -0.5), f(1, -0.5), color=GREY, width=0.7, dash="dashed")
    text(c, *f(0.01, -0.5), "atom and far proton", GREY, "below right", gap=3)
    x = (2.0, 5.3, 7.2, 10.0)
    y = {n: f(0, v)[1] for n, v in (("a", ALPHA), ("+", LOW), ("-", UP))}
    c.segment((x[0], y["a"]), (x[1], y["a"]), color=INK, width=2.2)
    for n in "+-":
        c.segment((x[2], y[n]), (x[3], y[n]), color=INK, width=2.2)
        c.segment((x[1], y["a"]), (x[2], y[n]), color=GREY, width=0.7, dash="dashed")
    c.segment((x[1], y["a"]), (x[3] + 0.2, y["a"]), color=GREY, width=0.5, dash="dotted")
    c.arrow((8.0, y["a"]), (8.0, y["-"]), color=KINETIC, width=1.0)
    c.arrow((8.0, y["a"]), (8.0, y["+"]), color=POTENTIAL, width=1.0)
    text(c, 8.05, (y["a"] + y["-"]) / 2, "up by 0.312", KINETIC, "right", gap=3)
    text(c, 8.05, (y["a"] + y["+"]) / 2 + 0.02, "down by 0.081", POTENTIAL, "right", gap=3, halo=True)
    c.label((x[0], y["a"]), r"\alpha = -0.4725", pos="above right", gap=3)
    c.circle((2.75, y["a"] + 1.55), 0.55, n=50, color=SQUARE, width=0.8, fill=tint(SQUARE, 0.8))
    proton(c, 2.75, y["a"] + 1.55, 0.1, None)
    proton(c, 2.75 + 1.4, y["a"] + 1.55, 0.1, None)
    xs = np.unique(np.concatenate([np.linspace(-3.6, 3.6, 121), [-1, 1, 0]]))
    for n, sign in (("+", 1), ("-", -1)):
        base = y[n] - (0.05 if n == "+" else 0.1)
        g = frame(c, (-3.6, 3.6), (0, 1), (10.3, base, 12.8, base + 1.75))
        c.segment(g(-3.6, 0), g(3.6, 0), color=INK, width=0.5)
        wave(c, [g(z, pair(z, 2.0, sign)) for z in xs], base, width=1.3)
        for s in (-1, 1):
            proton(c, *g(s, 0), 0.07)
    c.label((x[2], y["-"]), r"E_- = -0.1609", pos="above right", gap=3, color=MINUS)
    c.label((x[2], y["+"]), r"E_+ = -0.5538", pos="below right", gap=3, color=PLUS)
