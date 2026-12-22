"""F4, Chapter 12, fig:smi-parts. The CAS number of caffeine in its three parts, the places of the digits, and the sum."""

from _f4_12 import COUNT, MARK, PLUS, mono, tint

from chb.figlib import FULL, figure

NUMBER = "58-08-2"
DIGITS = [int(d) for d in NUMBER.replace("-", "")][::-1]     # from the right, the check digit first
SUM = sum(n * d for n, d in enumerate(DIGITS[1:], 1))
assert SUM == 52 and SUM % 10 == DIGITS[0]


@figure("f4-12-cas-parts", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="The digits of 58-08-2 in boxes. Over them the names of the parts: two to seven digits, two digits, the check digit. Under the digits 5, 8, 0 and 8 stand "
            "their places from the right, 4, 3, 2 and 1, and the products 20, 24, 0 and 8. The sum is 52, and its last digit is the check digit 2.")
def cas_parts(c):
    c.view(-0.9, 2.54 * FULL - 0.9, 0, 2.54 * 2.45)
    y, w = 4.35, 0.92
    xs = {4: 3.0, 3: 4.1, 2: 6.0, 1: 7.1, 0: 9.6}
    for n, x in xs.items():
        col = MARK if n > 2 else PLUS if n else COUNT
        c.rounded_rect(x - w / 2, y - 0.45, x + w / 2, y + 0.45, 0.08, fill=tint(col, 0.84), color=col, width=1.1)
        c.text((x, y), r"\strut " + mono(str(DIGITS[n])), size="Large")
        if n:
            c.text((x, 3.35), rf"\strut {n}", color="muted")
            c.label((x, 2.55), rf"{n}\times {DIGITS[n]}", pos="center")
            c.text((x, 1.8), rf"\strut {n * DIGITS[n]}", size="large")
            if n > 1:
                c.label(((x + xs[n - 1]) / 2, 1.8), "+", pos="center", color="muted")
    c.segment((4.85, y), (5.25, y), color="ink", width=1.6)
    c.segment((8.15, y), (8.55, y), color="ink", width=1.6)
    for u, v, words, col in ((2.54, 4.56, "2 to 7 digits", MARK), (5.54, 7.56, "2 digits", PLUS), (9.14, 10.06, "check digit", COUNT)):
        c.path([(u, 5.0), (u, 5.12), (v, 5.12), (v, 5.0)], color=col, width=1.0)
        c.text(((u + v) / 2, 5.5), rf"\strut {words}", color=col)
    for v, words in ((3.35, "place"), (2.55, "product"), (1.8, "")):
        if words:
            c.label((0.3, v), rf"\strut {words}", pos="right", math=False, gap=0, color="muted")
    c.label((7.75, 1.8), r"\strut = 5", pos="right", math=False, gap=0, size="large")
    c.rounded_rect(8.42, 1.5, 8.72, 2.12, 0.05, fill=tint(COUNT, 0.8), color=COUNT, width=1.0)
    c.text((8.57, 1.8), r"\strut 2", size="large", color=COUNT)
    c.path([(8.8, 1.8), (9.6, 1.8), (9.6, 3.78)], color=COUNT, width=1.3, arrow="->")
    c.label((9.85, 2.6), r"\strut the same digit", pos="right", math=False, gap=0, color=COUNT)
    c.text((5.05, 0.85), r"\strut count the places from the right", color="mutedtext")
