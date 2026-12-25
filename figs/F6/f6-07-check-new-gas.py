"""F6, Chapter 7, fig:krl-check-new-gas. Three old shares of an element and a new one."""

from _f6_07 import GREY, INK, INKS, SLIP, SOURCE, box, figure, page, say, tint


@figure("f6-07-check-new-gas", size=(4.77, 1.95), aspect="auto", kind="graph",
        alt="Four bars on one scale. Old gases with the shares 24, 48 and 72. A new gas, in orange, with the share 36. A ruler at the "
            "foot goes from 0 to 72 in steps of 12.")
def check_new_gas(c):
    page(c, 4.77, 1.95)
    X = lambda v: 2.7 + 0.115 * v
    for k, (name, v) in enumerate((("gas A", 24), ("gas B", 48), ("gas C", 72), ("new gas", 36))):
        y = 4.45 - 0.82 * k
        ink = SLIP if k == 3 else INKS["X"]
        box(c, X(0), y - 0.26, X(v), y + 0.26, tint(ink, 0.6), ink, 1.1)
        say(c, X(0) - 0.25, y, name, pos="left", color=SLIP if k == 3 else INK)
        say(c, X(v) + 0.2, y, str(v), pos="right", color=SOURCE if k < 3 else SLIP)
    c.segment((X(0), 1.2), (X(72), 1.2), color=GREY, width=1.1)
    for v in range(0, 73, 4):
        c.segment((X(v), 1.2), (X(v), 1.2 - (0.16 if v % 12 == 0 else 0.09)), color=GREY, width=0.8)
        if v % 12 == 0:
            say(c, X(v), 0.78, str(v), color=GREY)
    say(c, X(36), 0.25, "share of the element in one molecule", color=GREY)
