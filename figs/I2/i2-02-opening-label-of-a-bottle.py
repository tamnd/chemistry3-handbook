"""I2, Chapter 2, fig:lig-opening. A list of ingredients with three marked words, and the ion behind each word with its donor atoms."""

from _i2_02 import INK, discs, molecule, number, page, panel, put, tint

from chb.figlib import FULL, figure

MARK = "#FDE68A"
LINES = (("water, sodium laureth sulfate,", 0, 0), ("glycerol, sodium chloride,", 0, 0), ("disodium EDTA,", 1, 2.32), ("perfume, cocamide MEA,", 0, 0),
         ("tetrasodium etidronate,", 2, 3.55), ("citric acid,", 3, 1.75), ("benzyl alcohol", 0, 0))


@figure("i2-02-opening-label-of-a-bottle", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="On the left the back of a bottle with a list of ingredients in small print. Three words are marked and numbered: disodium EDTA, "
            "tetrasodium etidronate, citric acid. On the right the ion behind each word. In the EDTA ion two nitrogen and four oxygen atoms stand on "
            "coloured discs, in etidronate and in citrate only oxygen atoms.")
def opening_label_of_a_bottle(c):
    page(c, FULL, 2.95)
    c.rounded_rect(0.15, 0.2, 5.05, 7.3, 0.35, color=INK, width=1.4, fill=tint("#0E7490", 0.88))
    c.rounded_rect(0.4, 0.55, 4.8, 6.2, 0.15, color="light", width=0.8, fill="white")
    c.text((2.6, 6.72), r"\strut the back of a bottle", gap=0)
    c.text((0.6, 5.75), r"\strut\textbf{Ingredients}", pos="right", gap=0)
    for k, (words, n, wide) in enumerate(LINES):
        y = 5.1 - 0.66 * k
        if n:
            c.rounded_rect(0.5, y - 0.24, 0.6 + wide, y + 0.26, 0.08, color=None, fill=MARK)
            number(c, (0.85 + wide, y), n)
        c.text((0.6, y), r"\strut " + words, pos="right", gap=0, size="footnotesize")
    panel(c, 5.35, 3.85, 13.3, 7.3)
    panel(c, 5.35, 0.2, 8.85, 3.65)
    panel(c, 9.05, 0.2, 13.3, 3.65)
    d = put(c, molecule("edta-4"), (9.75, 5.52), bond=0.5)
    discs(c, d, (1, 5, 8, 12, 16, 20))
    number(c, (5.7, 6.98), 1)
    c.text((5.95, 6.98), r"\strut EDTA, as an ion", pos="right", gap=0)
    d = put(c, molecule("etidronate-4"), (7.1, 1.6), bond=0.72)
    discs(c, d, (3, 6, 7, 10, 11))
    number(c, (5.7, 3.33), 2)
    c.text((5.95, 3.33), r"\strut etidronate ion", pos="right", gap=0)
    d = put(c, molecule("citrate-3"), (11.15, 1.6), bond=0.62)
    discs(c, d, (1, 6, 10, 13))
    number(c, (9.4, 3.33), 3)
    c.text((9.65, 3.33), r"\strut citrate ion", pos="right", gap=0)
