"""O3, Chapter 5, fig:hid-full-and-empty. Twelve molecules of A at three concentrations of B."""

from _o3 import GREY, STRUT
from _o3_05 import a_ball, page, pair, share

from chb.figlib import FULL, figure


@figure("o3-05-full-and-empty", size=(FULL, 2.0), kind="particles",
        alt="Three boxes with twelve dark circles A each. In the first two of them carry an open circle B, in the second six, in the third ten.")
def views(c):
    page(c, FULL, 2.0)
    for k, (b, n) in enumerate(((0.010, 2), (0.050, 6), (0.25, 10))):
        x0 = 0.25 + 4.4 * k
        c.rounded_rect(x0, 1.45, x0 + 4.1, 4.75, 0.06, color=GREY, width=0.9)
        places = [(x0 + 0.62 + 0.96 * (i % 4) + (0.08 if i // 4 % 2 else -0.04), 2.05 + 1.05 * (i // 4)) for i in range(12)]
        mix = (3, 8, 5, 0, 10, 7, 2, 9, 4, 11, 1, 6)
        for i, j in enumerate(mix):
            x, y = places[j]
            if i < n:
                pair(c, x, y, 0.2)
            else:
                a_ball(c, x, y, 0.2)
        assert round(12 * share(b)) == n
        c.text((x0 + 2.05, 1.12), STRUT + f"B at {b:.3f} mol/L" if b < 0.1 else STRUT + "B at 0.25 mol/L")
        c.text((x0 + 2.05, 0.68), STRUT + f"{n} of 12 in pairs")
    a_ball(c, 4.0, 0.2, 0.15)
    c.text((4.2, 0.2), STRUT + "A, free", pos="right")
    pair(c, 7.4, 0.2, 0.15)
    c.text((7.8, 0.2), STRUT + "A and B in a pair", pos="right")
