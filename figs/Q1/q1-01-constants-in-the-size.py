"""Q1, Chapter 1, fig:col-constants. What the size and the energy do when one constant is doubled."""

from _q1 import GREY, KINETIC, PLUS, STRUT, page, tint
from _q1_01 import A, B

from chb.figlib import WIDE, figure


def size(h=1, m=1, e=1):
    return 2 * (A * h * h / m) / (B * e * e)


def energy(h=1, m=1, e=1):
    return (B * e * e) ** 2 / (4 * A * h * h / m)


ROWS = (("Planck's constant", "$\\hbar$", {"h": 2}, "4 times", "1/4"), ("mass", "$m_{\\rm e}$", {"m": 2}, "1/2", "2 times"), ("charge", "$e$", {"e": 2}, "1/4", "16 times"))
for _, _, v, s, w in ROWS:
    num = lambda t: float(t.split()[0]) if "times" in t else 1 / float(t[2:])      # noqa: E731
    assert abs(size(**v) / size() - num(s)) < 1e-9 and abs(energy(**v) / energy() - num(w)) < 1e-9


@figure("q1-01-constants-in-the-size", size=(WIDE, 2.35), kind="drawing", aspect="auto",
        alt="A table with three rows. Doubling the constant of Planck makes the atom 4 times as large and its hold a quarter as strong. "
            "Doubling the mass halves the size and doubles the hold. Doubling the charge makes the atom a quarter as large and its "
            "hold 16 times as strong. Circles show the sizes.")
def constants(c):
    page(c, WIDE, 2.35)
    xs = (0.2, 6.0, 9.3)
    c.text((xs[0], 5.5), STRUT + "twice as large:", pos="right", gap=0)
    c.text((xs[1], 5.5), STRUT + "size of the atom", pos="center")
    c.text((xs[2], 5.5), STRUT + "hold", pos="center")
    for k, (name, sign, v, s, w) in enumerate(ROWS):
        y = 4.15 - 1.55 * k
        c.segment((0.2, y + 0.8), (10.6, y + 0.8), color=tint(GREY, 0.6), width=0.5)
        c.text((xs[0], y), STRUT + f"{name} {sign}", pos="right", gap=0)
        q = (xs[1] - 0.8, y)
        c.circle(q, 0.16 * size(**v) / size(), color=PLUS, width=1.3, fill=tint(PLUS, 0.85))
        c.circle(q, 0.16, color=GREY, width=0.9, dash="dashed")
        c.text((xs[1] + 0.2, y), STRUT + s, pos="right", gap=0, color=PLUS)
        c.text((xs[2], y), STRUT + w, pos="center", color=KINETIC)
