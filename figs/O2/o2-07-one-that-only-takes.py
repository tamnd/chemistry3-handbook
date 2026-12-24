"""O2, Chapter 7, fig:ald-only-takes. Three aldehydes without an alpha hydrogen."""

from _o2_07 import FULL, TAKE, alpha, band, chain, fields, figure, general, page, panel, phenyl, say

H = 1.75


@figure("o2-07-one-that-only-takes", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields. Methanal: H2C=O with no other carbon atom. 2,2-Dimethylpropanal: the alpha carbon, with a ring round it, carries three methyl groups. Benzaldehyde: the alpha carbon, with a ring round it, belongs to a benzene ring and has no H atom.")
def draw(c):
    page(c, FULL, H)
    box = fields(c, 2.54 * H, 1, 3)
    names, words = ("methanal", "2,2-dimethylpropanal", "benzaldehyde"), ("no alpha carbon", "alpha carbon, but no H", "alpha carbon, but no H")
    for k, b in enumerate(box):
        x = (b[0] + b[2]) / 2
        panel(c, *b)
        say(c, x, 0.8, names[k])
        say(c, x, 0.35, words[k], "mutedtext")
        if k == 0:
            _, at = general(c, "[O:1]=[C:2]([H:3])[H:4]", x, 2.55, xy={1: (0, 1), 2: (0, 0), 3: (-0.866, -0.5), 4: (0.866, -0.5)}, bond=0.8, letters=[2], h={}, middle=True)
            band(c, [at(2)], TAKE, 0.28)
        elif k == 1:
            _, at = chain(c, "C C(C)(C) C(=O)", x + 0.1, 2.6, 0.8, "taker")
            alpha(c, at(2))
        else:
            _, at = phenyl(c, x - 0.45, 2.4, 0.74, 1, TAKE)
            alpha(c, at(1))
