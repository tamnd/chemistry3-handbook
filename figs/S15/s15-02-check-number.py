"""S15, Chapter 2, fig:doz-check-number. Two amounts to compare without a calculator."""

from _s15 import page

from chb.figlib import figure, tint

SIZE = (4.8, 1.2)
assert 0.1 * 6.022e23 > 9e21


@figure("s15-02-check-number", size=SIZE, kind="drawing",
        alt="Two cards side by side. Left: 0.1 mol of iron atoms. Right: 9 times ten to the 21 molecules of water. Between them a question mark.")
def two(c):
    page(c, *SIZE)
    for x, a, b in ((2.75, r"0.1\ \text{mol}", "of iron atoms"), (9.45, r"9 \times 10^{21}", "molecules of water")):
        c.rounded_rect(x - 2.6, 0.2, x + 2.6, 2.8, 0.12, width=0.9, fill=tint("#0F6868", 0.93))
        c.label((x, 1.95), a, pos="center", size="large")
        c.text((x, 0.95), b, pos="center")
    c.text((6.1, 1.5), "?", pos="center", size="Large")
