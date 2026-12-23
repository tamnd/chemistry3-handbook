"""Q1, Chapter 2, fig:box-box-chances-1-to-4. The squares of the first four functions of a box of 1 nm, each with the area one."""

from _q1_02 import FULL, INK, SQUARE, frame, page, psi, text, under

from chb.figlib import figure

H = 2.35


@figure("q1-02-box-chances-1-to-4", size=(FULL, H), kind="graph",
        alt="Four graphs side by side over a box of 1 nanometre: the squares of the functions 1 to 4. They have one, two, three and four hills of the same height, 2 for each nanometre, and each filled area "
            "is one.")
def chances(c):
    page(c, FULL, H)
    for j in (1, 2, 3, 4):
        x0 = 0.85 + 3.2 * (j - 1)
        f = frame(c, (0, 1), (0, 2.1), (x0, 0.95, x0 + 2.55, 4.85))
        f.axes("", "", "", "", xticks=(0, 0.5, 1), yticks=(0, 1, 2), yticklabels=("0", "1", "2") if j == 1 else ("", "", ""), over=(0.12, 0.2))
        g = lambda x: psi(j, x) ** 2
        under(c, f, g, 0, 1)
        f.curve(g, 0, 1, color=SQUARE, width=1.8, n=300)
        text(c, *f(0.5, 2.1), rf"$j = {j}$", INK, "above", gap=5, size="normalsize")
    text(c, 9.2, 0.25, "across: place in nm", INK)
    text(c, 4.2, 0.25, r"up: $\psi^2$ for each nm", SQUARE)
