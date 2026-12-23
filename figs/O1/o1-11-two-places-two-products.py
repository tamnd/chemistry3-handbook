"""O1, Chapter 11, fig:cjg-two-products. The bromide ion gives its pair to one end of the cation or to the other."""

from _o1_11 import FAR, NEAR, page, state, step, way, words

from chb.figlib import FULL, figure

H = 3.1


@figure("o1-11-two-places-two-products", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. Above, bromide gives its pair to the second carbon, beside the new hydrogen: 3-bromobut-1-ene, 1,2-addition. Below, it "
            "gives the pair to the fourth carbon: (E)-1-bromobut-2-ene, 1,4-addition.")
def products(c):
    page(c, FULL, H)
    for y, name, text, kind, colour in ((5.95, "bromide-at-the-near-place", "3-bromobut-1-ene", "1,2-addition", NEAR),
                                        (1.95, "bromide-at-the-far-place", "(E)-1-bromobut-2-ene", "1,4-addition", FAR)):
        m = step(name)
        d, _ = state(c, m, 1, 0.5, y, bond=1.05)
        x = way(c, d.box[2] + 0.35, y - 0.3, 1.1)
        e, _ = state(c, m, 2, x + 0.4, y, bond=1.05)
        words(c, 13.2, y + 1.0, kind, colour, "left")
        words(c, 13.2, y - 1.35, text, "ink", "left")
