"""S13, Chapter 5, fig:fla-what-is-a-salt. Two salts as crystals of ions, cut in a flat piece, with the sum of the charges."""

from _s13 import page

from chb.figlib import FULL, figure, tint

SODIUM, CALCIUM, CHLORIDE = "#B45309", "#C2410C", "#0F766E"


def ion(c, x, y, r, sign, colour):
    c.circle((x, y), r, fill=tint(colour, 0.72), color=colour, width=0.9)
    c.label((x, y), rf"\mathrm{{{sign}}}", pos="center", size="footnotesize")


@figure("s13-05-what-is-a-salt", size=(FULL, 2.15), kind="particles",
        alt="Two flat pieces of crystal. On the left six sodium ions with charge plus 1 and six chloride ions with charge minus 1 stand by turns like the fields of a chess board: plus 6 and minus 6 "
            "give zero. On the right four calcium ions with charge 2 plus stand among eight chloride ions: plus 8 and minus 8 give zero.")
def salt(c):
    page(c, FULL, 2.15)
    n = [0, 0]
    for i in range(4):
        for j in range(3):
            plus = (i + j) % 2 == 0
            n[0 if plus else 1] += 1
            ion(c, 0.75 + 0.98 * i, 1.9 + 0.98 * j, 0.36 if plus else 0.58, "Na^{+}" if plus else "Cl^{-}", SODIUM if plus else CHLORIDE)
    assert n == [6, 6]
    m = [0, 0]
    for i in range(6):
        for j in range(2):
            plus = i % 3 == 1
            m[0 if plus else 1] += 1
            ion(c, 6.45 + 1.0 * i + 0.17 * (i // 3) + 0.55 * j, 2.2 + 1.03 * j, 0.38 if plus else 0.58, "Ca^{2+}" if plus else "Cl^{-}", CALCIUM if plus else CHLORIDE)
    assert m == [4, 8]
    for x, name, sums in ((2.22, "sodium chloride, table salt", r"6 \times (+1) + 6 \times (-1) = 0"), (9.3, "calcium chloride", r"4 \times (+2) + 8 \times (-1) = 0")):
        c.text((x, 5.0), r"\strut " + name, gap=0)
        c.label((x, 0.6), sums, pos="center")
