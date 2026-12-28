"""M3, Chapter 1, Section 2. A radio wave meets glass, plastic, metal and a metal frame with an opening."""

# names
import math

from _m3 import CERAMIC, METAL, POLYMER, arrow, page, rect, says, words

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 2.0


@figure("m3-01-radio-through-the-back", size=(FULL, H), kind="drawing",
        alt="Four fields. A wave runs through a wall of glass and through a wall of plastic. A wall of metal throws it back. In the last field a metal wall has an opening filled with plastic, and the wave gets out there.")
def draw(c):
    page(c, FULL, H)
    s = 13.4 / 4

    def wave(x0, x1, y, colour="#1D4ED8", size=0.24, arrow=True, width=1.4):
        n = max(12, int(abs(x1 - x0) * 40))
        pts = [(x0 + (x1 - x0) * i / n, y + size * math.sin(2 * math.pi * abs(x1 - x0) * i / n / 0.62)) for i in range(n + 1)]
        c.path(pts, color=colour, width=width, layer=MAIN)
        if arrow:
            e = 0.2 if x1 > x0 else -0.2
            c.path([(x1, y), (x1 + e, y)], arrow="->", color=colour, width=width)

    for k, (name, what, colour, fill) in enumerate((("glass", "lets it through", CERAMIC, tint(CERAMIC, 0.75)), ("plastic", "lets it through", POLYMER, tint(POLYMER, 0.75)),
                                                    ("metal", "throws it back", METAL, "#9CA3AF"), ("metal, opened", "out at the opening", METAL, "#9CA3AF"))):
        m = 0.1 + s * (k + 0.5)
        words(c, m, 4.7, rf"\textbf{{{name}}}")
        words(c, m, 1.0, what)
        if k < 3:
            rect(c, m - 0.13, 1.5, m + 0.13, 4.3, colour=colour, width=1.0, fill=fill, layer=FILL)
        else:
            rect(c, m - 0.13, 1.5, m + 0.13, 2.5, colour=colour, width=1.0, fill=fill, layer=FILL)
            rect(c, m - 0.13, 3.3, m + 0.13, 4.3, colour=colour, width=1.0, fill=fill, layer=FILL)
            rect(c, m - 0.13, 2.5, m + 0.13, 3.3, colour=POLYMER, width=1.0, fill=tint(POLYMER, 0.75), layer=FILL)
        if k < 2:
            wave(m - 1.4, m + 1.24, 2.9)
        elif k == 2:
            wave(m - 1.4, m - 0.16, 3.4, arrow=False)
            wave(m - 0.16, m - 1.4, 2.4, size=0.22)
            words(c, m + 0.85, 2.9, "nothing", colour="mutedtext")
        else:
            wave(m - 1.4, m + 1.2, 2.9)
        if k:
            c.segment((0.1 + s * k, 0.8), (0.1 + s * k, 4.6), color="light", width=0.8)
    says(c, 13.35, 0.3, "drawn as an idea, not to scale")
