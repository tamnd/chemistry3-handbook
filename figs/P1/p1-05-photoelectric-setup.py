"""P1, Chapter 5, fig:lin-photoelectric-setup. The same metal in a glass bulb without air, under two lamps. The numbers of
millikan1917 for sodium: below 4.39e14 Hz, so above 683 nm, no electron comes out."""

from _p1_05 import C, SHADE, colour, glass, wave

from chb.figlib import BACK, FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

EDGE = C / 43.9e13 * 1e9
assert round(EDGE) == 683
NEG = "#1D4ED8"


@figure("p1-05-photoelectric-setup", size=(FULL, 2.35), kind="apparatus",
        alt="Two glass bulbs without air. In each a plate of sodium stands opposite a wire net, and a meter joins the two. On "
            "the left a strong lamp sends much light of 720 nanometres to the plate, no electron comes out, and the meter "
            "shows zero. On the right a weak lamp sends a little light of 400 nanometres, electrons leave the plate for "
            "the net, and the meter shows a current.")
def photoelectric_setup(c):
    for x0, w, n, big, words, out in ((0.0, 720, 5, 0.42, "strong lamp, 720 nm", False),
                                      (7.3, 400, 1, 0.22, "weak lamp, 400 nm", True)):
        col = colour(690 if w > 700 else 410)
        c.rounded_rect(x0 + 2.0, 0.9, x0 + 5.7, 3.5, 0.5, color="muted", width=0.9, fill=glass(0.95), layer=BACK)
        c.polygon([(x0 + 5.0, 1.35), (x0 + 5.18, 1.35), (x0 + 5.18, 3.05), (x0 + 5.0, 3.05)], color="ink", width=0.7,
                  fill="#C9CED6")
        c.text((x0 + 5.09, 3.05), "sodium", pos="above", gap=2, size="footnotesize")
        c.segment((x0 + 2.75, 1.35), (x0 + 2.75, 3.05), color=SHADE, width=1.4, dash="dashed")
        c.text((x0 + 2.75, 3.05), "net", pos="above", gap=2, size="footnotesize")
        c.circle((x0 + 0.62, 2.2), big, color="ink", width=0.8, fill=col)
        c.text((x0 + 0.1, 3.75), words, pos="right", gap=0)
        length = 0.62 if w == 720 else 0.34
        for i in range(n):
            y = 2.2 + (i - (n - 1) / 2) * 0.33
            wave(c, x0 + 1.2, x0 + 4.72, y, 0.1, length, color=col, width=1.1)
            c.arrow((x0 + 4.7, y), (x0 + 4.97, y), color=col, width=1.1)
        if out:
            for y, a, b in ((2.75, 4.7, 3.9), (1.75, 4.4, 3.4)):
                c.circle((x0 + a, y), 0.09, color=None, fill=NEG)
                c.arrow((x0 + a - 0.12, y), (x0 + b, y), color=NEG, width=0.8)
        c.path([(x0 + 2.75, 1.35), (x0 + 2.75, 0.3), (x0 + 3.55, 0.3)], color="ink", width=0.8)
        c.path([(x0 + 5.09, 1.35), (x0 + 5.09, 0.3), (x0 + 4.25, 0.3)], color="ink", width=0.8)
        c.circle((x0 + 3.9, 0.3), 0.35, color="ink", width=0.8, fill="#FFFFFF")
        end = (x0 + 4.1, 0.5) if out else (x0 + 3.72, 0.51)
        c.arrow((x0 + 3.9, 0.12), end, color="ink", width=0.9)
        c.text((x0 + 3.9, -0.08), "a current" if out else "no current", pos="below", gap=3)
    c.text((7.3 + 3.45, 1.35), "electrons", pos="right", gap=0, color=NEG, size="footnotesize")
