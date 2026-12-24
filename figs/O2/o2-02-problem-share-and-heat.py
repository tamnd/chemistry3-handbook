"""O2, Chapter 2, fig:add-problem-heat. The share of methanal with C=O in a thin solution at five temperatures, from the law of Winkelman and
co-workers (2002), K = exp(3769/T - 5.494)."""

from _o2_02 import CENTRE, FULL, figure, math, page, share

H = 3.0


@figure("o2-02-problem-share-and-heat", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph with five points that go up and bend upward. The share of methanal with C=O is 0.063 % at 20 °C, 0.079 % at 25 °C, 0.144 % at 40 °C, 0.209 % at 50 °C and 0.296 % at 60 °C.")
def heat(c):
    page(c, FULL, H)
    x = lambda t: 1.7 + (t - 15) * 0.232
    y = lambda s: 1.25 + s * 19.0
    for s in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
        c.segment((1.7, y(s)), (13.2, y(s)), color="light", width=0.6)
        c.text((1.6, y(s)), f"${s:.2f}$", pos="left", gap=0, size="footnotesize")
    c.text((1.6, y(0)), "$0$", pos="left", gap=0, size="footnotesize")
    for t in range(15, 65, 5):
        c.segment((x(t), y(0)), (x(t), y(0) - 0.1), width=0.5)
        if t % 10 == 0:
            c.text((x(t), y(0) - 0.32), f"${t}$", size="footnotesize")
            c.segment((x(t), y(0)), (x(t), y(0.3)), color="light", width=0.6)
    c.arrow((1.7, y(0)), (13.3, y(0)), width=0.6)
    c.arrow((1.7, y(0)), (1.7, y(0.325)), width=0.6)
    share = lambda t: 100 / (1 + math.exp(3769 / (t + 273.15) - 5.494))
    c.path([(x(t / 2), y(share(t / 2))) for t in range(38, 123)], color=CENTRE, width=1.0, dash="dashed")
    for t in (20, 25, 40, 50, 60):
        c.circle((x(t), y(share(t))), 0.1, color="ink", width=0.7, fill=CENTRE)
    c.text((7.45, 0.3), r"\strut temperature, °C")
    c.text((0.3, y(0.15)), r"\rotatebox{90}{share with C=O, \%}")
