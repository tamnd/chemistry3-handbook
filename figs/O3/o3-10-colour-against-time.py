"""O3, Chapter 10, fig:may-trace. A model of one run: the colour against the time, with its half-lives."""

from _o3_10 import GREY, IN, OUT, half_life, math, model, np, page, plot, spot, words

from chb.figlib import FULL, figure

H = 2.8
K = 5.3


@figure("o3-10-colour-against-time", size=(FULL, H), kind="graph",
        alt="A curve that falls from 100 percent of the colour to nearly nothing in one second, with small noise. Steps mark 50 percent after 0.13 s, 25 percent after 0.26 s and "
            "12.5 percent after 0.39 s.")
def trace(c):
    page(c, FULL, H)
    f = plot(c, (1.3, 1.25, 12.6, 6.0), (0, 1), (0, 100), (0, 0.2, 0.4, 0.6, 0.8, 1.0), (0, 25, 50, 75, 100), "time in s", "colour that is left, in percent")
    ts = np.linspace(0, 1, 320)
    noise = np.random.default_rng(10).normal(0, 1.3, len(ts))
    c.path(f.pts(ts, np.clip(100 * np.exp(-K * ts) + noise, 0, 104)), color=IN, width=0.9)
    f.curve(lambda t: 100 * math.exp(-K * t), 0, 1, color="ink", width=1.0)
    half = half_life(K)
    for n in (1, 2, 3):
        p, q = spot(f, n * half, 100 / 2 ** n), spot(f, n * half, 0)
        c.segment(spot(f, (n - 1) * half, 100 / 2 ** n), p, color=OUT, width=0.9, dash="dashed")
        c.segment(p, q, color=OUT, width=0.9, dash="dashed")
    p = spot(f, half, 50)
    words(c, p[0] + 0.2, p[1] + 0.15, f"half after {half:.2f} s", OUT, "right")
    p = spot(f, 2 * half, 25)
    words(c, p[0] + 0.2, p[1] + 0.2, f"a quarter after {2 * half:.2f} s", OUT, "right")
    words(c, 9.7, 4.6, r"$k_\mathrm{obs} = 5.3\ \mathrm{s^{-1}}$")
    model(c, 12.6, 5.6)
    words(c, 9.7, 4.1, "one run", GREY)
