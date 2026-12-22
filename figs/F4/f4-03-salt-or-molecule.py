"""F4, Chapter 3, fig:sal-tree. Two questions lead from a formula to one of three kinds of name."""

from _f4_tags import COUNT, MARK, PLUS, page, tint

from chb.figlib import FULL, figure

ENDS = ((0.1, COUNT, "counting words", r"\mathrm{SO_3}", "sulfur trioxide"),
        (4.75, PLUS, "no count, no numeral", r"\mathrm{CaCl_2}", "calcium chloride"),
        (9.4, MARK, "a Roman numeral", r"\mathrm{FeCl_2}", "iron(II) chloride"))


@figure("f4-03-salt-or-molecule", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="A tree with two questions. First: is there a metal or ammonium in the formula? No leads to counting words, as in "
            "sulfur trioxide. Yes leads to the second question: does the metal have more than one common ion? No leads to a "
            "name with no count and no numeral, as in calcium chloride. Yes leads to a Roman numeral, as in iron(II) "
            "chloride.")
def salt_or_molecule(c):
    page(c, FULL, 2.6)

    def ask(x0, x1, y, *lines):
        c.rounded_rect(x0, y, x1, y + 1.12, 0.12, fill=tint("muted", 0.9), color="muted", width=0.9)
        for k, line in enumerate(lines):
            c.text(((x0 + x1) / 2, y + 0.8 - 0.46 * k), r"\strut " + line)

    ask(2.6, 7.4, 5.35, "Is a metal or ammonium", "in the formula?")
    ask(7.0, 12.4, 3.25, "Does the metal have more", "than one common ion?")
    c.path([(3.4, 5.3), (3.4, 4.6), (2.05, 4.6), (2.05, 2.15)], color=COUNT, width=1.6, arrow="->")
    c.text((2.45, 4.88), "no", color=COUNT)
    c.path([(7.45, 5.91), (9.7, 5.91), (9.7, 4.45)], color="ink", width=1.6, arrow="->")
    c.text((8.6, 6.2), "yes")
    c.path([(8.2, 3.2), (8.2, 2.7), (6.7, 2.7), (6.7, 2.15)], color=PLUS, width=1.6, arrow="->")
    c.text((7.45, 2.97), "no", color=PLUS)
    c.path([(11.35, 3.2), (11.35, 2.15)], color=MARK, width=1.6, arrow="->")
    c.text((11.8, 2.7), "yes", color=MARK)
    for x, colour, words, tex, name in ENDS:
        c.rounded_rect(x, 0.2, x + 3.95, 2.1, 0.12, fill=tint(colour, 0.86), color=colour, width=1.2)
        c.text((x + 1.975, 1.75), r"\strut " + words, color=colour)
        c.label((x + 1.975, 1.15), tex, pos="center")
        c.text((x + 1.975, 0.55), r"\strut " + name)
