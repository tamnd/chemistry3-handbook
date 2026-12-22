"""F4, Chapter 9, fig:grp-train. A name as a train of four cars."""

from _f4_groups import KINDS, page
from _f4_tags import COUNT, MARK, STRUT, tag

from chb.figlib import FULL, figure, molecules

CARS = (("5-chloro", 3.0, "#475569", "prefixes:", "what else is on it?"), ("hex", 2.6, MARK, "chain:", "how many carbons?"),
        ("-3-en", 2.9, COUNT, "bonds:", "double or triple?"), ("-2-ol", 2.8, KINDS["alcohol"].colour, "ending:", "which group won?"))


@figure("f4-09-four-places", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A train with an engine and four cars. The first car has the prefix 5-chloro and answers what else is on the "
            "chain. The second has hex: how many carbons. The third has -3-en: is there a double or a triple bond. The last "
            "car has -2-ol: which group has won.")
def four_places(c):
    page(c, FULL, 1.75)
    x = 0.55
    for words, w, colour, first, second in CARS:
        tag(c, x, 2.35, r"\textbf{" + words + "}", w, colour, h=1.0)
        for u in (0.5, w - 0.5):
            c.circle((x + u, 2.2), 0.17, color="#475569", width=1.4, fill="white")
        c.text((x + w / 2, 1.45), STRUT + first, size="footnotesize", color=colour)
        c.text((x + w / 2, 1.0), STRUT + second, size="footnotesize", color=colour)
        x += w + 0.35
        if words != CARS[-1][0]:
            c.segment((x - 0.35, 2.55), (x, 2.55), color="#475569", width=1.8)
    c.text((6.73, 3.85), STRUT + "5-chlorohex-3-en-2-ol")
