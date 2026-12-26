"""I2, Chapter 10, fig:stb-check-beta, for @chk:stb-beta-three. Steps and sums of nickel(II) with en (Bjerrum 1945), each with one gap."""
from _i2 import STRUT, page
from _i2_10 import EN

from chb.figlib import FULL, figure

H = 1.35


@figure("i2-10-check-beta-three", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with two rows. log K: 7.66, a question mark, 4.55. log beta: 7.66, 14.06, a question mark.")
def gaps(c):
    page(c, FULL, H)
    a = EN["Ni"]
    assert a == [7.66, 6.40, 4.55] and round(a[0] + a[1], 2) == 14.06
    x, y = [3.0, 6.4, 9.8, 13.2], [3.2, 2.35, 1.3, 0.25]
    c.rounded_rect(0.2, y[3], 13.2, y[0], 0.12, color="#475569", width=1.1, fill="white")
    for v in y[1:3]:
        c.segment((0.2, v), (13.2, v), color="light", width=0.8)
    for v in x[:3]:
        c.segment((v, y[3]), (v, y[0]), color="light", width=0.8)
    for k in range(3):
        c.text(((x[k] + x[k + 1]) / 2, 2.78), STRUT + ("first en", "second en", "third en")[k], gap=0, color="mutedtext")
    for r, (name, row) in enumerate(((r"\log K_n", ("7.66", "?", "4.55")), (r"\log \beta_n", ("7.66", "14.06", "?")))):
        mid = (y[r + 1] + y[r + 2]) / 2
        c.label((1.6, mid), name, pos="center", gap=0)
        for k, v in enumerate(row):
            p = ((x[k] + x[k + 1]) / 2, mid)
            if v == "?":
                c.rounded_rect(p[0] - 0.6, mid - 0.34, p[0] + 0.6, mid + 0.34, 0.08, color="#B45309", width=1.2, fill="#FEF3C7")
            c.label(p, r"\mathbf{?}" if v == "?" else v, pos="center", gap=0)
