"""A1, Chapter 2, fig:sep-one-three. The salt that is left when 60 mL are shared into one, two, three or six portions."""

from _a1_02 import ANALYTE, STRUT, TITRANT, box, page, tint

from chb.figlib import FULL, figure

H = 2.15
R, V = 6, 60


def left(n):
    v = V / n
    return 100 * R / v * (R / (R + v)) ** (n - 1)


NS = (1, 2, 3, 6)
assert [round(left(n), 1) for n in NS[:3]] == [10.0, 3.3, 1.6] and round(left(6), 2) == 0.44
assert round(left(1) - left(3), 1) == 8.4 and round(left(3) - left(6), 1) == 1.2


@figure("a1-02-one-wash-three-washes", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars that lie on their sides: the salt that is left in the sand. One portion of 60 millilitres leaves 10.0 percent, two of 30 leave 3.3, three of 20 leave 1.6, six of "
            "10 leave 0.44. The small drops before the bars show the portions.")
def bars(c):
    page(c, FULL, H)
    k, x0 = 0.8, 4.6
    for i, n in enumerate(NS):
        y = 4.3 - 1.05 * i
        for j in range(n):
            w = 2.4 / n
            box(c, 0.25 + j * w + 0.03, y - 0.28, 0.25 + (j + 1) * w - 0.03, y + 0.28, fill="#DCEBFA", color="#5B86B8", width=0.9)
        c.text((x0 - 0.15, y), STRUT + f"{n} $\\times$ {60 // n} mL", pos="left")
        box(c, x0, y - 0.28, x0 + k * left(n), y + 0.28, fill=tint(TITRANT if n == 1 else ANALYTE, 0.45), color=TITRANT if n == 1 else ANALYTE, width=1.1)
        c.text((x0 + k * left(n) + 0.12, y), STRUT + (f"{left(n):.1f}" if n < 6 else f"{left(n):.2f}") + " \\%", pos="right")
    c.segment((x0, 0.7), (x0, 4.8), color="ink", width=1.0)
    c.text((1.45, 5.15), STRUT + "how 60 mL are shared", color="mutedtext")
    c.text((x0, 5.15), STRUT + "salt that is left in the sand", pos="right", color="mutedtext")
    c.text((x0 + 4.0, 2.2), STRUT + "worth the work", pos="right", color=ANALYTE)
    c.text((x0 + 4.0, 1.15), STRUT + "little more to earn", pos="right", color="mutedtext")
