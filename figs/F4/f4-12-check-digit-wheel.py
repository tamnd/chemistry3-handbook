"""F4, Chapter 12, fig:smi-wheel. The sum of the check digit for 58-08-2 as steps on a wheel of ten. It is also the still
picture of the moving figure digit-tester."""

from math import cos, pi, sin

from _f4_12 import COUNT, MARK, page, tint

from chb.figlib import FULL, figure

DIGITS = (2, 8, 0, 8, 5)                                   # 58-08-2 from the right, the check digit first


def at(x, y, r, k):
    a = pi / 2 - 2 * pi * k / 10
    return x + r * cos(a), y + r * sin(a)


@figure("f4-12-check-digit-wheel", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four wheels with the marks 0 to 9. On the first the hand goes from 0 by 8 to 8. On the second it stays at 8. On the third it goes on by 24, two rounds and four marks, "
            "to 2. On the fourth it goes by 20, two full rounds, and stays at 2, which is the check digit.")
def wheel(c):
    page(c, FULL, 2.2)
    now, r = 0, 1.12
    for i in range(4):
        n, d = i + 1, DIGITS[i + 1]
        step, x, y = n * d, 1.72 + 3.34 * i, 3.6
        new = (now + step) % 10
        c.circle((x, y), r, fill="white", color="muted", width=1.0)
        for k in range(10):
            c.segment(at(x, y, r - 0.1, k), at(x, y, r, k), color="muted", width=0.9)
            if k == new:
                c.circle(at(x, y, r + 0.27, k), 0.21, fill=tint(COUNT if i == 3 else MARK, 0.75), color=COUNT if i == 3 else MARK, width=0.9)
            c.text(at(x, y, r + 0.27, k), str(k), size="footnotesize", color="ink" if k == new else "muted")
        c.arrow((x, y), at(x, y, r - 0.14, new), color=COUNT if i == 3 else MARK, width=1.8)
        c.circle((x, y), 0.06, fill="ink", color=None)
        turns, rest = divmod(step, 10)
        if rest:
            c.path([at(x, y, 0.48, now + rest * t / 40) for t in range(41)], color="#64748B", width=1.2, arrow="->")
        c.label((x, 1.55), rf"{n}\times {d} = {step}", pos="center")
        words = "stay" if not step else (f"{turns} rounds" if turns else "") + (" and " if turns and rest else "") + (f"{rest} marks" if rest else "")
        c.text((x, 1.0), rf"\strut {words}", color="mutedtext")
        now = new
    assert now == DIGITS[0]
    c.label((11.74, 0.45), r"\strut check digit 2", pos="center", math=False, gap=0, color=COUNT)
