"""M3, Chapter 9, fig:lum-check-stone. Three clear stones without a name, and what one face of each throws back."""

from _m3_09 import FILL, INDEX, face, page, ray, tint, words

from chb.figlib import FULL, figure

H = 2.35
COLOURS = "real"
STONES = (("A", "table salt"), ("B", "sapphire"), ("C", "diamond"))


def stone(c, x, y, s):
    """A cut stone from the side, the same for all three."""
    for f, k in (([(-0.5, 0.18), (-0.3, 0.42), (-0.16, 0.18)], 0.3), ([(-0.3, 0.42), (0.3, 0.42), (0.16, 0.18), (-0.16, 0.18)], 0.7), ([(0.3, 0.42), (0.5, 0.18), (0.16, 0.18)], 0.1),
                 ([(-0.5, 0.18), (-0.16, 0.18), (0, -0.5)], 0.2), ([(-0.16, 0.18), (0.16, 0.18), (0, -0.5)], 0.55), ([(0.16, 0.18), (0.5, 0.18), (0, -0.5)], 0.35)):
        c.polygon([(x + s * a, y + s * b) for a, b in f], color="#5B8FA3", width=0.8, fill=tint("#BFDDE8", k), layer=FILL)


@figure("m3-09-check-which-stone", size=(FULL, H), kind="drawing",
        alt="Three cut stones that look the same. A ray comes from above on the flat top of each, and a thinner one goes back. Stone A throws back 4.6 percent, stone B 7.7 percent and stone C 17 percent.")
def check(c):
    page(c, FULL, H)
    for i, (name, solid) in enumerate(STONES):
        x, share = 2.3 + 4.45 * i, 100 * face(INDEX[solid])
        stone(c, x, 2.05, 2.5)
        top = 2.05 + 2.5 * 0.42
        ray(c, [(x - 0.35, 5.45), (x - 0.35, top + 0.04)], width=4.0)
        ray(c, [(x + 0.35, top + 0.04), (x + 0.35, 5.0)], width=0.6 + share / 7, colour="#D97706")
        words(c, x + 0.6, 4.4, rf"{share:.1f}\,\%" if share < 10 else rf"{share:.0f}\,\%", pos="right", gap=0)
        words(c, x - 1.75, 5.35, rf"\textbf{{{name}}}")
        words(c, x, 0.4, "comes back from one face", colour="mutedtext")
