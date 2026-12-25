"""O3, Chapter 10, fig:may-check-trace. Two model runs for the check."""

from _o3_10 import GREY, IN, OUT, math, model, page, plot, spot, words

from chb.figlib import FULL, figure

H = 2.7
RUNS = (("run 1", 0.50, IN, "solid"), ("run 2", 0.20, OUT, "dashed"))


@figure("o3-10-check-trace", size=(FULL, H), kind="graph",
        alt="Two falling curves of the colour against the time. A grey line marks 50 percent. Run 1 crosses it at 0.5 s, run 2 at 0.2 s.")
def two_runs(c):
    page(c, FULL, H)
    f = plot(c, (1.3, 1.25, 12.6, 5.75), (0, 1.5), (0, 100), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), (0, 25, 50, 75, 100), "time in s", "colour that is left, in percent")
    c.segment(spot(f, 0, 50), spot(f, 1.5, 50), color=GREY, width=0.9, dash="dashed")
    for name, half, ink, dash in RUNS:
        f.curve(lambda t, h=half: 100 * math.exp(-math.log(2) * t / h), 0, 1.5, color=ink, width=1.5, dash=dash)
    p = spot(f, 0.72, 100 * 2 ** (-0.72 / 0.5))
    words(c, p[0] + 0.15, p[1] + 0.25, "run 1", IN, "right")
    p = spot(f, 0.42, 100 * 2 ** (-0.42 / 0.2))
    words(c, p[0] - 0.55, p[1] - 0.35, "run 2", OUT, "left")
    model(c, 12.6, 5.4)
