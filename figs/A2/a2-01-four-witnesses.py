"""A2, Chapter 1, fig:clu-four. The four witnesses with their colours and signs, and the one question of each."""

from _a2 import WITNESS, page, sign, tint
from _a2_01 import draw, lines, words

from chb.figlib import FULL, figure

H = 2.5
WHO = (("mass", "the mass", ("How heavy?", "What broke off?"), "Ch. 2 to 4"), ("infrared", "the infrared", ("Which bonds", "are in it?"), "Ch. 5"),
       ("carbon", "the carbon", ("How many kinds", "of carbon?"), "Ch. 6"), ("proton", "the proton", ("Where, and who", "is next door?"), "Ch. 7 to 9"))


@figure("a2-01-four-witnesses", size=(FULL, H), aspect="auto", kind="story",
        alt="One molecule, propanone, at the top, and four witnesses below it with their signs. The mass, a bar: how heavy, and what broke off? The infrared, a wave: which "
            "bonds are in it? The carbon, a filled circle: how many kinds of carbon? The proton, a ring: where, and who is next door?")
def four_witnesses(c):
    page(c, FULL, H)
    draw(c, 2, 6.73, 5.55, bond=0.75)
    for k, (who, name, ask, where) in enumerate(WHO):
        x, ink = 1.7 + 3.35 * k, WITNESS[who]
        c.rounded_rect(x - 1.55, 0.1, x + 1.55, 3.55, 0.12, color=ink, width=1.2, fill=tint(ink, 0.92))
        sign(c, who, x, 3.05, 0.25)
        words(c, x, 2.4, name, ink)
        lines(c, x, 1.75, ask)
        words(c, x, 0.55, where, "mutedtext")
        c.segment((x, 3.65), (6.73 + 0.62 * (k - 1.5), 4.7), color=ink, width=1.0, dash="dashed")
