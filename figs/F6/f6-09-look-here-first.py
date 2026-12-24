"""F6, Chapter 9, fig:crd-look-first. Five lines of the sheet of 1869, typed again, with their question marks."""

from _f6_09 import FULL, LINES, SHEET, SOURCE, W, figure, page, paper, say

LOOK = {r["symbol"] or r["mass_1869"]: r for r in SHEET}
X = (1.1, 3.75, 6.4, 9.1, 11.8)


@figure("f6-09-look-here-first", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Five typed lines. Be 9.4, Mg 24, Zn 65.2, Cd 112. B 11, Al 27.4, question mark 68, Ur 116, Au 197 with a question mark. C 12, Si 28, question mark 70, Sn 118. "
            "N 14, P 31, As 75, Sb 122, Bi 210 with a question mark. O 16, S 32, Se 79.4, Te 128 with a question mark.")
def look(c):
    page(c, FULL, 1.75)
    paper(c, 0.05, 0.05, W - 0.05, 4.4, [])
    for i, line in enumerate(LINES[7:12]):
        y = 3.75 - 0.76 * i
        for x, name in zip(X, line[1:], strict=True):
            if not name:
                continue
            r = LOOK[name]
            gap, doubt = r["doubt"] == "no element", r["doubt"] == "mass"
            mark = rf"\textcolor[HTML]{{{SOURCE[1:]}}}{{\textbf{{?}}}}"
            say(c, x, y, f"{mark if gap else r['printed']} = {r['mass_1869']}{mark if doubt else ''}", size="normalsize")
