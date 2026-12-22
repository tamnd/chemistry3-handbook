"""F4, Chapter 13, fig:wor-spelling. The simple spelling of the international names, after wikipediainn2026."""

from _f4_world import MARK, STRUT, page, tag

from chb.figlib import WIDE, figure

ROWS = (("ae, oe", "e", "oestradiol", "estradiol"), ("ph", "f", "cephalexin", "cefalexin"), ("y", "i", "acyclovir", "aciclovir"), ("th", "t", "", ""))


@figure("f4-13-spelling-inn", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="Four rules of spelling. ae and oe become e, as oestradiol becomes estradiol. ph becomes f, as cephalexin becomes cefalexin. "
            "y becomes i, as acyclovir becomes aciclovir. th becomes t.")
def spelling_inn(c):
    page(c, WIDE, 1.75)
    for i, (old, new, before, after) in enumerate(ROWS):
        y = 3.55 - 1.05 * i
        tag(c, 0.2, y, old, 1.4)
        c.arrow((1.75, y + 0.31), (2.4, y + 0.31), width=1.1)
        tag(c, 2.55, y, new, 0.8, MARK)
        if before:
            c.text((4.6, y + 0.31), STRUT + before, pos="right", gap=0, color="mutedtext")
            c.arrow((6.8, y + 0.31), (7.45, y + 0.31), width=1.1)
            c.text((7.65, y + 0.31), STRUT + after, pos="right", gap=0, color=MARK)
