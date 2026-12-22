"""F4, Chapter 5, fig:ske-half. A formula that gives half a number, and the two ways to repair it."""

from _f4_skel import COUNT, MARK, MINUS, page, tint

from chb.figlib import FULL, figure


def number(c, h, n=0, x=0):
    """Rings and double bonds together."""
    return (2 * c + 2 + n - h - x) / 2


CASES = ((r"\mathrm{C_8H_9O_2}", number(8, 9), "no such neutral molecule", MINUS),
         (r"\mathrm{C_8H_9NO_2}", number(8, 9, 1), "one N was forgotten: paracetamol", MARK),
         (r"\mathrm{C_8H_8O_2}", number(8, 8), "or one H too many was counted", MARK))
assert [k for _, k, *_ in CASES] == [4.5, 5, 5]


@figure("f4-05-half-a-number", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three formulas on cards with the number of rings and double bonds. C8H9O2 gives 4.5, and no such neutral molecule with full shells "
            "exists. With an N added, C8H9NO2 gives 5: paracetamol. With one H less, C8H8O2 gives 5 too.")
def half_a_number(c):
    page(c, FULL, 1.75)
    for y, (tex, k, words, colour) in zip((3.6, 2.2, 0.95), CASES, strict=True):
        c.rounded_rect(0.6, y - 0.42, 3.5, y + 0.42, 0.12, fill=tint(colour, 0.9), color=colour, width=1.0)
        c.label((2.05, y), tex, pos="center")
        c.arrow((3.8, y), (4.7, y), width=1.1)
        c.text((5.3, y), rf"\strut {k:g}", color=COUNT)
        c.text((6.2, y), r"\strut " + words, pos="right", gap=0, color=colour)
