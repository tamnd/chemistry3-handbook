"""M1, Chapter 14: water cuts the ester bond of PET and of polylactide."""

from _m1_14 import FILL, ONE, WRONG, arrow, dots, page, piece, tint, way, words

from chb.figlib import FULL, figure

H = 3.2


@figure("m1-14-water-cuts-an-ester", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rows. Above a piece of PET with one ester bond marked in red and a water molecule beside its carbon atom; after the arrow "
             "one piece ends with COOH and the other one with HO. Below the same for polylactide.")
def water(c):
    page(c, FULL, H)
    for y, name, left, right in ((5.95, "PET", ("P", "CO", "O", "C", "C"), None), (2.05, "polylactide", ("CM", "CO", "O", "CM", "CO"), None)):
        words(c, 0.2, y + (1.55 if name == "PET" else 1.9), name, "ink", "right")
        up = name == "PET"
        cut = 1
        d, at = piece(c, left, 0.75, y, bond=0.62, up=up)
        p, q = at(cut), at(cut + 1)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.circle(m, 0.27, fill=tint(WRONG, 0.75), color=None, layer=FILL)
        for t, side in ((-1, -1), (len(left), 1)):
            dots(c, at(t), side)
        w = (p[0] + 0.15, y - 1.55 if at(cut, 1)[1] > p[1] else y + 1.35)
        words(c, w[0], w[1], "$\\mathrm{H_2O}$", ONE)
        arrow(c, (w[0], w[1] + (0.28 if w[1] < p[1] else -0.28)), (p[0] + 0.02, p[1] + (-0.13 if w[1] < p[1] else 0.13)), ONE, 1.0, "dashed")
        x = way(c, d.box[2] + 0.55, y, 0.7)
        e, to = piece(c, left[:cut + 1], x + 0.55, y, bond=0.62, up=up, ends=("", "OH"))
        dots(c, to(-1), -1)
        words(c, e.box[2] + 0.35, y, "+")
        n = len(left) - cut - 2
        g, tq = piece(c, left[cut + 2:], e.box[2] + 0.95, y, bond=0.62, up=True, ends=("OH", ""))
        dots(c, tq(n), 1)
    words(c, 9.9, 0.25, "an acid end and an alcohol end", "mutedtext")
