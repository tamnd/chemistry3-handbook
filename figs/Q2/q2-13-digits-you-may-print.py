"""Q2, Chapter 13, fig:aga-digits. One energy of water, B3LYP/def2-TZVP, from the test dft-b3lyp of Psi4, and what moves its decimals."""
import math

from _q2_13 import BAD, FORCE, FULL, GOOD, INK, STRUT, figure, lines, page, tint

E = "-76.46290355576"
FIRST = {"Turbomole": -76.46290368244, "Psi4": -76.46290355576, "NWChem": -76.46290344335}
SECOND = -76.42582303608
spread, jump = max(FIRST.values()) - min(FIRST.values()), SECOND - float(E)
CAUSES = [(words, math.floor(-math.log10(x)) + 1, col) for words, x, col in (("another program", spread, BAD), ("another version", jump, FORCE))]
assert [d for _, d, _ in CAUSES] == [7, 2], CAUSES


@figure("q2-13-digits-you-may-print", size=(FULL, 1.75), kind="drawing",
        alt="The energy minus 76.46290355576 hartree with one box for each digit. The digits before the point and the first five decimals are green: print them. The other six are red. An arrow with the words another version points at the second decimal. An arrow with the words another program points at the seventh.")
def chart(c):
    page(c, FULL, 1.75)
    dot, at = E.index("."), {}
    for i, ch in enumerate(E.replace("-", "−")):
        x, d = 1.05 + 0.8 * i, i - dot
        good = d <= 5
        c.path([(x - 0.36, 2.6), (x + 0.36, 2.6), (x + 0.36, 3.7), (x - 0.36, 3.7)], closed=True, color=GOOD if good else "light", fill=tint(GOOD, 0.85) if good else "white", width=0.9)
        c.text((x, 3.15), STRUT + r"\large " + ch, color=INK if good else BAD)
        at[d] = x
    lines(c, (at[-3] + at[5]) / 2, 4.1, "print", color=GOOD, size="footnotesize")
    lines(c, (at[6] + at[11]) / 2, 4.1, "keep in the folder", color=BAD, size="footnotesize")
    for words, d, col in CAUSES:
        c.arrow((at[d], 1.3), (at[d], 2.5), color=col, width=1.2)
        lines(c, at[d], 0.9, words, color=col, size="footnotesize")
