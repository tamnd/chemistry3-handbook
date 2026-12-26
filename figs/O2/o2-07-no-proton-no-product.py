"""O2, Chapter 7, fig:ald-no-proton. Three esters and the place between the two C=O groups of their products."""

from _o2_07 import CENTRE, FULL, alpha, chain, figure, np, page, panel, say

H = 2.9


@figure("o2-07-no-proton-no-product", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three columns. Above, ethyl acetate, ethyl propanoate and ethyl 2-methylpropanoate. Below, an arrow and the 3-oxo ester of each, with a ring round the carbon atom between the two C=O groups. It has two H atoms in the first, one H atom and a methyl group in the second, and two methyl groups and no H atom in the third.")
def draw(c):
    page(c, FULL, H)
    wide = (2.54 * FULL - 0.1) / 3
    for k, (ester, product, name, words) in enumerate(zip(("C C(=O) O Et", "C C C(=O) O Et", "C C(C) C(=O) O Et"), ("R C(=O) | C C(=O) O Et", "R C(=O) | C(C) C(=O) O Et", "R C(=O) | C(C)(C) C(=O) O Et"),
                                                          ("ethyl acetate", "ethyl propanoate", "ethyl 2-methylpropanoate"), ("two H", "one H", "no H"), strict=True)):
        x = 0.05 + wide * (k + 0.5)
        panel(c, x - wide / 2 + 0.05, 0.05, x + wide / 2 - 0.05, 2.54 * H - 0.05)
        say(c, x, 6.95, name)
        chain(c, ester, x, 5.7, 0.7, "giver")
        c.path([(x, 4.7), (x, 4.05)], color="mutedtext", width=1.0, arrow="->")
        _, at = chain(c, product, x, 2.75, 0.68)
        p = np.asarray(at(3))
        alpha(c, p, r=0.24)
        c.path([(p[0], 1.15 if k else 1.15), (p[0], p[1] - (0.3 if k == 0 else 0.3 if k == 3 else 0.95))], color="mutedtext", width=0.7, arrow="->")
        say(c, p[0], 0.85, "\\textbf{" + words + "}", CENTRE)
        say(c, x, 0.38, ("the last step pays", "the last step pays", "no last step")[k], "mutedtext")
