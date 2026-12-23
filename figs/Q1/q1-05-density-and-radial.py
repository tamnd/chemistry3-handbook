"""Q1, Chapter 5, fig:hat-density-and-radial. The density and the radial distribution of 1s, each with its unit."""

from _q1_05 import A0, FULL, INK, SQUARE, density, frame, np, page, shell, text, under

from chb.figlib import figure

H = 2.6
_r = np.arange(0.05, 400, 0.1)
assert abs(_r[int(np.argmax(shell(1, 0, _r)))] - A0) < 0.1 and round(1e9 * float(density(0))) == 2148


@figure("q1-05-density-and-radial", size=(FULL, H), kind="graph",
        alt="Two graphs against the distance from 0 to 250 picometres. Left, the density: 2148 per cubic nanometre at the nucleus, falling at once and close to zero at 200 picometres. Right, the radial distribution: zero at the nucleus, a "
            "hill of 10.2 per nanometre at 53 picometres, then a tail.")
def two(c):
    page(c, FULL, H)
    for k in (0, 1):
        x = 1.25 + 6.45 * k
        f = frame(c, (0, 250), (0, 2300 if k == 0 else 11.5), (x, 0.95, x + 4.75, 5.4))
        f.axes("r" if k else "", r"\psi^2" if k == 0 else "P", "pm", "nm^{-3}" if k == 0 else "nm^{-1}", xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 1000, 2000) if k == 0 else (0, 5, 10), over=(0.2, 0.3))
        g = (lambda r: 1e9 * float(density(r))) if k == 0 else (lambda r: 1e3 * float(shell(1, 0, r)))
        under(c, f, g, 0, 250)
        c.path([f(r, g(r)) for r in np.linspace(0, 250, 200)], color=SQUARE, width=1.9)
        if k:
            c.segment(f(A0, 0), f(A0, g(A0)), color=INK, width=0.8, dash="dashed")
            text(c, *f(68, 10.4), "53 pm", INK, "right", gap=0)
        text(c, *f(105, 1700 if k == 0 else 8.3), "one over a volume" if k == 0 else "one over a length", INK, "right", gap=0)
