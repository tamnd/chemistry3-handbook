"""M3, Chapter 1, Section 6. Three ways from a first solid to the shop."""

# names
from _m3 import CERAMIC, METAL, POLYMER, dot, line, page, plot, says, words

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.2
STORIES = (("cell", METAL, ((1972, "work begins", 0), (1976, "shown", 0), (1980, "4 V", 0), (1985, "prototype", 0), (1991, "shop", 0))),
           ("blue diode", CERAMIC, ((1959, "powder", 1), (1969, "crystals", 1), (1974, "Akasaki begins", 0), (1986, "clear ones", 0), (1989, "both halves", 1), (1993, "lamp", 1))),
           ("nylon", POLYMER, ((1935, "made", 0), (1938, "brush", 0), (1940, "shop", 0))))


@figure("m3-01-years-of-two-ideas", size=(FULL, H), kind="graph", aspect="auto",
        alt="Three rows over an axis of years from 1930 to 2000. The lithium cell with 1972, 1976, 1980, 1985 and 1991. The blue diode with about 1959, about 1969, 1974, 1986, about 1989 and about 1993. Nylon with 1935, 1938 and 1940.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.9, 1.0, 13.0, 7.4), (1930, 1998), (0, 3), range(1930, 2000, 10), (), "", "", grid=True)
    for k, (name, colour, dots) in enumerate(STORIES):
        y = at(1930, (2.5, 1.5, 0.5)[k])[1]
        words(c, 1.75, y, rf"\textbf{{{name}}}", pos="left", gap=0, colour=colour)
        c.segment((at(dots[0][0], 0)[0], y), (at(dots[-1][0], 0)[0], y), color=colour, width=1.8)
        for i, (year, what, about) in enumerate(dots):
            x, up = at(year, 0)[0], 1 if i % 2 == 0 else -1
            if about:
                c.segment((x - 0.27, y), (x + 0.27, y), color=tint(colour, 0.6), width=5.0, layer=FILL)
            dot(c, x, y, colour=colour, r=0.1)
            words(c, x, y + 0.62 * up, [what, str(year)] if up > 0 else [str(year), what], line=0.34)
            c.segment((x, y + 0.12 * up), (x, y + 0.3 * up), color=colour, width=0.7)
    says(c, 13.35, 0.2, "measured in years of the sources, a pale bar means about")
