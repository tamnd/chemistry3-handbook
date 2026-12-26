"""I2, Chapter 3, fig:cis-missing. Two people in front of a shelf with an empty place."""

from _i2_03 import GREEN, VIOLET, bottle, page, shelf, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def person(c, x, y, hue):
    c.path([(x - 0.72, y), (x - 0.66, y + 0.6), (x - 0.35, y + 0.9), (x + 0.35, y + 0.9), (x + 0.66, y + 0.6), (x + 0.72, y)], fill=tint(hue, 0.45), color=hue,
           width=1.2, closed=True)
    c.circle((x, y + 1.33), 0.4, fill="#F1D9C0", color="#7C5A3C", width=1.1)


def says(c, x0, y0, x1, y1, lines, foot, tip):
    c.path([(foot - 0.18, y0), tip, (foot + 0.18, y0)], fill="white", color="#64748B", width=1.1)
    c.rounded_rect(x0, y0, x1, y1, 0.18, fill="white", color="#64748B", width=1.1)
    c.segment((foot - 0.16, y0), (foot + 0.16, y0), color="white", width=2.4)
    for k, words in enumerate(lines):
        c.text(((x0 + x1) / 2, y1 - 0.42 - 0.5 * k), r"\strut " + words, gap=0)


@figure("i2-03-missing-is-not-proof", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A shelf with a green bottle, a violet bottle and an empty place. The person on the left says: there is no third form, so the hexagon is wrong. The "
            "person on the right says: there is a third form, and you have not made it yet.")
def missing_is_not_proof(c):
    page(c, FULL, 2.75)
    shelf(c, 4.0, 9.46, 0.75)
    for k, colour in enumerate((GREEN, VIOLET, None)):
        bottle(c, 5.0 + 1.73 * k, 0.77, colour, seed=k + 2, r=0.55, high=2.6, n=18)
    person(c, 1.7, 0.55, "#0E7490")
    person(c, 11.76, 0.55, "#B45309")
    says(c, 0.15, 4.1, 5.6, 6.55, ("There is no third form.", "Nobody has ever found one.", "So the hexagon is wrong,", "and the prism too."), 2.1, (1.85, 2.5))
    says(c, 7.86, 4.1, 13.31, 6.55, ("There is a third form.", "It hides, or it is gone", "before you look. You have", "not made it yet."), 11.36, (11.6, 2.5))
