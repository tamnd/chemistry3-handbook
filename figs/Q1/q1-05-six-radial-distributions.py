"""Q1, Chapter 5, fig:hat-six-radial-distributions. Six distributions on one scale of distance, each with its own height."""

from _q1_05 import A0, FULL, INK, KINETIC, NAME, POTENTIAL, SIX, SQUARE, frame, hills, mean, np, page, shell, text, under

from chb.figlib import figure

H = 3.6


@figure("q1-05-six-radial-distributions", size=(FULL, H), kind="graph",
        alt="Six graphs under each other with one axis of distance to 1500 picometres. Outer hills: 1s 53, 2s 277, 2p 212, 3s 692, 3p 635, 3d 476 picometres. Averages: 79, 318, 265, 714, 661 and 556 picometres. 2s has one small hill near the "
            "nucleus, 3s two, 3p one, and 1s, 2p and 3d have none.")
def six(c):
    page(c, FULL, H)
    row = 1.3
    for k, (n, l) in enumerate(SIX):
        y = 0.85 + row * (5 - k)
        g = lambda r, n=n, l=l: float(shell(n, l, r))
        top = max(hills(n, l), key=g)
        f = frame(c, (0, 1500), (0, g(top)), (1.0, y, 11.9, y + 0.98))
        rs = np.concatenate([np.linspace(0, 200, 90), np.linspace(203, 1500, 220)])
        under(c, f, g, 0, 1500, n=300)
        c.path([f(r, g(r)) for r in rs], color=SQUARE, width=1.5)
        c.segment(f(0, 0), f(1500, 0), color=INK, width=0.6)
        c.segment(f(top, 0), f(top, g(top)), color=KINETIC, width=1.2)
        m = mean(n, l)
        assert abs(m - A0 / 2 * (3 * n * n - l * (l + 1))) < 0.3
        x0, y0 = f(m, 0)
        c.path([(x0, y0), (x0 - 0.11, y0 - 0.19), (x0 + 0.11, y0 - 0.19)], closed=True, color=None, fill=POTENTIAL)
        text(c, 0.55, y + 0.4, NAME[n, l], INK, size="normalsize")
        text(c, *f(1500, g(top) * 0.8), f"hill {top:.0f} pm", KINETIC, "left", gap=0)
        text(c, *f(1500, g(top) * 0.4), f"average {m:.0f} pm", POTENTIAL, "left", gap=0)
    for t in range(0, 1501, 250):
        x = 1.0 + 10.9 * t / 1500
        c.segment((x, 0.85), (x, 0.62), color=INK, width=0.5)
        text(c, x, 0.36, str(t), INK, gap=0)
    text(c, 12.15, 0.36, "$r$ (pm)", INK, "right", gap=6)
