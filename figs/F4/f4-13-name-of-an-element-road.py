"""F4, Chapter 13, fig:wor-road. From the first atoms to a name, with the dates of element 113."""

from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

STEPS = (("a claim", ("some atoms", "were made"), "2003, 2004"), ("a check", ("two unions read", "all the papers"), "December 2015"),
         ("a proposal", ("the discoverers", "choose a name"), "June 2016"), ("a discussion", ("everybody can", "object"), "five months"),
         ("a decision", ("IUPAC fixes name", "and symbol"), "28 November 2016"))


@figure("f4-13-name-of-an-element-road", size=(FULL, 1.6), aspect="auto", kind="map",
        alt="Five steps from left to right. A claim: some atoms were made, 2003 and 2004. A check: two unions read all the papers, "
            "December 2015. A proposal: the discoverers choose a name, June 2016. A discussion: everybody can object, five months. A "
            "decision: IUPAC fixes name and symbol, 28 November 2016.")
def name_of_an_element_road(c):
    page(c, FULL, 1.6)
    w, gap = 2.32, 0.42
    for i, (head, lines, when) in enumerate(STEPS):
        x = 0.1 + i * (w + gap)
        last = i == len(STEPS) - 1
        c.rounded_rect(x, 1.1, x + w, 3.5, 0.12, width=0.9, fill=tint(MARK, 0.84) if last else "white", color=MARK if last else "muted")
        c.text((x + w / 2, 3.1), STRUT + head, color=MARK)
        for k, words in enumerate(lines):
            c.text((x + w / 2, 2.35 - 0.5 * k), STRUT + words)
        c.text((x + w / 2, 0.65), STRUT + when, color=COUNT)
        if not last:
            c.arrow((x + w + 0.05, 2.3), (x + w + gap - 0.05, 2.3), width=1.2)
