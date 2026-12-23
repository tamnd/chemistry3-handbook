"""Q1, Chapter 6, fig:spi-is-no-ball. The turning ball is crossed out. What is left: two shares and two chances."""

from _q1_06 import BACK, GREY, INK, SQUARE, bar, cross, math, np, page, text, tint

from chb.figlib import figure

W, H = 4.5, 2.2


@figure("q1-06-spin-is-no-ball", size=(W, H), kind="drawing",
        alt="Left a ball with an arrow around its middle, crossed out. Right the state of a spin as a times up plus b times down, and two bars, a squared and b squared, that make one together.")
def ball(c):
    page(c, W, H)
    x, y, r = 2.4, 3.2, 1.15
    for i in range(6):
        c.circle((x - 0.05 * i, y + 0.05 * i), r * (1 - i / 7), n=60, color=None, fill=tint(GREY, 0.45 + 0.08 * i), layer=BACK)
    c.circle((x, y), r, n=90, color=GREY, width=1.0)
    ring = [(x + 1.6 * math.cos(t), y + 0.42 * math.sin(t)) for t in np.linspace(math.radians(150), math.radians(390), 60)]
    c.path(ring, color=INK, width=1.4, arrow="->")
    cross(c, x - 1.5, y - 1.5, x + 1.5, y + 1.5)
    text(c, x, 0.8, "no ball that turns", INK, size="small")
    x = 7.9
    c.text((x, 4.75), r"$a\,{\uparrow} + b\,{\downarrow}$", pos="center", size="large", gap=0)
    y0, k = 1.6, 2.4
    c.segment((x - 1.7, y0), (x + 1.7, y0), color=INK, width=0.8)
    for s, v, w, q in ((-0.85, 0.65, r"$a^2$", "up"), (0.85, 0.35, r"$b^2$", "down")):
        bar(c, x + s, y0, 1.0, k * v, SQUARE, 0.5)
        text(c, x + s, y0 + k * v / 2, w, INK)
        text(c, x + s, y0 + k * v, q, INK, "above", gap=3)
    text(c, x, 0.8, "two shares, two chances", INK, size="small")
