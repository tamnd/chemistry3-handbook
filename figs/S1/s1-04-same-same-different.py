"""S1, Chapter 4, fig:wet-same-same-different. A fair test: the bowl and the spoon are the same, and only the cloth is different."""

from _s1 import Art, bowl, box, flat, page, sieve, spoon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-same-same-different", size=(FULL, 3.1), kind="drawing",
        alt="Two rows and three columns. In the first column are two equal yellow bowls with a sieve. In the second column are two equal wooden spoons. In the third column is a piece of violet cotton and a piece of pink wool. Over the first two columns stands the word same, and over the third stands the word different.")
def same_same_different(c):
    page(c, FULL, 3.1)
    a = Art(c)
    for k, (w, col, line) in enumerate((("same", "#E3EFDC", "#5E8F4B"), ("same", "#E3EFDC", "#5E8F4B"), ("different", "#FBE3CF", "#C2562E"))):
        x = 0.1 + 4.48 * k
        a.shape(box(x, 0.05, x + 4.3, 7.8, 0.3), col, line, 2.0)
        a.word((x + 2.15, 7.25), w)
    for y, m in ((3.75, "cloth"), (0.45, "wool")):
        b = Art(c, (1.72, y + 0.1), 1.1)
        bowl(b)
        sieve(b)
        spoon(Art(c, (8.4, y + 1.0), 0.88, turn=90), "wood")
        flat(Art(c, (11.21, y + 1.35)), m, 1.75)
