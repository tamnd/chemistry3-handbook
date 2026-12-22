"""F2, Chapter 1, fig:rsk-what-changed. Four things before and after the accident. From the report."""

from _f2_01 import CALM, HOT, tint, words

from chb.figlib import FULL, figure

ROWS = [("the limit", ["100 mg, spoken"], ["50 mg, written down"]), ("a plan of the work", ["asked for by nobody"], ["written, and read by", "a board from outside"]),
        ("a course for this work", ["none for the student"], ["one every six months"]), ("the inspectors report to", ["the office for", "buildings and money"], ["the office", "for research"])]


@figure("f2-01-what-changed", size=(FULL, 1.95), kind="graph",
        alt="A table with the columns before and after. The limit: 100 mg, spoken; 50 mg, written down. A plan of the work: asked for by nobody; written, and read by a board from "
            "outside. A course for this work: none for the student; one every six months. The inspectors report to: the office for buildings and money; the office for research.")
def what_changed(c):
    c.view(0, 13.4, 0, 4.95)
    top, h = 4.4, 1.08
    for x0, x1, colour, name in ((4.3, 8.4, HOT, "before"), (9.2, 13.3, CALM, "after")):
        words(c, (x0 + x1) / 2, 4.68, r"\textbf{" + name + "}", color=colour)
    for i, (name, old, new) in enumerate(ROWS):
        y = top - h * (i + 0.5)
        words(c, 0.05, y, name, pos="right")
        for x0, x1, colour, lines in ((4.3, 8.4, HOT, old), (9.2, 13.3, CALM, new)):
            c.rounded_rect(x0, y - 0.46, x1, y + 0.46, 0.1, fill=tint(colour, 0.88), color=colour, width=0.9)
            words(c, (x0 + x1) / 2, y + 0.19 * (len(lines) - 1), lines, step=0.38)
        c.path([(8.5, y), (9.1, y)], width=1.3, arrow="->")
