"""F7, Chapter 7, fig:apt-even-odd. An even pattern times an odd pattern, field by field."""

from _f7_07 import DARK, MIRROR, TURN, page, polar, tint

from chb.figlib import FULL, figure

EVEN, ODD = (1, 1, -1, -1, 1, 1, -1, -1), (1, 1, 1, 1, -1, -1, -1, -1)


def disc(c, at, r, marks):
    for k, v in enumerate(marks):
        arc = [polar(r, 45 * k + 5 * j, at) for j in range(10)]
        c.path([at, *arc], closed=True, color="muted", fill=tint(TURN, 0.72) if v > 0 else "white", width=0.6)
        c.label(polar(0.66 * r, 45 * k + 22.5, at), "+" if v > 0 else "-", pos="center", color=TURN if v > 0 else MIRROR)
    c.circle(at, r, color=DARK, width=1.2)
    c.circle(at, 0.07, fill=DARK, color=None)


@figure("f7-07-even-times-odd", size=(FULL, 2.0), kind="drawing",
        alt="Three round discs with eight fields each. In the first, fields opposite each other have the same sign: even. In the second they have opposite signs: odd. In the third each sign is the product of the two others, and opposite fields have opposite signs: odd.")
def even_odd(c):
    page(c, FULL, 2.0)
    out = tuple(a * b for a, b in zip(EVEN, ODD, strict=True))
    assert all(EVEN[k] == EVEN[k + 4] and ODD[k] == -ODD[k + 4] and out[k] == -out[k + 4] for k in range(4))
    for k, (marks, word) in enumerate(((EVEN, "even, g"), (ODD, "odd, u"), (out, "odd, u"))):
        at = (2.1 + 4.6 * k, 2.95)
        disc(c, at, 1.7, marks)
        c.text((at[0], 0.6), word)
    c.label((4.4, 2.95), r"\times", pos="center", size="large")
    c.label((9.0, 2.95), "=", pos="center", size="large")
