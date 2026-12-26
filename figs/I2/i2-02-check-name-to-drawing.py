"""I2, Chapter 2, fig:lig-check-name. Two names and four drawings."""

from _i2_02 import page, panel
from _i2_complex import octahedron

from chb.figlib import FULL, figure

A, W, X = "NH3", "H2O", "Cl"
FORMS = (("A", (X, A, X, A, A, A)), ("B", (X, X, A, A, A, A)), ("C", (X, A, A, A, A, A)), ("D", (X, W, W, W, W, W)))


@figure("i2-02-check-name-to-drawing", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Two names: tetraamminedichloridochromium(III) and pentaamminechloridochromium(III). Four drawings of chromium with six neighbours. A: four ammonia "
            "and two chloride side by side. B: four ammonia and two chloride across from each other. C: five ammonia and one chloride. D: five water and "
            "one chloride.")
def check_name_to_drawing(c):
    page(c, FULL, 2.4)
    c.text((0.35, 5.7), r"\strut first name:\quad\textbf{tetraamminedichloridochromium(III)}", pos="right", gap=0)
    c.text((0.35, 5.1), r"\strut second name:\quad\textbf{pentaamminechloridochromium(III)}", pos="right", gap=0)
    for k, (name, six) in enumerate(FORMS):
        x0 = 0.1 + 3.33 * k
        panel(c, x0, 0.15, x0 + 3.26, 4.6)
        c.text((x0 + 0.32, 4.22), rf"\strut\textbf{{{name}}}", gap=0)
        octahedron(c, x0 + 1.68, 2.25, "Cr", six, s=1.25, r=0.36, m=0.32)
