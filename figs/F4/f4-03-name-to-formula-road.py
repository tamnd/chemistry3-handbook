"""F4, Chapter 3, fig:sal-road. From the name aluminium oxide to its formula in four steps, and back in two."""

from _f4_tags import MARK, page, tint
from _f4_tiles import smallest

from chb.figlib import FULL, figure

THERE = (("1", "Cut it into", "two ions"), ("2", "Find the", "charges"), ("3", "Make them", "cancel"),
         ("4", "Write it,", "metal first"))


@figure("f4-03-name-to-formula-road", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A road map between the name aluminium oxide and the formula Al2O3. The upper road has four steps: cut the "
            "name into two ions, find their charges, 3 plus and 2 minus, make them cancel, 2 times 3 is 3 times 2, "
            "and write the formula with the metal first. The lower road back has two steps: name the metal, then the "
            "other element with the ending ide.")
def name_to_formula_road(c):
    page(c, FULL, 2.6)
    assert smallest(3, 2) == (2, 3)
    for x, words in ((1.45, "name"), (12.0, "formula")):
        c.rounded_rect(x - 1.25, 2.65, x + 1.25, 4.15, 0.12, fill=tint(MARK, 0.84), color=MARK, width=1.2)
        c.text((x, 4.45), words, color="muted")
    c.text((1.45, 3.68), "aluminium")
    c.text((1.45, 3.12), "oxide")
    c.label((12.0, 3.4), r"\mathrm{Al_2O_3}", pos="center")
    show = (r"\mathrm{Al},\ \mathrm{O}", r"\mathrm{Al^{3+}},\ \mathrm{O^{2-}}", r"2\times 3 = 3\times 2", r"\mathrm{Al_2},\ \mathrm{O_3}")
    c.path([(1.45, 4.75), (1.45, 5.0), (2.6, 5.0)], color=MARK, width=1.6)
    for i, (n, one, two) in enumerate(THERE):
        x = 2.7 + 2.06 * i
        c.rounded_rect(x, 4.3, x + 1.9, 6.45, 0.08, fill="white", color=MARK, width=0.9)
        c.text((x + 0.95, 6.15), f"{n}. {one}" if len(one) < 10 else f"{n}. {one}")
        c.text((x + 0.95, 5.7), two)
        c.label((x + 0.95, 4.8), show[i], pos="center", color=MARK)
    c.path([(10.85, 5.0), (12.0, 5.0), (12.0, 4.72)], color=MARK, width=1.6, arrow="->")
    c.path([(12.0, 2.55), (12.0, 1.3), (10.1, 1.3)], color="muted", width=1.6, arrow="->")
    c.path([(3.5, 1.3), (1.45, 1.3), (1.45, 2.5)], color="muted", width=1.6, arrow="->")
    for x, one, two in ((6.95, "1. Say the metal", "as it is."), (3.6, "2. Say the other", "one with -ide.")):
        c.rounded_rect(x, 0.65, x + 3.05, 1.95, 0.08, fill="white", color="muted", width=0.9)
        c.text((x + 1.525, 1.55), one)
        c.text((x + 1.525, 1.05), two)
    c.arrow((6.92, 1.3), (6.68, 1.3), color="muted", width=1.6)
