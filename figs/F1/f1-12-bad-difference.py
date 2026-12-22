"""F1, Chapter 12, fig:apx-bad-difference. Two subtractions of nearly equal numbers with eight digits."""

from decimal import Decimal, localcontext

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure

K, C = Decimal("0.012"), Decimal("0.000001")
with localcontext() as ctx:
    ctx.prec = 8
    ROOT = (K * K + 4 * K * C).sqrt()
    DIFF = ROOT - K
    H = DIFF / 2
    WHOLE = C - H
assert (f"{ROOT:.9f}", f"{DIFF:.9f}", f"{H:.13f}", WHOLE) == ("0.012002000", "0.000002000", "0.0000010000000", 0)
with localcontext() as ctx:
    ctx.prec = 40
    TRUE = ((K * K + 4 * K * C).sqrt() - K) / 2
assert (f"{2 * TRUE:.13f}", f"{C - TRUE:.13f}") == ("0.0000019998334", "0.0000000000833")
STEP = 0.52


def number(c, x, y, digits, dead, colour="ink"):
    """The digits of a number one by one; the first `dead` of them are grey."""
    for k, ch in enumerate(digits):
        c.label((x + k * STEP, y - 0.17 if ch == "." else y), ch, pos="center", color="#9AA1A7" if k < dead else colour)


@figure("f1-12-bad-difference", size=(FULL, 3.0), kind="drawing",
        alt="Two subtractions written as columns of digits. First 0.012002000 minus 0.012000000 is 0.000002000. The digits 0.01200 are grey, for they are "
            "equal in both lines. Second 0.0000010000000 minus 0.0000010000000 is 0.0000000000000, and all digits are grey. The true differences are "
            "0.0000019998334 and 0.0000000000833.")
def bad_difference(c):
    x = 4.4
    for y, head, rows, dead, true in (
            (9.2, "the root", (("R", "0.012002000"), (r"K_\mathrm{a}", "0.012000000"), (r"R - K_\mathrm{a}", "0.000002000")), 7, "0.0000019998334"),
            (3.4, "the whole acid", (("c", "0.0000010000000"), ("h", "0.0000010000000"), ("c - h", "0.0000000000000")), 15, "0.0000000000833")):
        c.text((0, y + 1.1), head, pos="right", gap=0, color=EXACT)
        for k, (name, digits) in enumerate(rows):
            yy = y - 1.05 * k - (0.25 if k == 2 else 0)
            c.label((x - 0.9, yy), name, pos="left", gap=0)
            number(c, x, yy, digits, dead, SHORT if k == 2 else "ink")
        c.label((x - 0.6, y - 1.05), "-", pos="center")
        c.segment((x - 0.4, y - 1.68), (x + 15 * STEP, y - 1.68), color="ink", width=0.9)
        c.text((13.6, y - 0.9), "true", pos="right", gap=0, color=EXACT)
        c.label((13.6, y - 2.35), true, pos="right", gap=0, color=EXACT)
