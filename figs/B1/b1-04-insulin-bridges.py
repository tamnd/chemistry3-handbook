"""B1, Chapter 4, fig:pep-insulin. The two chains of insulin from a pig (file 4INS) with their three bridges."""

from _b1 import STRUT, page, tint
from chb.figlib import FULL, figure

A, B = "GIVEQCCTSICSLYQLENYCN", "FVNQHLCGSHLVEALYLVCGERGFFYTPKA"
PAIRS = (("A", 6, "A", 11), ("A", 7, "B", 7), ("A", 20, "B", 19))
SULFUR = "#A16207"


@figure("b1-04-insulin-bridges", size=(FULL, 2.15), kind="drawing",
        alt="Two rows of discs with letters. The upper row, chain A, has 21 letters, and the lower row, chain B, has 30. The six discs with a C are yellow. A line "
            "over the upper row joins A6 with A11. A line joins A7 with B7, and another one joins A20 with B19.")
def draw(c):
    page(c, FULL, 2.15)
    step, r = 0.42, 0.19
    at = {("A", k): (0.85 + step * (k - 1), 3.1) for k in range(1, 22)} | {("B", k): (0.85 + step * (k - 1), 1.25) for k in range(1, 31)}
    text = {"A": A, "B": B}
    assert (len(A), len(B)) == (21, 30) and all(text[n][i - 1] == text[m][j - 1] == "C" for n, i, m, j in PAIRS) and (A + B).count("C") == 6
    for n, i, m, j in PAIRS:
        p, q = at[n, i], at[m, j]
        c.path([p, (p[0], p[1] + 0.75), (q[0], q[1] + 0.75), q] if n == m else [p, q], color=SULFUR, width=2.2)
    c.text(((at["A", 6][0] + at["A", 11][0]) / 2, 3.85), STRUT + "S-S", pos="above", color=SULFUR, gap=2)
    c.text((at["A", 7][0], 2.17), STRUT + "S-S", pos="right", color=SULFUR, gap=4)
    c.text((at["A", 20][0] - 0.2, 2.17), STRUT + "S-S", pos="right", color=SULFUR, gap=5)
    for n in "AB":
        c.segment(at[n, 1], at[n, len(text[n])], color="ink", width=1.2)
        for k, a in enumerate(text[n], 1):
            c.circle(at[n, k], r, n=40, fill="#FDE68A" if a == "C" else "#F3F4F6", color=SULFUR if a == "C" else "muted", width=1.2 if a == "C" else 0.7)
            c.label(at[n, k], rf"\mathrm{{{a}}}", pos="center", size="footnotesize")
        c.text((0.55, at[n, 1][1]), STRUT + n, pos="left", gap=0)
        for k in (1, 10, 20, 30):
            if k <= len(text[n]):
                c.text((at[n, k][0], at[n, k][1] + (0.2 if n == "A" else -0.2)), str(k), pos="above" if n == "A" else "below", color="mutedtext", gap=2)
    c.text((9.9, 3.1), STRUT + "chain A, 21 residues", pos="right", color="mutedtext", gap=0)
    c.text((13.15, 0.3), STRUT + "chain B, 30 residues", pos="left", color="mutedtext", gap=0)
