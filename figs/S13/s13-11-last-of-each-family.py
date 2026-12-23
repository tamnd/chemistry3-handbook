"""S13, Chapter 11, fig:fam-last-of-each-family. The heaviest members, and how long half of a sample lasts."""

from _s13 import page
from _s13_11 import GAS, SALT, SOFT, tint

from chb.figlib import FULL, figure

FIVE = (("Fr", 87, "francium", "22 minutes", SOFT), ("At", 85, "astatine", "8.1 hours", SALT), ("Rn", 86, "radon", "3.8 days", GAS), ("Og", 118, "oganesson", "a few atoms ever", GAS), ("?", 119, "no name", "nobody has seen it", SOFT))


@figure("s13-11-last-of-each-family", size=(FULL, 1.6), kind="periodic-table",
        alt="Five cards of the periodic table with a time under each. Francium, 87: 22 minutes. Astatine, 85: 8.1 hours. Radon, 86: 3.8 days. Oganesson, 118: a few atoms ever. Number 119 is empty: nobody has seen it.")
def five(c):
    page(c, FULL, 1.6)
    for k, (s, z, name, words, colour) in enumerate(FIVE):
        x = 1.4 + 2.75 * k
        c.rounded_rect(x - 0.75, 1.55, x + 0.75, 3.75, 0.08, color=colour, width=1.1, fill="white" if s == "?" else tint(colour, 0.8), **({"dash": "dashed"} if s == "?" else {}))
        c.label((x, 3.35), str(z), pos="center", size="footnotesize", tick=True)
        c.label((x, 2.5), s if s == "?" else rf"\mathrm{{{s}}}", pos="center", size="Large")
        c.text((x, 1.15), name, pos="center")
        c.text((x, 0.65), words, pos="center", size="footnotesize", color="mutedtext")
