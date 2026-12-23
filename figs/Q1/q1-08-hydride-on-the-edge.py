"""Q1, Chapter 8, fig:hli-hydride-on-the-edge. The ion of hydrogen with two electrons: four functions around the line of the atom."""

from _q1_08 import HYDRIDE, INK, NEAR, TOTAL, area, frame, level, page, text, upright

from chb.figlib import figure

H = 2.9
WORDS = ("best size", "in and out", "the distance", "50 terms")


@figure("q1-08-hydride-on-the-edge", size=(NEAR, H), kind="graph",
        alt="An axis of energy from minus 0.54 to minus 0.46 hartree. A dashed line across at minus 0.5 is a hydrogen atom with a free electron. The function with the best size, minus 0.4727, lies above it. "
            "Below it lie in and out, minus 0.5133, the distance, minus 0.5088, and 50 terms, minus 0.5277.")
def edge(c):
    page(c, NEAR, H)
    f = frame(c, (0, 10), (-0.54, -0.46), (1.55, 0.35, 12.5, 6.35))
    area(c, f, [(0, -0.54), (10, -0.54), (10, -0.5), (0, -0.5)], TOTAL, 0.93)
    upright(c, f, (-0.54, -0.52, -0.5, -0.48, -0.46), unit=r"E_\mathrm{h}", form="{:.2f}")
    c.path([f(0, -0.5), f(10, -0.5)], color=TOTAL, width=1.2, dash="dashed")
    text(c, *f(9.9, -0.5), "hydrogen atom and a free electron", INK, "above left", gap=4)
    text(c, *f(0.1, -0.54), "below the line: an ion", INK, "above right", gap=4)
    for i, (e, words) in enumerate(zip(HYDRIDE, WORDS)):
        x = 1.35 + 2.4 * i
        level(c, f(x - 1.0, 0)[0], f(x + 1.0, 0)[0], f(0, e)[1])
        text(c, *f(x, e), f"{words}", INK, "above", gap=4)
        text(c, *f(x, e), f"${e:.4f}$", INK, "below", gap=4)
