"""Q1, Chapter 5, fig:hat-real-and-turning-p. Two functions that turn around z, their equal squares, and the sum of the two functions."""

from _q1_05 import FULL, INK, KINETIC, axes3, math, np, page, shape, spot, text

from chb.figlib import figure

H = 2.35
VIEW = (25, 24)
K = 1.5


@figure("q1-05-real-and-turning-p", size=(FULL, H), kind="orbital",
        alt="Left, a purple ring around the z axis with a red arrow around it that runs to the left. After a plus sign the same ring with an arrow that runs to the right. After an equals sign the two balls of p along x, one blue with "
            "a plus and one orange with a minus.")
def add(c):
    page(c, FULL, H)
    y0 = 3.3
    for x0, way, words in ((2.2, 1, r"$\sin\theta\,\mathrm{e}^{\mathrm{i}\varphi}$"), (6.7, -1, r"$\sin\theta\,\mathrm{e}^{-\mathrm{i}\varphi}$")):
        hidden = shape(c, (x0, y0), K, "ring", view=VIEW)
        axes3(c, (x0, y0), K, 1.25, view=VIEW, hidden=hidden)
        turn = [spot((1.15 * math.cos(t), 1.15 * math.sin(t), 0), (x0, y0), K, VIEW) for t in np.radians(np.linspace(-62, 100, 60))[::way]]
        c.path(turn, color=KINETIC, width=1.7, arrow="->")
        text(c, x0, 0.75, words, INK, size="small")
        text(c, x0, 0.25, "turns to the left" if way > 0 else "turns to the right", INK)
    hidden = shape(c, (11.3, y0), 1.7, "px", view=VIEW)
    axes3(c, (11.3, y0), 1.7, 1.12, view=VIEW, hidden=hidden, longer=1.7)
    text(c, 11.3, 0.75, r"$2\sin\theta\cos\varphi$", INK, size="small")
    text(c, 11.3, 0.25, "stands", INK)
    text(c, 4.45, y0, "+", INK, size="large")
    text(c, 9.05, y0, "=", INK, size="large")
