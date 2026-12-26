"""O2, Chapter 13, fig:sug-sixteen. The eight D sugars with six carbon atoms and an aldehyde group, as rows of R and L."""

from _o2_13 import CENTRE, GREY, heading, page, say, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.3
SUGARS = (("allose", "RRR"), ("altrose", "LRR"), ("glucose", "RLR"), ("mannose", "LLR"), ("gulose", "RRL"), ("idose", "LRL"), ("galactose", "RLL"), ("talose", "LLL"))
DARK = ("glucose", "mannose", "galactose")


@figure("o2-13-sixteen-in-a-table", size=(FULL, H), aspect="auto", kind="structure",
        alt="A table of the eight D sugars with R or L for carbon atoms 2, 3 and 4: allose RRR, altrose LRR, glucose RLR, mannose LLR, gulose RRL, idose LRL, galactose RLL, talose LLL. Carbon 5 is R in all. Glucose, mannose and galactose are printed dark.")
def table(c):
    page(c, FULL, H)
    xs = [3.05 + 1.36 * n for n in range(8)]
    for n, ((name, word), x) in enumerate(zip(SUGARS, xs, strict=True)):
        dark = name in DARK
        if dark:
            c.rounded_rect(x - 0.66, 0.2, x + 0.66, 5.6, 0.1, color=None, fill=tint(CENTRE, 0.86), layer=FILL)
        say(c, x, 5.2, name, "ink" if dark else GREY)
        for k, way in enumerate(word + "R"):
            y = 4.1 - 1.1 * k
            colour = ("ink" if dark else GREY) if k < 3 else "mutedtext"
            c.segment((x, y - 0.42), (x, y + 0.42), color=colour, width=1.3 if dark else 0.8)
            s = 1 if way == "R" else -1
            c.segment((x, y), (x + 0.27 * s, y), color=colour, width=1.3 if dark else 0.8)
            (heading if dark and k < 3 else say)(c, x + 0.42 * s, y, way, colour)
    for k in range(4):
        say(c, 0.3, 4.1 - 1.1 * k, f"carbon {k + 2}", pos="right")
