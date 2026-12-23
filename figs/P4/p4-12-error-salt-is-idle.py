"""P4, Chapter 12, fig:cro-error-salt. Two ions with a product of +2, without and with 0.05 mol/L of an idle salt."""

from _p4_12 import FORWARD, FULL, GREY, bar, ion, page, salted, tint

from chb.figlib import figure

SMALL = ((-0.75, 0.55, "-"), (0.15, 1.02, "+"), (0.95, 0.72, "-"), (-1.05, -0.5, "+"), (-0.1, -0.95, "-"), (1.15, -0.55, "+"))


@figure("p4-12-error-salt-is-idle", size=(FULL, 2.3), kind="drawing",
        alt="Two solutions with the same two ions, one plus and two plus. On the left they are alone in the water, and the bar of the rate has the length 1. On the right "
            "small plus and minus ions of a salt stand round them, and the bar has the length 2.36.")
def idle(c):
    page(c, FULL, 2.3)
    v = salted(2, 0.05)
    assert round(v, 2) == 2.36
    for x, words, with_salt, rate, name in ((3.3, "without salt", False, 1.0, "1"), (10.1, "with a salt that takes no part", True, v, "2.36")):
        c.text((x, 5.45), words)
        c.rounded_rect(x - 2.9, 1.95, x + 2.9, 5.0, 0.15, color="muted", fill=tint("#0EA5E9", 0.93), width=0.7)
        ion(c, x - 1.35, 3.5, "+", 0.36)
        ion(c, x + 1.35, 3.5, "2+", 0.36)
        if with_salt:
            for side in (-1.35, 1.35):
                for dx, dy, sign in SMALL:
                    ion(c, x + side + dx * (1 if side < 0 else -1), 3.5 + dy, sign if side < 0 else sign, 0.17)
        bar(c, x - 2.9, 0.75, x - 2.9 + 1.9 * rate, 1.35, FORWARD if with_salt else GREY)
        c.label((x - 2.9 + 1.9 * rate, 1.05), name, pos="right", gap=4)
        c.text((x - 2.9, 0.35), "rate", pos="right", gap=0, size="footnotesize", color="muted")
