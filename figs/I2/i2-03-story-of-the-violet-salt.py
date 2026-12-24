"""I2, Chapter 3, fig:cis-story. The violet salt with four ammonia, foretold and found after fourteen years."""

from _i2_03 import GREEN, VIOLET, bottle, bow, octahedron, page, panel, shelf

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-03-story-of-the-violet-salt", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Three panels. In 1893 a shelf has the green salt with four ammonia and an empty place. In between somebody says that twins come only with carbon, "
            "under an ion with two en. In 1907 the violet bottle stands beside the green one, and an ion with two chlorides side by side and four ammonia.")
def story_of_the_violet_salt(c):
    page(c, FULL, 2.95)
    for k, title in enumerate(("1893", "the doubt", "1907")):
        panel(c, 0.1 + 4.47 * k, 0.1, 4.42 + 4.47 * k, 7.35, title, bold=True)
    for x, colour in ((2.26, None), (11.2, VIOLET)):
        shelf(c, x - 1.75, x + 1.75, 0.95)
        bottle(c, x - 0.85, 0.97, GREEN, seed=4, r=0.5, high=1.75, n=9)
        bottle(c, x + 0.85, 0.97, colour, seed=9, r=0.5, high=1.75, n=9)
    octahedron(c, 2.26, 5.2, "Co", ["Cl", "Cl", "NH3", "NH3", "NH3", "NH3"], s=1.12, r=0.34, size="scriptsize")
    octahedron(c, 11.2, 5.2, "Co", ["Cl", "NH3", "Cl", "NH3", "NH3", "NH3"], s=1.12, r=0.34, size="scriptsize")
    c.text((2.26, 3.5), r"\strut across: known", gap=0)
    c.text((11.2, 3.5), r"\strut neighbours: found", gap=0)
    x = 6.73
    at = octahedron(c, x, 5.2, "Co", ["Cl", "N", "N", "Cl", "N", "N"], s=1.12, r=0.3)
    for p, q in ((1, 2), (4, 5)):
        bow(c, at[p], at[q], (x, 5.2), out=0.36, a=0.3, b=0.3, width=2.0, colour="#334155")
    for k, words in enumerate(("Twins? We know them", "only with en. So it is", "the carbon that makes", "them, and not the places.")):
        c.text((x, 3.0 - 0.52 * k), r"\strut " + words, gap=0)
