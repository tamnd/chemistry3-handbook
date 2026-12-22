"""F4, Chapter 2, fig:sym-summary. Five ways to write a substance, and what each of them tells."""

from _f4_signs import MARK, STRUT, hook, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

HEADS = (("which", "elements"), ("their", "ratio"), ("atoms in", "a molecule"), ("who holds", "whom"), ("shape", "and state"))
ROWS = (("ratio", "CH2O", 2), ("formula unit", "CaCl2", 2), ("molecular formula", "C2H4O2", 3), ("condensed formula", "CH3COOH", 4),
        ("drawing with bonds", None, 4))


@figure("f4-02-summary-what-tells-what", size=(FULL, 2.35), aspect="auto", kind="map",
        alt="A table with five rows. The ratio CH2O and the formula unit CaCl2 tell the elements and their ratio. The molecular formula C2H4O2 "
            "tells also how many atoms are in a molecule. The condensed formula CH3COOH and a drawing with bonds tell also which atom holds "
            "which. No row has a mark in the last column, shape and state.")
def summary_what_tells_what(c):
    page(c, FULL, 2.35)
    x0, w, h, top = 6.0, 1.49, 0.82, 4.55
    for i, (one, two) in enumerate(HEADS):
        x = x0 + w * (i + 0.5)
        c.text((x, 5.45), STRUT + one, color="mutedtext")
        c.text((x, 5.0), STRUT + two, color="mutedtext")
    for k, (words, f, n) in enumerate(ROWS):
        y = top - h * (k + 0.5)
        c.segment((0.1, y + h / 2), (13.4, y + h / 2), color="light", width=0.8)
        c.text((0.2, y), STRUT + words, pos="right", gap=0)
        if f:
            c.label((4.95, y), ch.tex(f), pos="center")
        for i in range(n):
            x = x0 + w * (i + 0.5)
            c.rounded_rect(x - 0.62, y - 0.31, x + 0.62, y + 0.31, 0.08, fill=tint(MARK, 0.84), color=None)
            hook(c, x, y, r=0.17)
    c.segment((0.1, top - 5 * h), (13.4, top - 5 * h), color="light", width=0.8)
