"""P4, Preface, fig:p4-one-table. A cup that gets lighter, a table of 1907, and three things that this book reads from such numbers.

The table is that of data/P4/bodenstein-lind-1907 (bodenstein1907). The three readings of the cup are the invented film of Chapter 1."""

from _p4_00 import FORMED, FORWARD, HIDDEN, STRUT, USED, tint
from _p4_01 import CM, G1, UNDER, cup, page
from _p4_10 import FIRST, ring

from chb.figlib import FULL, figure

OLD, INK = "#F5EBD3", "#4B3B22"
START, MADE = [float(v) for v in FIRST["HBr"]], [float(v) for v in FIRST["x"]]
assert START == [0, 0, 0.920, 1.250, 1.692] and MADE == [0.1194, 0.1191, 0.1068, 0.0916, 0.0806] and set(FIRST["t_min"]) == {25}
assert round(1 - MADE[-1] / MADE[0], 2) == 0.32                                 # "a third less"
READ = [(0, G1[0]), (30, G1[30]), (90, G1[90])]
HIGH = 2.7


def says(c, y, ink, one, two):
    c.rounded_rect(9.75, y - 0.78, 13.36, y + 0.78, 0.14, color=ink, fill=tint(ink, 0.93), width=0.8, layer=UNDER)
    c.text((11.0, y + 0.24), STRUT + rf"\textbf{{{one}}}", pos="right", size="small", color=ink, gap=0)
    c.text((11.0, y - 0.24), STRUT + two, pos="right", size="footnotesize", gap=0)


@figure("p4-00-one-table", size=(FULL, HIGH), kind="drawing",
        alt="On the left a cup with a tablet on a scale, and three readings: 148.90 g at the start, 148.75 g after 30 seconds, 148.61 g after 90 seconds. In the middle a table on old paper: with 0, 0, 0.920, 1.250 and 1.692 of hydrogen bromide "
            "at the start, 0.1194, 0.1191, 0.1068, 0.0916 and 0.0806 of it are made in 25 minutes. Arrows go to three cards on the right: a law, in which the product is a brake; a wheel of steps that nobody saw; and a size, about two hundred turns.")
def one(c):
    page(c, FULL, HIGH)
    top = HIGH * CM
    c.text((1.75, top - 0.3), STRUT + "a cup, this year", size="small", color="muted", gap=0)
    cup(c, 1.75, 2.75, 1.3, f"{G1[0]:.2f} g", fizz=14, tablet=0.9)
    for i, (t, m) in enumerate(READ):
        y = 1.95 - 0.44 * i
        c.text((1.4, y), STRUT + f"{t} s", pos="left", size="footnotesize", color="muted", gap=0)
        c.text((1.75, y), STRUT + f"{m:.2f} g", pos="right", size="footnotesize", color=USED, gap=0)
    c.text((1.75, 0.5), STRUT + "invented", size="footnotesize", color="muted", gap=0)

    c.text((6.2, top - 0.3), STRUT + "a table, 1907", size="small", color="muted", gap=0)
    c.polygon([(3.95, 0.45), (8.5, 0.35), (8.45, 6.15), (4.0, 6.2)], fill=OLD, color=INK, width=0.9, layer=UNDER)
    for x, a, b in ((5.2, "HBr", "at the start"), (7.35, "HBr made", "in 25 minutes")):
        c.text((x, 5.75), STRUT + a, size="footnotesize", color=INK, gap=0)
        c.text((x, 5.36), STRUT + b, size="footnotesize", color=INK, gap=0)
    c.segment((4.25, 5.06), (8.2, 5.06), color=INK, width=0.7)
    for i, (s, m) in enumerate(zip(START, MADE, strict=True)):
        y = 4.6 - 0.68 * i
        c.text((5.2, y), STRUT + (f"{s:.3f}" if s else "0"), color=INK, size="small", gap=0)
        c.text((7.0, y), STRUT + f"{m:.4f}", color=INK, size="small", gap=0)
        c.segment((7.68, y), (7.68 + 5.0 * m, y), color=FORMED, width=4.0)
    c.text((6.2, 1.05), STRUT + "in the units of the paper", size="footnotesize", color=INK, gap=0)

    for y in (5.45, 3.4, 1.35):
        c.path([(8.62, 3.4 + 0.18 * (y - 3.4)), (9.62, y)], color="muted", width=1.0, arrow="->")
    says(c, 5.45, FORMED, "a law", "product brakes")
    c.path([(9.98, 5.95), (9.98, 4.95), (10.85, 4.95)], color="muted", width=0.7)
    c.path([(9.98 + 0.085 * k, 5.85 - 0.62 * k / (k + 3)) for k in range(11)], color=FORMED, width=1.4)
    says(c, 3.4, HIDDEN, "a wheel", "steps unseen")
    ring(c, (10.4, 3.4), 0.42, 80, -250, color=HIDDEN, width=1.6)
    says(c, 1.35, FORWARD, "a size", "turns per start")
    c.text((10.4, 1.35), STRUT + r"\textbf{200}", color=FORWARD, gap=0)
