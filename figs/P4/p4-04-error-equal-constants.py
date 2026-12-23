"""P4, Chapter 4, fig:ste-error-equal. A step at rest: equal streams, unequal constants, unequal amounts."""

from _p4_04 import BACK, FORMED, FORWARD, FULL, USED, page, stream, tint

from chb.figlib import figure

K1, KB, A, B = 0.30, 0.10, 2, 6                        # 1/s and counters of an invented mixture at rest
assert abs(K1 * A - KB * B) < 1e-12 and round(K1 * A, 9) == 0.6


@figure("p4-04-error-equal-constants", size=(FULL, 1.9), kind="drawing",
        alt="Left a box with 2 A, right a box with 6 B. Between them two arrows of the same width. Over the upper one stands 0.30 times 2 is 0.60, under the lower one 0.10 times 6 is 0.60.")
def rest(c):
    page(c, FULL, 1.9)
    for x, n, name, color in ((0.3, A, "A", USED), (10.1, B, "B", FORMED)):
        c.path([(x, 1.1), (x + 3.0, 1.1), (x + 3.0, 3.7), (x, 3.7)], closed=True, width=0.9)
        for k in range(n):
            u, v = x + 0.6 + 0.9 * (k % 3), 3.0 - 1.15 * (k // 3)
            c.circle((u, v), 0.3, n=40, width=0.8, color=color, fill=tint(color, 0.7))
            c.label((u, v), rf"\mathrm{{{name}}}", pos="center")
        c.text((x + 1.5, 0.65), f"{n} mmol/L of {name}", pos="center", color=color)
    stream(c, (3.7, 2.75), (9.7, 2.75), 0.3, FORWARD)
    stream(c, (9.7, 2.0), (3.7, 2.0), 0.3, BACK)
    c.label((6.7, 3.55), r"0.30 \times 2 = 0.60", pos="center", color=FORWARD)
    c.label((6.7, 1.2), r"0.10 \times 6 = 0.60", pos="center", color=BACK)
    c.text((6.7, 4.35), "constants in 1/s, invented", pos="center", color="muted")
