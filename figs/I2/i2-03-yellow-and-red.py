"""I2, Chapter 3, fig:cis-yellow-red. Two salts with the same count of atoms: yellow with cobalt on N, red with cobalt on O."""

from _i2_03 import ELEMENT, RED, YELLOW, bond, bottle, metal, page, panel, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-03-yellow-and-red", size=(FULL, 2.45), aspect="auto", kind="three-views",
        alt="Two panels. On the left a tube with yellow crystals, and a cobalt that holds the nitrogen of the group; two oxygen atoms stand on the far side. On "
            "the right a tube with red crystals, and a cobalt that holds one oxygen; the nitrogen and the second oxygen come after it.")
def yellow_and_red(c):
    page(c, FULL, 2.45)

    def disc(p, e):
        hue = ELEMENT[e]
        c.circle(p, 0.32, fill=tint(hue, 0.7), color=hue, width=1.3)
        c.text(p, r"\strut " + e, gap=0, size="footnotesize")

    for k, (colour, word, name) in enumerate(((YELLOW, "yellow", "cobalt holds N"), (RED, "red", "cobalt holds O"))):
        x = 0.1 + 6.7 * k
        panel(c, x, 0.1, x + 6.55, 6.12)
        bottle(c, x + 1.25, 1.35, colour, seed=k + 3, r=0.7, high=3.9, n=24)
        c.text((x + 1.25, 0.7), r"\strut " + word, gap=0)
        co = (x + 3.0, 3.4)
        if k == 0:
            n = (x + 4.35, 3.4)
            chain = [(n, "N"), ((x + 5.2, 4.5), "O"), ((x + 5.2, 2.3), "O")]
            links = ((0, 1), (0, 2))
        else:
            chain = [((x + 4.2, 3.95), "O"), ((x + 5.05, 2.95), "N"), ((x + 6.0, 3.55), "O")]
            links = ((0, 1), (1, 2))
        bond(c, co, chain[0][0], 0.32, 0.34, width=2.2)
        for i, j in links:
            bond(c, chain[i][0], chain[j][0], 0.34, 0.34, width=1.6)
        for p, e in chain:
            disc(p, e)
        metal(c, co, "Co", r=0.34)
        c.text((x + 4.4, 0.7), r"\strut " + name, gap=0)
