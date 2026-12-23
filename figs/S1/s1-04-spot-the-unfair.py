"""S1, Chapter 4, fig:wet-spot-the-unfair. Three tests. Only the second one is fair."""

from _s1 import Art, bowl, page, sieve, spoon, strip

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-spot-the-unfair", size=(FULL, 2.9), kind="drawing",
        alt="Three numbered pictures with two bowls each, violet cotton in the upper sieve and pink wool in the lower one, and a wooden spoon beside each bowl. In picture one the piece of cotton is large, the piece of wool is small, and the spoons are equal. In picture two all is equal except the cloth. In picture three the spoon beside the cotton is large, and the spoon beside the wool is small.")
def spot_the_unfair(c):
    page(c, FULL, 2.9)
    look = (((0.98, 0.42), (0.6, 0.6)), ((0.9, 0.9), (0.6, 0.6)), ((0.9, 0.9), (0.72, 0.34)))      # the sizes of the pieces, and of the spoons
    for (x, _, _, _), (w, s) in zip(strip(c, 3, FULL, 2.9), look, strict=True):
        for k, m in enumerate(("cloth", "wool")):
            b = Art(c, (x + 1.32, 3.75 - 3.2 * k), 0.88)
            bowl(b)
            sieve(b, m, w=w[k])
            spoon(Art(c, (x + 3.77, 3.75 - 3.2 * k), s[k]), "wood")
