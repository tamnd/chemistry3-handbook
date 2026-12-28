"""M3, Chapter 11, Section 11.3. Check question: four pieces of the same wet gel."""

# names
from _m3 import page, rect, says, words
from _micro import cells, grains, starts

from chb.figlib import FULL, figure, tint
# end

H = 2.35


@figure("m3-11-check-crack-or-powder", size=(FULL, H), kind="drawing",
        alt="A table with four pieces of the same wet gel and small pictures: a thick block of 2 cm, a film of 5 micrometres on glass, a film of 0.2 micrometres on glass, and a powder that was broken from dry gel.")
def draw(c):
    page(c, FULL, H)
    heads = ("piece", "how thick", "held by a ground?")
    cols = (4.0, 7.7, 11.4)
    for x, t in zip(cols, heads):
        words(c, x, 5.55, r"\textbf{" + t + "}")
    c.segment((0.2, 5.25), (13.2, 5.25), width=1.2)
    data = (("a block in a bowl", "2 cm", "no"), ("a film on glass", "5 µm", "yes"), ("a film on glass", "0.2 µm", "yes"), ("crumbs of a gel that broke", "1 µm to 0.1 mm", "no"))
    for k, row in enumerate(data):
        y = 4.7 - 1.02 * k
        for x, t in zip(cols, row):
            words(c, x, y, t)
        c.segment((0.2, y - 0.5), (13.2, y - 0.5), color="light", width=0.8)
        if k == 0:
            rect(c, 0.6, y - 0.35, 1.7, y + 0.35, colour="#8A5A2B", fill="#F3DBBB")
        elif k < 3:
            rect(c, 0.4, y - 0.3, 1.9, y - 0.02, colour="#64748B", fill="#DCEBF2")
            rect(c, 0.4, y - 0.02, 1.9, y + (0.13 if k == 1 else 0.03), colour="#8A5A2B", width=0.9, fill="#EAC899")
        else:
            grains(c, cells(starts(16, 1.3, 0.6, seed=3), 1.3, 0.6), 0.5, y - 0.3, 1.0, fill=lambda i: "#F3DBBB", color="#FFFFFF", width=2.6, frame=False)
    says(c, 13.35, 0.3, "invented, small pictures not to scale")
