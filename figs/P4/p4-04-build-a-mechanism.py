"""P4, Chapter 4, fig:ste-build. The still picture of interactive/build-a-mechanism: four steps, their table and their curves."""

from _p4_04 import BACK, FORMED, FULL, GREY, HIDDEN, USED, page, pl, run, table

from chb.figlib import figure

K1, KM1, K2, KM2 = 0.30, 0.10, 0.50, 0.05              # 1/min and L/(mmol min), invented
START = (1.0, 0.0, 1.0, 0.0)                           # mmol/L of A, I, B, P


def rate(y):
    a, i, b, p = y
    r = (K1 * a, KM1 * i, K2 * i * b, KM2 * p)
    return [-r[0] + r[1], r[0] - r[1] - r[2] + r[3], -r[2] + r[3], r[2] - r[3]]


T, Y = run(rate, START, 30)
assert abs(Y[:, 0] + Y[:, 1] + Y[:, 3] - 1).max() < 1e-9 and abs(Y[:, 2] + Y[:, 3] - 1).max() < 1e-9
ROWS = ((r"\mathrm{A}", (-1, 1, 0, 0)), (r"\mathrm{I}", (1, -1, -1, 1)), (r"\mathrm{B}", (0, 0, -1, 1)), (r"\mathrm{P}", (0, 0, 1, -1)))


@figure("p4-04-build-a-mechanism", size=(FULL, 2.3), kind="graph",
        alt="Left the table with four steps switched on: A to I, I to A, I and B to P, and P back to I and B. Right the curves: A falls, B falls more slowly, the hidden I rises to a "
            "low top and stays small, P rises. All come to rest.")
def build(c):
    page(c, FULL, 2.3)
    names = (r"\mathrm{A \to I}", r"\mathrm{I \to A}", r"\mathrm{I{+}B \to P}", r"\mathrm{P \to I{+}B}")
    for j in range(4):
        x = 0.1 + 0.9 + 1.45 * (j + 0.5)
        c.rounded_rect(x - 0.35, 4.95, x + 0.35, 5.27, 0.16, color=GREY, width=0.6, fill="#0F6868")
        c.circle((x + 0.19, 5.11), 0.12, n=24, color="white", width=0.4, fill="white")
    table(c, 0.1, 4.7, names, ROWS, first=0.9, cw=1.45, rh=0.7, top="", colors={1: HIDDEN})
    c.text((0.1, 0.65), "4 steps, 2 sums that never change", pos="right", gap=0, color="muted")
    f = pl.Frame(c, (0, 30), (0, 1.05), box=(8.0, 0.9, 12.4, 5.2))
    f.axes("t", "c", "min", "mmol/L", xticks=(0, 10, 20, 30), yticks=(0, 0.5, 1), over=0.25)
    for j, (n, color, dash) in enumerate((("A", USED, "solid"), ("I", HIDDEN, "solid"), ("B", BACK, "dashed"), ("P", FORMED, "solid"))):
        f.curve((T[::40], Y[::40, j]), color=color, dash=dash)
    for n, j, t, pos, color in (("A", 0, 20, "above", USED), ("B", 2, 8, "above right", BACK), ("P", 3, 14, "above", FORMED), ("I", 1, 27, "below", HIDDEN)):
        c.label(f(t, Y[round(t / 30 * 4000), j]), rf"\mathrm{{{n}}}", pos=pos, color=color, gap=4)
