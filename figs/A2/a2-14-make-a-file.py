"""A2, Chapter 14, fig:cld-make-a-file. What goes where when a record becomes a file."""

from _a2 import CARBON, GREY, MASS, PROTON, WRONG, page, tint
from _a2_14 import lines, words
from _a2_ideas import link

from chb.figlib import FULL, figure

H = 2.5


@figure("a2-14-make-a-file", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A card with a record on the left: name, number, people, formula, solvent and lines. Three arrows lead from it: to a closed envelope with the"
            " name and the number, to a sheet with the formula and the lines, and to a page with three hints.")
def make_a_file(c):
    page(c, FULL, H)
    c.polygon([(0.15, 0.5), (4.4, 0.5), (4.4, 5.9), (0.15, 5.9)], color=GREY, width=1.0, fill="white")
    words(c, 2.27, 5.5, "the record", "mutedtext")
    for k, (say, ink) in enumerate((("name", WRONG), ("number or DOI", WRONG), ("people, licence", WRONG), ("formula", MASS), ("solvent", MASS), ("carbon lines", CARBON), ("proton lines", PROTON))):
        c.rounded_rect(0.4, 4.5 - 0.62 * k, 4.15, 5.05 - 0.62 * k, 0.05, color=ink, width=0.6, fill=tint(ink, 0.88))
        words(c, 2.27, 4.77 - 0.62 * k, say)
    # the envelope, the sheet and the page with the hints
    c.polygon([(7.6, 4.3), (13.3, 4.3), (13.3, 6.1), (7.6, 6.1)], color=WRONG, width=1.2, fill=tint(WRONG, 0.9))
    c.path([(7.6, 6.1), (10.45, 5.2), (13.3, 6.1)], color=WRONG, width=1.0)
    words(c, 10.45, 4.67, "closed: name, number, people")
    c.polygon([(7.6, 2.2), (13.3, 2.2), (13.3, 3.95), (7.6, 3.95)], color=MASS, width=1.2, fill="white")
    lines(c, 10.45, 3.45, ("the sheet: formula, solvent,", "carbon lines, proton lines"), step=0.6)
    c.polygon([(7.6, 0.1), (13.3, 0.1), (13.3, 1.85), (7.6, 1.85)], color=CARBON, width=1.2, fill=tint(CARBON, 0.92))
    lines(c, 10.45, 1.35, ("three hints: where to look,", "what it means, how it joins"), step=0.6)
    c.arrow((4.5, 4.45), (7.5, 5.2), color=WRONG, width=1.3)
    c.arrow((4.5, 2.3), (7.5, 3.05), color=MASS, width=1.3)
    link(c, (10.45, 3.07, 5.7, 1.75), (10.45, 0.97, 5.7, 1.75), colour=CARBON, gap=0.03)
    words(c, 5.95, 5.35, "away", WRONG)
    words(c, 5.95, 3.15, "as measured", MASS)
