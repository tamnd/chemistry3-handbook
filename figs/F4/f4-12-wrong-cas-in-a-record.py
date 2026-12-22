"""F4, Chapter 12, fig:smi-wrong. Two CAS numbers in one record of glucose: both pass the sum, and one belongs to an enzyme."""

from _f4_12 import COUNT, MARK, MINUS, cross, hook, mono, page, tint

from chb.figlib import FULL, figure

LIST = ("9001-37-0", "492-61-5")                            # the first two in PubChem record 64689, read December 2026


def total(number):
    ds = [int(x) for x in number.replace("-", "")][::-1]
    s = sum(n * d for n, d in enumerate(ds[1:], 1))
    assert s % 10 == ds[0]
    return s


@figure("f4-12-wrong-cas-in-a-record", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left a card, the record of beta-D-glucose with the formula C6H12O6 and two CAS numbers. The sum of the first is 70 and that of the second 75, so both pass. A look in a second "
            "source says that 9001-37-0 is glucose oxidase, a protein, which gets a cross, and 492-61-5 is beta-D-glucose, which gets a tick.")
def wrong(c):
    page(c, FULL, 2.3)
    c.rounded_rect(0.2, 0.5, 4.5, 5.4, 0.1, fill="white", color="muted", width=1.0)
    c.rounded_rect(0.2, 4.7, 4.5, 5.4, 0.1, fill="light", color="muted", width=1.0)
    c.text((2.35, 5.05), r"\strut a record")
    c.text((2.35, 4.2), r"\strut $\beta$-D-glucose")
    c.label((2.35, 3.65), r"\mathrm{C_6H_{12}O_6}", pos="center")
    rows = ((2.55, LIST[0], "glucose oxidase,", "an enzyme", False), (1.2, LIST[1], r"$\beta$-D-glucose,", r"$\mathrm{C_6H_{12}O_6}$", True))
    for y, number, a, b, ok in rows:
        col = MARK if ok else MINUS
        c.rounded_rect(0.95, y - 0.35, 3.75, y + 0.35, 0.07, fill=tint(COUNT, 0.86), color=COUNT, width=1.0)
        c.text((2.35, y), r"\strut " + mono(number))
        c.arrow((4.65, y), (5.4, y), color="muted", width=1.2)
        c.text((6.35, y + 0.22), rf"\strut sum {total(number)}")
        c.text((6.35, y - 0.22), r"\strut passes", color=MARK)
        c.arrow((7.3, y), (8.05, y), color="muted", width=1.2)
        c.rounded_rect(8.2, y - 0.55, 12.1, y + 0.55, 0.07, fill=tint(col, 0.88), color=col, width=1.0)
        c.text((10.15, y + 0.22), rf"\strut {a}")
        c.text((10.15, y - 0.24), rf"\strut {b}")
        (hook if ok else cross)(c, 12.7, y, 0.22)
    c.text((6.35, 3.65), r"\strut the check digit", color="mutedtext")
    c.text((10.15, 3.65), r"\strut a second source", color="mutedtext")
