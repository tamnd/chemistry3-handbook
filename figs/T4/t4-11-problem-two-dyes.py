"""T4, Chapter 11, fig:btx-problem-two-dyes. Bands of two invented dyes."""

from _t4_11 import figure, math, page, plot, words

H, W = 3.0, 4.92


@figure("t4-11-problem-two-dyes", size=(W, H), kind="spectrum", aspect="auto",
        alt="Light taken in against wavelength from 400 to 700 nanometres. The curve of dye 1 has its top at 440, the curve of dye 2 at 600. Between 510 and 530 both are low.")
def draw(c):
    page(c, W, H)
    at = plot(c, (1.5, 1.45, 11.7, 6.7), (400, 700), (0, 1), xticks=range(400, 701, 50), yticks=(), xlabel="wavelength in nm", ylabel="light taken in")
    for top, wide, ink, name, u in ((440, 28, "#A87B00", "dye 1", 452), (600, 30, "#1E5FB8", "dye 2", 614)):
        c.path([at(400 + 2 * k, 0.94 * math.exp(-(((400 + 2 * k - top) / wide) ** 2) / 2)) for k in range(151)], color=ink, width=1.8)
        words(c, *at(u + 8, 0.88), name, pos="right", colour=ink, gap=0)
