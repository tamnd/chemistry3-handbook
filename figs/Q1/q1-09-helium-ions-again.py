"""Q1, Chapter 9, fig:nud-ions. The error of the ionization energy of two electrons at one nucleus after zero, one and two orders."""

from _q1_09 import EH, FULL, GAIN, KINETIC, MINUS, PLUS, TOTAL, frame, math, page, text

from chb.figlib import figure

H = 2.9
DATA = {2: 24.587, 3: 75.640, 4: 153.896, 5: 259.374, 6: 392.091}  # eV, kramida2024, as in the table of the text
NAMES = {2: "He", 3: "Li$^+$", 4: "Be$^{2+}$", 5: "B$^{3+}$", 6: "C$^{4+}$"}
sums = lambda z: [EH * z * z / 2, EH * (z * z / 2 - 5 * z / 8), EH * (z * z / 2 - 5 * z / 8 + 0.1577)]
assert [round(v, 2) for v in sums(2)] == [54.42, 20.41, 24.70] and [round(v, 2) for v in sums(6)] == [489.81, 387.76, 392.05]
ERROR = {z: [100 * abs(v / DATA[z] - 1) for v in sums(z)] for z in DATA}
assert all(ERROR[z][k] > ERROR[z + 1][k] for z in range(2, 6) for k in (0, 1))


@figure("q1-09-helium-ions-again", size=(FULL, H), kind="graph",
        alt="A graph with a logarithmic scale of the error in percent after zero, one and two orders, with one line for each of He, the lithium ion, the beryllium ion, the boron ion and the carbon ion. Helium falls from 121 to 17 and 0.5 percent, carbon from 25 to 1.1 and 0.01 percent.")
def ions(c):
    page(c, FULL, H)
    f = frame(c, (0, 2.12), (-2.3, 2.4), (2.0, 1.1, 11.6, 6.3))
    f.axes("", r"\mathrm{error}", "", r"\%", xticks=[0, 1, 2], xticklabels=["zero", "one", "two"], yticks=[-2, -1, 0, 1, 2], yticklabels=["0.01", "0.1", "1", "10", "100"], over=0.2)
    text(c, f(1, 0)[0], 0.3, "number of orders")
    for z, col in zip(DATA, (KINETIC, MINUS, GAIN, PLUS, TOTAL)):
        pts = [f(k, math.log10(e)) for k, e in enumerate(ERROR[z])]
        c.path(pts, color=col, width=1.5, dash="solid" if z % 2 == 0 else "dashed")
        for p in pts:
            c.point(p, color=col, r=2.5)
        dy = {5: 0.16, 6: -0.16}.get(z, 0)
        text(c, pts[2][0] + 0.12, pts[2][1] + dy, NAMES[z], col, "right", gap=2)
