"""P5, Chapter 8, fig:fcp-opening. White light goes through a closed bulb with iodine vapour and through a prism, and the strip
behind it is dark in the green, with steps."""

from _p5_08 import BACK, FULL, GLASS, GREY, W, figure, np, page, say, says, tint, visible
from _p5_iodine import seen

H = 3.05
THICK = 6e17              # molecules in a square centimetre of the way of the light: chosen so that the green goes nearly out


@figure("p5-08-opening-violet-bulb", size=(FULL, H), kind="drawing",
        alt="A lamp, a closed glass bulb filled with violet vapour, and a prism in a row. Behind the prism the light spreads into its colours. Below is the strip, large: red, orange and yellow are bright, the green part is dark and has many fine dark bands, and the blue is bright again.")
def draw(c):
    page(c, FULL, H)
    y = 5.6
    for a, b, colour in ((1.5, 3.65, "#F6EFC4"), (5.6, 8.1, "#EBD5EE")):
        c.polygon([(a, y - 0.22), (b, y - 0.22), (b, y + 0.22), (a, y + 0.22)], color=None, width=0, fill=colour, layer=BACK)
    c.circle((1.1, y), 0.45, color=GREY, width=1.1, fill="#FBF3CF")
    c.circle((4.6, y), 1.15, color=GLASS, width=1.6, fill="#D9B8E6")
    c.rounded_rect(4.42, y + 1.1, 4.78, y + 1.6, 0.08, color=GLASS, width=1.4, fill=tint(GLASS, 0.6))
    nm, s = seen(425, 690)
    k = 1e7 / nm[::-1]
    dark = np.exp(-THICK * s[::-1])
    for q in np.linspace(0, 1, 27):
        wave = 1e7 / (1e7 / 660 + q * (1e7 / 440 - 1e7 / 660))
        left = float(np.interp(1e7 / wave, k, dark))
        c.segment((8.75, y + 0.05), (12.5, y - 0.1 - 2.0 * q), color=tint(visible(wave), 1 - 0.85 * left), width=2.6, layer=BACK)
    c.polygon([(7.75, y - 0.75), (9.35, y - 0.75), (8.55, y + 0.75)], color=GLASS, width=1.4, fill=tint(GLASS, 0.86))
    c.segment((12.55, y + 0.15), (12.55, y - 2.3), width=1.6)
    say(c, 1.1, y - 0.85, "a lamp", pos="center")
    say(c, 4.6, y - 1.5, "iodine vapour, closed in glass", pos="center")
    say(c, 8.55, y - 1.1, "a prism", pos="center")
    say(c, 12.55, y + 0.45, "a screen", pos="center")
    a, b, n = 1e7 / 680, 1e7 / 430, 640
    x0, x1 = 0.5, 12.95
    for j in range(n):
        p = a + (b - a) * (j + 0.5) / n
        left = float(np.interp(p, k, dark))
        u, v = x0 + (x1 - x0) * j / n, x0 + (x1 - x0) * (j + 1) / n + 0.006
        rgb = [int(visible(1e7 / p)[i:i + 2], 16) for i in (1, 3, 5)]
        c.polygon([(u, 1.1), (v, 1.1), (v, 2.2), (u, 2.2)], color=None, width=0, fill="#" + "".join(f"{round(r * left):02X}" for r in rgb))
    for wave in (650, 600, 550, 500, 450):
        x = x0 + (x1 - x0) * (1e7 / wave - a) / (b - a)
        c.segment((x, 1.1), (x, 1.0), width=0.8)
        say(c, x, 0.78, f"{wave} nm", pos="center", size="footnotesize")
    say(c, x0, 2.5, "the strip on the screen, turned and larger", color="mutedtext")
    c.arrow((9.9, 2.5), (12.9, 2.5), color=GREY, width=1.0)
    say(c, 9.75, 2.5, "more energy", pos="left", color=GREY)
    says(c, W - 0.5, 0.25, "drawn from the measured spectrum")
