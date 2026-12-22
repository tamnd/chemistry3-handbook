"""F4, Chapter 12, fig:smi-shop-list. Five wrong rows of the list of a shop, and which of four tests finds each of them."""

from _f4_12 import MARK, hook, page, tint

from chb.figlib import FULL, figure

# row, substance, slip, CAS number of the list, and the tests that find it: digit, key, CAS number, whose number it is
ROWS = ((4, "acetic acid", "the key of the ion", "64-19-7", (0, 1, 0, 0)), (5, "vanillin", "two digits exchanged", "112-33-5", (1, 0, 1, 1)),
        (6, "salicylic acid", "two digits exchanged", "69-77-2", (0, 0, 1, 1)), (7, "carvone", "the key of the other hand", "6485-40-1", (0, 1, 0, 0)),
        (10, "cisplatin", "the number of the twin", "14913-33-8", (0, 0, 0, 1)))
TESTS = (("check", "digit"), ("key in", "the record"), ("CAS number", "in the record"), ("whose num-", "ber is it"))


def passes(number):
    ds = [int(x) for x in number.replace("-", "")][::-1]
    return sum(n * d for n, d in enumerate(ds[1:], 1)) % 10 == ds[0]


assert all(passes(r[3]) != bool(r[4][0]) for r in ROWS)


@figure("f4-12-which-test-finds-it", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table of five wrong rows and four tests. The check digit finds only row 5, vanillin. A comparison of the key finds row 4, acetic acid, and row 7, carvone. A look for the CAS number "
            "in the record finds rows 5 and 6. To read whose number it is finds rows 5, 6 and 10, cisplatin.")
def tests(c):
    page(c, FULL, 2.75)
    xs = (6.6, 8.5, 10.4, 12.3)
    for x, (a, b) in zip(xs, TESTS, strict=True):
        c.text((x, 6.55), rf"\strut {a}", size="small")
        c.text((x, 6.15), rf"\strut {b}", size="small")
    for k, (n, name, slip, _, found) in enumerate(ROWS):
        y = 5.2 - 1.12 * k
        c.text((0.4, y), rf"\strut {n}", color=MARK)
        c.label((0.9, y + 0.2), rf"\strut {name}", pos="right", math=False, gap=0)
        c.label((0.9, y - 0.22), rf"\strut {slip}", pos="right", math=False, gap=0, color="mutedtext", size="small")
        for x, yes in zip(xs, found, strict=True):
            c.rounded_rect(x - 0.85, y - 0.45, x + 0.85, y + 0.45, 0.07, fill=tint(MARK, 0.75) if yes else "white", color=MARK if yes else "light", width=1.0)
            if yes:
                hook(c, x, y, 0.2)
