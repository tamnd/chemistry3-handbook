"""A1, Chapter 11, fig:cal-not-zero. Four ways to write one result."""

from _a1_11 import RIGHT, STRUT, WRONG, cross, hook, page, tint

from chb.figlib import FULL, figure

WAYS = (("0", "nobody can know this", False), ("0.03 mg/L", "the reader believes the 3", False), ("not found", "and how well did you look?", False),
        ("below 0.08 mg/L", "three times the scatter of the blank", True))


@figure("a1-11-not-found-is-not-zero", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four lines of a report. Zero, 0.03 milligrams per litre and not found each have a cross and a remark: nobody can know this; the reader believes the 3; and how well did you look. The fourth, below 0.08 milligrams "
            "per litre, three times the scatter of the blank, has a tick.")
def ways(c):
    page(c, FULL, 1.75)
    for k, (words, why, good) in enumerate(WAYS):
        y, ink = 3.9 - 1.1 * k, RIGHT if good else WRONG
        c.rounded_rect(1.0, y - 0.4, 5.4, y + 0.4, 0.1, fill=tint(ink, 0.88), color=ink, width=1.1)
        c.text((3.2, y), STRUT + words)
        (hook if good else cross)(c, 0.4, y)
        c.text((5.8, y), STRUT + why, pos="right", color=ink)
