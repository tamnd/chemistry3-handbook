"""M3, Chapter 1, Section 6. Five steps and the one that held up each story."""

# names
from _m3 import CERAMIC, GREY, METAL, POLYMER, line, page, says, words

from chb.figlib import BACK, FULL, figure, tint
# end

H = 2.3


@figure("m3-01-slow-steps", size=(FULL, H), kind="map", aspect="auto",
        alt="A table with five steps as columns, find, make again, make much, make cheap, show it is safe. The blue diode was held up at the second step, the cell at the fifth, nylon at none for long.")
def draw(c):
    page(c, FULL, H)
    x0, w = 2.5, 2.15
    for k, lines in enumerate(((r"\textbf{1} find",), (r"\textbf{2} make", "it again"), (r"\textbf{3} make", "much"), (r"\textbf{4} make", "it cheap"), (r"\textbf{5} show", "it is safe"))):
        x = x0 + w * k
        c.polygon([(x, 4.55), (x + w - 0.25, 4.55), (x + w - 0.05, 4.98), (x + w - 0.25, 5.41), (x, 5.41), (x + 0.2, 4.98)], fill=tint(GREY, 0.88), color=GREY, width=0.8)
        words(c, x + w / 2, 4.98, lines, line=0.38)
    for j, (name, colour, slow, why) in enumerate((("blue diode", CERAMIC, 1, "held up here for decades"), ("cell", METAL, 4, "held up here"), ("nylon", POLYMER, None, "no step held it up for long"))):
        y = 3.75 - 1.05 * j
        words(c, 2.35, y, rf"\textbf{{{name}}}", pos="left", gap=0, colour=colour)
        for k in range(5):
            m = x0 + w * k + w / 2
            if k == slow:
                c.rounded_rect(m - 0.98, y - 0.3, m + 0.98, y + 0.3, 0.12, color=colour, width=1.2, fill=tint(colour, 0.65))
                words(c, m, y, "slow")
            else:
                c.circle((m, y), 0.09, fill=colour, color=colour, width=0.5)
        c.segment((x0 + w / 2, y), (x0 + 4.5 * w, y), color=tint(colour, 0.5), width=1.2, layer=BACK)
    says(c, 13.35, 0.35, "our own reading of the sources")
