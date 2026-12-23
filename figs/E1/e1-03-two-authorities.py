"""E1, Chapter 3, fig:tee-two-texts. What two authorities write for small children, with the dates of their pages."""

from _e1 import page
from _e1_03 import STRUT

from chb.figlib import FULL, figure

ROWS = (("under 2", ("a smear,", "at least 1000 ppm"), ("no fluoride paste, unless a", "dentist or doctor advised it")),
        ("2", ("a smear,", "at least 1000 ppm"), ("ask the child's dentist", "or doctor")),
        ("3 to 6", ("a pea, up to 1500 ppm,", "with help from an adult"), ("ask the child's dentist", "or doctor")))


@figure("e1-03-two-authorities", size=(FULL, 2.45), kind="drawing",
        alt="A table for three ages. The health service of England asks for a smear with at least 1000 ppm under the age of three and for a pea from three to six. The institute "
            "in the United States asks for no fluoride paste under the age of two unless advised, and to ask a dentist or doctor.")
def texts(c):
    page(c, FULL, 2.45)
    for x, a, b in ((0.3, "age", "in years"), (2.6, "NHS, England", "reviewed on 30 June 2025"), (7.9, "NIDCR, United States", "reviewed in September 2025")):
        c.text((x, 5.85), STRUT + a, pos="right", gap=0)
        c.text((x, 5.42), STRUT + b, pos="right", gap=0, color="mutedtext")
    c.segment((0.2, 5.05), (13.2, 5.05), color="ink", width=0.8)
    for k, (age, left, right) in enumerate(ROWS):
        y = 4.3 - 1.55 * k
        c.text((0.3, y), STRUT + age, pos="right", gap=0)
        for x, two in ((2.6, left), (7.9, right)):
            for j, t in enumerate(two):
                c.text((x, y + 0.21 - 0.42 * j), STRUT + t, pos="right", gap=0)
        c.segment((0.2, y - 0.78), (13.2, y - 0.78), color="light", width=0.6)
