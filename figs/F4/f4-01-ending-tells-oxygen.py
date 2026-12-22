"""F4, Chapter 1, fig:nam-endings. The two acids of sulfur, their endings in 1787, and the ions that we know today."""

from _f4_old_names import COUNT, MINUS, PLUS, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"
ROWS = (("acide sulfur", "ique", "sulf", "ate", "SO4^2-", 4), ("acide sulfur", "eux", "sulf", "ite", "SO3^2-", 3))


@figure("f4-01-ending-tells-oxygen", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Two rows. Acide sulfurique gives sulfate; today we know the ion SO4 with two negative charges, one sulfur with four "
            "oxygens. Acide sulfureux gives sulfite; today the ion SO3 with two negative charges, one sulfur with three oxygens.")
def ending_tells_oxygen(c):
    page(c, FULL, 2.4)
    for x, words in ((1.9, "the acid"), (6.15, "its salts"), (10.9, "the ion, as we know it today")):
        c.text((x, 5.75), STRUT + words, color="mutedtext")
    for k, (stem, end, salt, tail, formula, n) in enumerate(ROWS):
        y = 3.95 - 2.6 * k
        colour = (PLUS, COUNT)[k]
        c.text((2.35, y), STRUT + r"\textit{" + stem + "}", pos="left", gap=0)
        c.text((2.37, y), r"\strut{}\textbf{\textit{" + end + "}}", pos="right", gap=0, color=colour)
        c.arrow((3.75, y), (4.95, y), color="muted")
        c.text((6.1, y), STRUT + r"\textit{" + salt + "}", pos="left", gap=0)
        c.text((6.12, y), r"\strut{}\textbf{\textit{" + tail + "}}", pos="right", gap=0, color=colour)
        c.arrow((7.4, y), (8.6, y), color="muted")
        arms = {4: ((0.72, 0.0), (-0.72, 0.0), (0, 0.72), (0, -0.72)), 3: ((0, 0.72), (0.66, -0.4), (-0.66, -0.4))}[n]
        assert len(arms) == n
        for dx, dy in arms:
            el.atom(c, (10.0 + dx, y + dy), "O", r=0.4, show="mark")
        el.atom(c, (10.0, y), "S", r=0.48, show="symbol")
        c.label((12.0, y), ch.tex(formula, ""), pos="center", color=MINUS)
