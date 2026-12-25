"""B2, Chapter 4, fig:nad-two-lines. Absorbance at 340 nm against time in two boxes."""

from _b2_04 import ELECTRON, GREY, Plot, np, page, tint
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-problem-two-lines", size=(FULL, H), kind="graph",
        alt="Two lines over eight minutes. The line of box A starts at 0.62 and falls evenly to 0.31 in two minutes, then more and more slowly "
            "towards zero. The line of box B starts at 0.05, rises, and is flat at 0.36 from about six minutes on.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.4, 1.15, 12.4, 6.0), (0, 8), (0, 0.7))
    p.axes(range(9), [k / 10 for k in range(8)], "time in minutes", "absorbance at 340 nm", grid=True)
    for k in range(1, 9):
        p.upright(k, color=tint(GREY, 0.78), width=0.4, dash="solid")
    t = np.linspace(2, 8, 80)
    p.points([0, *t], [0.62, *(0.31 * np.exp(-(t - 2) / 2.0))], ELECTRON, 1.9)
    t = np.linspace(0, 8, 160)
    z = np.clip(t / 6.2, 0, 1)
    p.points(t, 0.05 + 0.31 * (1 - (1 - z) ** 2.6), "#B45309", 1.9)
    p.text(8.15, 0.36, r"\textbf{B}", "#B45309", "right")
    p.text(8.15, 0.02, r"\textbf{A}", ELECTRON, "right")
